#!/usr/bin/env python3
"""kare_yakala.py — ham Gazebo karelerini (gs_kamera işlemesinden ÖNCE) çok sayıda pozda yakalar (2026-12-16).

Amaç: "gerçekçi" modda (gs_kamera --gercekci) kare başı ArUco tespitinin %76'ya düşmesini çevrimdışı incelemek; aynı
ham kare üstünde gürültü tohumları ve dedektör/ön işleme varyantları ayar.py ile denenir.

Düzen gz_models_cam_hw/aruco_aci_tarama.py ile aynı (kamera_test_W = W_nadir_10 ile aynı 6 mm GS kamerası; model
/world/default/create ile eklenir, set_pose ile taşınır, kare gz.transport13 aboneliğiyle alınır; ROS köprüsü yok).
Kamera nadire bakar (eğim 0); marker iha_arena_aruco'da ENU (−60, −60), 2×2 m, id 0.

Pozlar: irtifa {95, 100, 105} m × işaretin yanal konumu (kadraj merkezinden kenara, kamera x ekseni) {0, +10, −20, +30} m
× ψ {0, 20, 45}° × alt piksel kaydırma {(0, 0), (+1/3, +1/2), (−2/3, +1/6) piksel} (yanal, boyuna — irtifaya göre metreye
çevrilir) = 108 poz; poz başına KEEP kare (gz kamerasının kendi Gauss gürültüsü σ 0,012 kare kare değişir).

Diske (çıktı klasörü, varsayılan ./kareler/ — sim .gitignore'unda `test/*/*/kareler/`):
  poz_NNN.npz : roi (n, 2R, 2R, 3) uint8 RGB ham kare kesiti (kayıpsız), roi_xy (x0, y0) — çift sayı: Bayer RGGB fazı
                tam kareyle aynı kalsın —, kose (4, 2) beklenen köşeler (TAM kare pikseli, gz ideal iğne deliği K_GZ),
                kose_kalib (sim kalibrasyonu K'siyle; karşılaştırma için), K_gz, h, dl, da, psi, C (kamera ENU), R_wc.
  tam_NNN.png : seçili pozlarda bir tam ham kare (RGB→BGR PNG; tam kare + gs_kamera.Geometri doğrulaması için).
  ozet.json   : poz listesi + yakalama anında varsayılan dedektörün ham ve gercekci (shot 8 / read 3, b1.0, dist yok)
                tespit sayıları (hızlı akıl kontrolü).
Köşe sırası: dünya KB, KD, GD, GB (= ψ 0'da görüntüde sol-üst, sağ-üst, sağ-alt, sol-alt; gercekci_olcum.py ile aynı).

Kullanım (sim açık: cd ~/sim/iha_sim_v2 && CAM=W10 ARUCO=1 GPU=1 ./launch_all.sh; aynı GZ_PARTITION):
  ~/bapp/.venv-ros/bin/python test/iyilestirme_2026-12-16/tespit/kare_yakala.py [--cikis DIR] [--keep 8] [--roi 100]
  doğrulama kümesi: ... kare_yakala.py --dogrulama --cikis test/iyilestirme_2026-12-16/tespit/kareler/dogrulama --keep 8
"""
import argparse
import json
import math
import os
import sys
import time

import cv2
import numpy as np

SIM = os.path.expanduser("~/sim/iha_sim_v2")
sys.path.insert(0, os.path.join(SIM, "gz_models_cam_hw"))
sys.path.insert(0, SIM)
import aruco_aci_tarama as t  # noqa: E402
import gs_kamera as g  # noqa: E402
from bap_geo.aruco import MarkerDetector  # noqa: E402
from gz.msgs10.image_pb2 import Image  # noqa: E402
from gz.transport13 import Node  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
KAL_SIM = json.load(open(os.path.join(SIM, "kalibrasyon/w_nadir_10_sim.json")))
K = np.array(KAL_SIM["K"])
W, H = KAL_SIM["width"], KAL_SIM["height"]
# gz ogre2 ideal iğne deliği (OpenCV piksel merkezi kuralı): f = (W/2)/tan(hfov/2), asal nokta ((W−1)/2, (H−1)/2).
# Sim kalibrasyonu (w_nadir_10_sim.json) asal noktayı (−0,24, −0,77) px kaçık kestiriyor; deneme karelerinde tespit −
# beklenen ortalaması kalibrasyon K'siyle (−0,25, +0,77) px, ideal K ile ~0 → gerçek köşe = ideal K.
HFOV = 0.79287                                            # kamera_test_W/model.sdf
F_GZ = (W / 2) / math.tan(HFOV / 2)
K_GZ = np.array([[F_GZ, 0, (W - 1) / 2], [0, F_GZ, (H - 1) / 2], [0, 0, 1.0]])

IRTIFALAR = (95.0, 100.0, 105.0)
YANAL_M = (0.0, 10.0, -20.0, 30.0)
PSI_DEG = (0.0, 20.0, 45.0)
ALT_PX = ((0.0, 0.0), (1 / 3, 1 / 2), (-2 / 3, 1 / 6))   # (yanal, boyuna) piksel cinsinden ek kaydırma


def duzen(h, dl, da, psi_deg, egim=0.0):
    """aruco_aci_tarama.duzen + boyuna kaydırma da [m] (+ = marker görüntüde yukarı, ψ yönünde)."""
    C, R_model, R_wc = t.duzen(h, egim, dl, psi_deg)
    f = t.Rz(math.radians(psi_deg)) @ np.array([0.0, 1.0, 0.0])   # boyuna (ψ 0'da kuzey = görüntü üstü)
    return C - da * f, R_model, R_wc


def beklenen(C, R_wc, KK=K_GZ):
    k = t.MARKER + np.array([[-1, 1, 0], [1, 1, 0], [1, -1, 0], [-1, -1, 0.0]]) * t.BOY / 2
    p = (k - C) @ R_wc
    uv, _ = cv2.projectPoints(p.reshape(-1, 1, 3), np.zeros(3), np.zeros(3), KK, np.zeros(5))
    return uv.reshape(-1, 2)


def kareler(C, R_model, keep, zaman_asimi=60.0):
    w, x, y, z = t.quat(R_model)
    with t.lock:
        t.state.update(want=False, frames=[], skip=0, after=None)
    ok, _ = t.gz_service(f"/world/{t.WORLD}/set_pose", "gz.msgs.Pose",
                         f'name: "{t.NAME}", position: {{x: {C[0]:.5f}, y: {C[1]:.5f}, z: {C[2]:.5f}}}, '
                         f'orientation: {{w: {w:.9f}, x: {x:.9f}, y: {y:.9f}, z: {z:.9f}}}')
    with t.lock:
        t.state.update(after=t.state["last"], want=True)
    t0 = time.time()
    while time.time() - t0 < zaman_asimi:
        with t.lock:
            if len(t.state["frames"]) >= keep:
                break
        time.sleep(0.02)
    with t.lock:
        fr, t.state["want"] = list(t.state["frames"]), False
    return ok, fr


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cikis", default=os.path.join(HERE, "kareler"))
    ap.add_argument("--keep", type=int, default=5, help="poz başına kare")
    ap.add_argument("--roi", type=int, default=100, help="ROI yarı genişliği [px]")
    ap.add_argument("--tam-her", type=int, default=9, help="her N. pozda bir tam kare PNG (0 = hiç)")
    ap.add_argument("--hizli", action="store_true", help="deneme: yalnız ilk 4 poz")
    ap.add_argument("--dogrulama", action="store_true",
                    help="ayrı (ayar.py'nin görmediği) doğrulama kümesi: yan eğim {0, 6}°, h {98, 102}, yanal {5, 15, 25} m "
                         "(eğimin dik izdüşüm kaydırması eklenir), ψ {10, 30, 60}°, tohumlu rastgele alt piksel = 36 poz")
    a = ap.parse_args()
    os.makedirs(a.cikis, exist_ok=True)
    t.SKIP, t.KEEP = 3, a.keep
    det = MarkerDetector(target_ids=[0])
    rng = np.random.default_rng(20261216)

    pozlar = []
    if a.dogrulama:
        r_alt = np.random.default_rng(99)
        for egim in (0.0, 6.0):
            for h in (98.0, 102.0):
                for dl in (5.0, 15.0, 25.0):
                    for psi in (10.0, 30.0, 60.0):
                        m_px = h / K[0, 0]
                        sx, sy = r_alt.uniform(-1, 1, 2)
                        pozlar.append((h, dl + h * math.tan(math.radians(egim)) + sx * m_px, sy * m_px, psi, egim))
    for h in IRTIFALAR if not a.dogrulama else ():
        for dl in YANAL_M:
            for psi in PSI_DEG:
                for (sx, sy) in ALT_PX:
                    m_px = h / K[0, 0]                         # 1 px'in zemindeki karşılığı [m]
                    pozlar.append((h, dl + sx * m_px, sy * m_px, psi, 0.0))
    if a.hizli:
        pozlar = pozlar[:4]

    C, R_model, _ = duzen(100, 0, 0, 0)
    w, x, y, z = t.quat(R_model)
    ok, msg = t.gz_service(f"/world/{t.WORLD}/create", "gz.msgs.EntityFactory",
                           f'sdf_filename: "{t.MODEL_SDF}", name: "{t.NAME}", allow_renaming: false, '
                           f'pose: {{position: {{x: {C[0]}, y: {C[1]}, z: {C[2]}}}, orientation: {{w: {w}, x: {x}, y: {y}, z: {z}}}}}')
    print("model ekleme:", ok, msg, flush=True)
    node = Node()
    topic = None
    for _ in range(30):
        topic = next((tp for tp in node.topic_list() if f"/model/{t.NAME}/" in tp and tp.endswith("/image")), None)
        if topic:
            break
        time.sleep(1)
    print("görüntü topic'i:", topic, flush=True)
    if topic is None:
        sys.exit(1)
    node.subscribe(Image, topic, t.on_image)
    ozet = {"keep": a.keep, "roi_yari": a.roi, "K_gz": K_GZ.tolist(), "K_kalib": K.tolist(), "W": W, "H": H, "marker_enu": t.MARKER.tolist(),
            "pozlar": []}
    R = a.roi
    t_bas = time.time()
    try:
        for i, (h, dl, da, psi, egim) in enumerate(pozlar):
            C, R_model, R_wc = duzen(h, dl, da, psi, egim)
            ok, fr = kareler(C, R_model, a.keep)
            uv = beklenen(C, R_wc)
            cx, cy = uv.mean(0)
            x0 = int(np.clip(round(cx) - R, 0, W - 2 * R)) // 2 * 2
            y0 = int(np.clip(round(cy) - R, 0, H - 2 * R)) // 2 * 2
            roi = np.stack([f[y0:y0 + 2 * R, x0:x0 + 2 * R] for f in fr]) if fr else np.zeros((0, 2 * R, 2 * R, 3), np.uint8)
            np.savez_compressed(os.path.join(a.cikis, f"poz_{i:03d}.npz"), roi=roi, roi_xy=np.array([x0, y0]),
                                kose=uv, kose_kalib=beklenen(C, R_wc, K), K_gz=K_GZ, h=h, dl=dl, da=da, psi=psi, egim=egim, C=C, R_wc=R_wc)
            if a.tam_her and fr and i % a.tam_her == 0:
                cv2.imwrite(os.path.join(a.cikis, f"tam_{i:03d}.png"), cv2.cvtColor(fr[0], cv2.COLOR_RGB2BGR))
            # akıl kontrolü: varsayılan dedektör, ham ve gercekci gürültü (dist yok) tam karede
            n_ham = sum(0 in det.detect(f) for f in fr)       # gz rgb; gri dönüşüm sırası tespite etkisiz
            n_g = sum(0 in det.detect(g.isle(f, 8.0, 3.0, rng, None, 1.0)) for f in fr)
            kenar = float(np.linalg.norm(uv - np.roll(uv, -1, 0), axis=1).mean())
            r = {"i": i, "h": h, "dl": round(dl, 4), "da": round(da, 4), "psi": psi, "egim": egim, "set_pose": ok, "kare": len(fr),
                 "roi_xy": [x0, y0], "kenar_px": round(kenar, 2), "merkez": [round(float(cx), 2), round(float(cy), 2)],
                 "tespit_ham": n_ham, "tespit_gercekci": n_g}
            ozet["pozlar"].append(r)
            print(f"{time.strftime('%H:%M:%S')} [{i + 1}/{len(pozlar)}] h {h:.0f} θ {egim:.0f} dl {dl:+.3f} da {da:+.3f} ψ {psi:.0f}: "
                  f"{len(fr)} kare, kenar {kenar:.1f} px, ham {n_ham}, gerçekçi {n_g}", flush=True)
            json.dump(ozet, open(os.path.join(a.cikis, "ozet.json"), "w"), ensure_ascii=False, indent=1)
    finally:
        ok, msg = t.gz_service(f"/world/{t.WORLD}/remove", "gz.msgs.Entity", f'name: "{t.NAME}", type: MODEL')
        print("model silme:", ok, msg, flush=True)
    P = ozet["pozlar"]
    print(f"bitti: {len(P)} poz, {sum(r['kare'] for r in P)} kare, {time.time() - t_bas:.0f} s; "
          f"ham {sum(r['tespit_ham'] for r in P)}, gerçekçi {sum(r['tespit_gercekci'] for r in P)}", flush=True)
    os._exit(0)


if __name__ == "__main__":
    main()
