#!/usr/bin/env python3
"""
Görev demosu değerlendirmesi (gz gerçeğine karşı): faz zamanları, tespit, son rapor hatası / σ95, keşif inişi (kalkış
noktasına uzaklık, devrilme), kamikaze en yakın geçiş + okuma (zincir_degerlendir.py), kamikaze iniş, RTF.
Kullanım (SIM klasöründen, bapp .venv-ros python ile): python degerlendir.py <çıktı_klasörü> [--senaryo senaryo.json]
Senaryo (senaryo.py): --senaryo verilmezse <klasör>/senaryo.json varsa o kullanılır; gerçek hedef senaryonun "gercek"
bölümünden (enlem/boylam gz NavSat ile tutarlı). Senaryo yoksa eski sabit hedef ENU (−60, −60), eski (naif) dönüşüm.
Çıktı: stdout özet + <klasör>/degerlendirme.json
"""
import csv
import json
import math
import os
import subprocess
import sys

import numpy as np

SIM = os.path.expanduser("~/sim/iha_sim_v2")
sys.path.insert(0, SIM)
sys.path.insert(0, os.path.expanduser(os.environ.get("BAPP", "~/bapp")))
from aruco_degerlendir import dunya_orijini  # noqa: E402
from bap_geo.geodesy import MapProjection  # noqa: E402

HEDEF_ENU = (-60.0, -60.0)


def oku_jsonl(p):
    if not os.path.exists(p):
        return []
    out = []
    for s in open(p):
        s = s.strip()
        if s:
            try:
                out.append(json.loads(s))
            except json.JSONDecodeError:
                pass
    return out


def euler(qw, qx, qy, qz):
    roll = math.degrees(math.atan2(2 * (qw * qx + qy * qz), 1 - 2 * (qx * qx + qy * qy)))
    pitch = math.degrees(math.asin(max(-1.0, min(1.0, 2 * (qw * qy - qz * qx)))))
    return roll, pitch


def gercek(K, ad):
    p = os.path.join(K, "aruco_log/gercek_poz.csv")
    if not os.path.exists(p):
        return None
    rows = [r for r in csv.DictReader(open(p)) if r["ad"] == ad]
    if not rows:
        return None
    t = np.array([float(r["t_sim"]) for r in rows])
    P = np.array([[float(r["x_e"]), float(r["y_n"]), float(r["z_u"])] for r in rows])
    Q = np.array([[float(r[k]) for k in ("qw", "qx", "qy", "qz")] for r in rows])
    return t, P, Q


def main():
    K = os.path.abspath(sys.argv[1])
    sen = sys.argv[sys.argv.index("--senaryo") + 1] if "--senaryo" in sys.argv else os.path.join(K, "senaryo.json")
    sen = os.path.abspath(sen) if os.path.exists(sen) else None
    S = None
    if sen:
        import senaryo as sn
        S = sn.oku(sen)
    out = {"klasor": K, "durum": open(os.path.join(K, "DURUM")).read().strip() if os.path.exists(os.path.join(K, "DURUM")) else None}
    # fazlar
    ol = oku_jsonl(os.path.join(K, "olaylar.jsonl"))
    t0 = next((o["t"] for o in ol if o.get("faz") == "hazirlik"), None)
    fz = {}
    for o in sorted(ol, key=lambda o: o.get("t", 0)):
        if o.get("faz") not in fz and t0 is not None:
            fz[o["faz"]] = round(o["t"] - t0, 1)
    out["faz_sn"] = fz
    if S:
        g = S["gercek"]
        out["senaryo"] = {"dosya": sen, "tohum": g["tohum"], "cember_merkez_ned": S["gorev"]["merkez_ned"],
                          "yaricap_m": S["gorev"]["yaricap_m"], "marker_ned": g["ned"], "marker_yaw_deg": g["yaw_ned_deg"],
                          "marker_merkeze_m": g["merkeze_r_m"]}
    out["toplam_sn"] = round(max(o["t"] for o in ol) - t0, 1) if ol and t0 else None
    # son rapor hatası / σ95 (geolocator NED'inde, gerçek hedef)
    w0 = dunya_orijini(os.path.join(SIM, "gz_worlds/iha_arena_aruco.sdf"))
    gr = os.path.join(K, "aruco_log/geo_ref.json")
    rp = os.path.join(K, "aruco_log/rapor.csv")
    if os.path.exists(gr) and os.path.exists(rp):
        ref = json.load(open(gr))
        if S:
            lat_t, lon_t = S["gercek"]["lat"], S["gercek"]["lon"]
        else:
            lat_t, lon_t = MapProjection(w0[0], w0[1]).reproject(HEDEF_ENU[1], HEDEF_ENU[0])
        tn, te = MapProjection(ref["lat"], ref["lon"]).project(lat_t, lon_t)
        R = list(csv.DictReader(open(rp)))
        if R:
            hata = [math.hypot(float(r["n"]) - tn, float(r["e"]) - te) for r in R]
            ic = [h <= float(r["s95"]) for h, r in zip(hata, R)]
            out["rapor"] = {"n": len(R), "son_hata_m": round(hata[-1], 2), "son_s95_m": float(R[-1]["s95"]),
                            "son_n_obs": int(R[-1]["n_obs"]), "s95_icinde_oran": round(sum(ic) / len(ic), 3)}
    kp = os.path.join(K, "aruco_log/kareler.csv")
    if os.path.exists(kp):
        n_det = sum(1 for r in csv.DictReader(open(kp)) if r.get("n_det") and int(r["n_det"]) > 0)
        out["tespitli_kare"] = n_det
    # keşif inişi (gz gerçeği): kalkış = ilk örnek (el fırlatma öncesi yerde), iniş = son örnek
    g0 = gercek(K, "tulpar_0")
    if g0 is not None:
        t, P, Q = g0
        r_son, p_son = euler(*Q[-1])
        out["kesif_inis_gercek"] = {"kalkis_enu": [round(v, 2) for v in P[0]], "son_enu": [round(v, 2) for v in P[-1]],
                                    "kalkis_noktasina_yatay_m": round(float(np.hypot(*(P[-1][:2] - P[0][:2]))), 1),
                                    "son_roll_deg": round(r_son, 1), "son_pitch_deg": round(p_son, 1),
                                    "devrildi": abs(r_son) > 60 or abs(p_son) > 60}
    ki = os.path.join(K, "kesif_inis.json")
    if os.path.exists(ki):
        k = json.load(open(ki))
        out["kesif_inis_px4"] = {"sonuc": k.get("sonuc"), "inis_yonu": (k.get("plan") or {}).get("inis_yonu_deg"),
                                 **{a: (k.get("inis") or {}).get(a) for a in ("boyuna_m", "yanal_m", "kalkis_noktasina_m",
                                                                            "disarm_sn", "gorevden_sn")}}
    # kamikaze (zincir_degerlendir: gerçek en yakın geçiş, okuma)
    if os.path.exists(os.path.join(K, "sonuc.jsonl")):
        r = subprocess.run([sys.executable, os.path.join(SIM, "zincir_degerlendir.py"), K] + (["--senaryo", sen] if sen else []),
                           capture_output=True, text=True, cwd=SIM)
        try:
            z = json.loads(r.stdout)
            out["kamikaze"] = {a: z.get(a) for a in ("en_yakin_3b_m", "en_yakin_yatay_m", "yatay_en_yakinda_irtifa_m",
                                                     "sonuc", "durma", "rapor_hedef_hatasi_m", "plan_hedefi_hatasi_m")}
            ok = z.get("kamikaze_okuma_ozet") or {}
            out["kamikaze"]["okuma"] = {"n": ok.get("n"), "ilk": ok.get("ilk"), "son": ok.get("son")}
        except json.JSONDecodeError:
            out["kamikaze"] = {"hata": (r.stdout + r.stderr)[-500:]}
        son = oku_jsonl(os.path.join(K, "sonuc.jsonl"))
        if son:
            ins = son[-1].get("inis") or {}
            out.setdefault("kamikaze", {})["inis_px4"] = {a: ins.get(a) for a in ("boyuna_m", "yanal_m", "ustten_m", "disarm_sn")}
    g1 = gercek(K, "advanced_plane_1")
    if g1 is not None:
        t, P, Q = g1
        r_son, p_son = euler(*Q[-1])
        out.setdefault("kamikaze", {})["inis_gercek"] = {
            "kalkis_enu": [round(v, 2) for v in P[0]], "son_enu": [round(v, 2) for v in P[-1]],
            "kalkis_noktasina_yatay_m": round(float(np.hypot(*(P[-1][:2] - P[0][:2]))), 1),
            "son_roll_deg": round(r_son, 1), "son_pitch_deg": round(p_son, 1)}
    # RTF
    rt = os.path.join(K, "rtf.txt")
    if os.path.exists(rt):
        v = np.array([float(s.split()[2]) for s in open(rt) if len(s.split()) == 3])
        if len(v):
            out["rtf"] = {"n": int(len(v)), "ort": round(float(v.mean()), 3), "p05": round(float(np.percentile(v, 5)), 3),
                          "min": round(float(v.min()), 3)}
    json.dump(out, open(os.path.join(K, "degerlendirme.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
