#!/usr/bin/env python3
"""
butce.py — kare başına hedef konum hatasının kaynaklarına ayrıştırılması (makale Tablo VI + R²).

Neden ayrı bir betik: makalenin Tablo VI'sı ve "yalnız tutum hatalarından kurulan geometrik model
R² = 0,89-0,94" iddiası, depoda hiçbir betikle üretilemiyordu (bkz. docs/makale_dogrulama_A.md A3).
Bu betik iki bağımsız yoldan aynı ayrıştırmayı yapar ve ikisini karşılaştırır.

GİRDİ: tam görev koşu dizinleri (gorev_tam.sh çıktısı). Her koşudan okunur:
  aruco_log/{kareler.csv, gercek_poz.csv, kamera.json, geo_ref.json, ayarlar.json}, senaryo.json
Yeni simülasyon GEREKMEZ; yalnız kayıtlı kareler yeniden işlenir.

YÖNTEM 1 — birer birer sayısal ayrıştırma (OAT, Tablo VI).
  Gerçek poz Gazebo'dan bilindiği için her kaynak TEK BAŞINA açılıp ışın-zemin kesişimi
  (bap_geo.raycast, uçuşta kullanılan kodun aynısı) yeniden koşulur:
    kamera+tespit : gerçek poz   + ÖLÇÜLEN köşeler          → kalan hata = dedektör + kamera modeli
    roll          : gerçek poz, roll ← PX4  + İDEAL köşeler  (gerçek geometrinin izdüşümü)
    pitch / yaw   : aynı biçimde
    yatay konum   : gerçek poz, N,E ← PX4   + İDEAL köşeler
    düşey konum   : gerçek poz, D   ← PX4   + İDEAL köşeler
    ÖLÇÜLEN TOPLAM: PX4 pozu + ölçülen köşeler (uçuşta üretilen gözlemin ta kendisi)
  Rapor: her kaynağın |hata| RMS'i [m], bileşenlerin kareköklü toplamı, ölçülen toplam.
  Bileşenler tam bağımsız olmadığından (ve ışın-zemin kesişimi doğrusal olmadığından)
  kareköklü toplam ile ölçülen toplam birebir eşit DEĞİLDİR; fark da raporlanır.

YÖNTEM 2 — geometrik model regresyonu (R²).
  Hata vektörü gerçek başlık çerçevesine döndürülür (boylamasına = uçuş yönü, yanal = sağ).
  Hedefin uçak altındaki ofseti (along, lat) ve irtifa h ile kurulan açık model:
    e_boylamasina ~ b1·h·δpitch·sec²θ_along + b2·(−lat·δyaw) + b3·(along/h)·δD + b4·δp_along
    e_yanal       ~ b1·h·δroll ·sec²θ_lat   + b2·( along·δyaw) + b3·( lat /h)·δD + b4·δp_lat
  En küçük karelerle uydurulur; katsayılar, R² ve artık σ raporlanır. "Yalnız tutum" modeli
  (--model tutum) konum terimlerini dışarıda bırakır — makale metni bu iki tanım arasında
  tutarsızdı, bu yüzden İKİSİ de hesaplanır.

ÇIKTI: <out>/butce.md (tablolar), <out>/butce.json (ham sayılar), <out>/butce_kare.csv (kare başına).

Kullanım:
  python3 analiz/butce.py --etiket ideal --out docs/sonuclar/butce/ideal \
      test/makale_2026-12-23/ideal/t1 test/makale_2026-12-23/ideal/t2 ...
"""
import argparse
import csv
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import aruco_degerlendir as ad  # noqa: E402

sys.path.insert(0, os.path.expanduser(os.environ.get("BAPP", "~/bapp")))
from bap_geo.camera import CameraModel  # noqa: E402
from bap_geo.frames import R_body_cam_mount, R_ned_body_to_euler, euler_to_R_ned_body, rotvec_deg  # noqa: E402
from bap_geo.geodesy import MapProjection  # noqa: E402
from bap_geo.pose import AircraftPose, marker_corners_ned, project_ned  # noqa: E402
from bap_geo.raycast import raycast_target  # noqa: E402
from arac_modelleri import gz_ad, kamera_kol_frd  # noqa: E402

KAYNAKLAR = ["kamera", "yaw", "pitch", "roll", "poz_d", "poz_yatay", "zemin"]
BASLIK = {"kamera": "Kamera + tespit", "yaw": "Yaw", "pitch": "Pitch", "roll": "Roll",
          "poz_d": "Düşey konum", "poz_yatay": "Yatay konum", "zemin": "Zemin düzlemi varsayımı"}
# Tek kaynaklı terimin kendi geometrik duyarlılığına karşı sınanması (işaretler ampirik doğrulanır):
#   pitch → boylamasına +h·δθ·sec²θ_along ; roll → yanal −h·δφ·sec²θ_lat (nadir kamera, FRD)
#   yaw   → boylamasına −lat·δψ, yanal +along·δψ ; düşey konum → −(ofset/h)·δD ; yatay konum → +δp


def rc_xy(cam, pose, uv, ground_d):
    """Işın-zemin kesişimi → (N, E) ya da None."""
    o = raycast_target(cam, pose, uv, ground_d=ground_d, compute_cov=False)
    return None if o is None else np.array([o.p_ned[0], o.p_ned[1]])


def kosu_kareleri(d, dunya):
    """Bir koşu dizininden kare başına ayrıştırma satırları üretir."""
    L = os.path.join(d, "aruco_log")
    ref = json.load(open(os.path.join(L, "geo_ref.json")))
    ref = (ref["lat"], ref["lon"], ref["alt"])
    cam = CameraModel.load_json(os.path.join(L, "kamera.json"))
    cam_pin = CameraModel(K=cam.K, dist=np.zeros(5), width=cam.width, height=cam.height)
    ayar = json.load(open(os.path.join(L, "ayarlar.json")))
    tilt, roll_m, yaw_m = np.radians(ayar.get("mount_deg", (0, 0, 0)))
    # Uçuş zincirinin KENDİ varsaydığı kamera yönelimi: montaj · ölçülmüş boresight düzeltmesi
    # (aruco_geolocator_node.py:316 ile birebir aynı). Böylece kalan boresight hatası, olması
    # gerektiği gibi "kamera + tespit" teriminde görünür.
    R_bc = R_body_cam_mount(tilt, roll_m, yaw_m) @ rotvec_deg(ayar.get("boresight_deg", (0.0, 0.0, 0.0)))
    t_bc = np.asarray(ayar.get("t_body_cam", kamera_kol_frd(0)), float)
    w0 = ad.dunya_orijini(dunya)

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import senaryo as sn
    g = sn.oku(os.path.join(d, "senaryo.json"))["gercek"]
    n_t, e_t = MapProjection(ref[0], ref[1]).project(g["lat"], g["lon"])
    hedef = np.array([n_t, e_t, ref[2] - (w0[2] + g["enu_gz"][2])])
    corners_t = marker_corners_ned(hedef, g["boyut_m"], math.radians(g["yaw_ned_deg"]))
    ground_d = 0.0 if ayar.get("ground_alt") is None else ref[2] - float(ayar["ground_alt"])

    gp = ad.oku_csv(os.path.join(L, "gercek_poz.csv"))
    # gz örnek adı UAV0 ortam değişkenine bağlı (tulpar_0 / advanced_plane_0): kayıttan oku.
    adlar = {r["ad"] for r in gp}
    model = gz_ad(0) if gz_ad(0) in adlar else next((x for x in sorted(adlar) if x.endswith("_0")), gz_ad(0))
    gercek = ad.Gercek(gp, model, w0, ref, "wgs84")
    out = []
    for r in ad.oku_csv(os.path.join(L, "kareler.csv")):
        if not int(r["n_det"] or 0) or not np.isfinite(ad.f(r.get("u0"))) or not np.isfinite(ad.f(r.get("pose_n"))):
            continue
        t = ad.f(r.get("t_px4_s")) if r.get("t_px4_s") else ad.f(r["t_cam_s"])
        gg = gercek(t)
        if gg is None:
            continue
        p_g, R_g = gg
        pose_g = AircraftPose(p_ned=p_g, R_ned_body=R_g, R_body_cam=R_bc, t_body_cam=t_bc)
        uv_ideal = project_ned(cam, pose_g, corners_t)
        uv0 = project_ned(cam_pin, pose_g, corners_t)
        if not (np.all(cam.in_image(uv0)) and np.all(np.isfinite(uv0)) and np.all(cam.in_image(uv_ideal))):
            continue  # kadraj dışı: "beklenen" değil
        c_meas = np.array([[ad.f(r[f"u{k}"]), ad.f(r[f"v{k}"])] for k in range(4)])

        rg, pg, yg = R_ned_body_to_euler(R_g)                      # rad, gerçek
        re_, pe_, ye_ = (math.radians(ad.f(r[k])) for k in ("roll_deg", "pitch_deg", "yaw_deg"))
        p_e = np.array([ad.f(r["pose_n"]), ad.f(r["pose_e"]), ad.f(r["pose_d"])])

        def poz(roll=None, pitch=None, yaw=None, p=None):
            R = euler_to_R_ned_body(rg if roll is None else roll,
                                    pg if pitch is None else pitch,
                                    yg if yaw is None else yaw)
            return AircraftPose(p_ned=p_g if p is None else p, R_ned_body=R, R_body_cam=R_bc, t_body_cam=t_bc)

        p_yatay = np.array([p_e[0], p_e[1], p_g[2]])
        p_dusey = np.array([p_g[0], p_g[1], p_e[2]])
        poz_est = AircraftPose(p_ned=p_e, R_ned_body=euler_to_R_ned_body(re_, pe_, ye_),
                               R_body_cam=R_bc, t_body_cam=t_bc)
        # Temel: gerçek poz + ideal köşeler + zincirin zemin varsayımı. Tek kaynaklı terimler
        # BU temele GÖRE artımlıdır; zemin düzlemi varsayımının kendi payı ayrı bir kaynaktır.
        b0 = rc_xy(cam, pose_g, uv_ideal, ground_d)
        ham = {
            "kamera":     rc_xy(cam, pose_g, c_meas, ground_d),
            "roll":       rc_xy(cam, poz(roll=re_), uv_ideal, ground_d),
            "pitch":      rc_xy(cam, poz(pitch=pe_), uv_ideal, ground_d),
            "yaw":        rc_xy(cam, poz(yaw=ye_), uv_ideal, ground_d),
            "poz_yatay":  rc_xy(cam, poz(p=p_yatay), uv_ideal, ground_d),
            "poz_d":      rc_xy(cam, poz(p=p_dusey), uv_ideal, ground_d),
        }
        toplam = rc_xy(cam, poz_est, c_meas, ground_d)
        # Sayısal tutarlılık: işaret düzleminde kesiştirilirse temel gerçek hedefi vermeli (~0)
        sifir = rc_xy(cam, pose_g, uv_ideal, float(hedef[2]))
        if b0 is None or toplam is None or sifir is None or any(v is None for v in ham.values()):
            continue
        kestirim = {k: v - b0 + hedef[:2] for k, v in ham.items()}   # artımlı → hedef etrafına taşı
        kestirim["zemin"] = b0
        kestirim["toplam"] = toplam
        kestirim["sifir"] = sifir
        # Uçuşta kaydedilen ray-cast ile karşılaştırma (yeniden uygulamanın doğruluk kanıtı)
        rc_log = np.array([ad.f(r.get("rc_n")), ad.f(r.get("rc_e"))])

        h = float(-p_g[2] + hedef[2])
        dN, dE = hedef[0] - p_g[0], hedef[1] - p_g[1]
        cy, sy = math.cos(yg), math.sin(yg)
        along, lat = dN * cy + dE * sy, -dN * sy + dE * cy
        row = {"t": t, "irtifa": h, "along": along, "lat": lat, "side_px": ad.f(r.get("side_px")),
               "kose_hata_px": float(np.sqrt(np.mean(np.sum((c_meas - uv_ideal) ** 2, axis=1)))),
               "d_roll": re_ - rg, "d_pitch": pe_ - pg,
               "d_yaw": (ye_ - yg + math.pi) % (2 * math.pi) - math.pi,
               "d_pos_d": p_e[2] - p_g[2]}
        dn, de = p_e[0] - p_g[0], p_e[1] - p_g[1]
        row["d_pos_along"], row["d_pos_lat"] = dn * cy + de * sy, -dn * sy + de * cy
        row["rc_log_fark_m"] = float(np.hypot(*(toplam - rc_log))) if np.all(np.isfinite(rc_log)) else float("nan")
        for k, v in kestirim.items():
            ev = v - hedef[:2]
            row[f"e_{k}"] = float(np.hypot(*ev))
            row[f"e_{k}_along"] = float(ev[0] * cy + ev[1] * sy)
            row[f"e_{k}_lat"] = float(-ev[0] * sy + ev[1] * cy)
        out.append(row)
    return out


def ols(X, y):
    """Kesişimsiz en küçük kareler → (katsayılar, R², artık σ). R² = 1 − SSE/SST (y ortalaması etrafında)."""
    X, y = np.asarray(X, float), np.asarray(y, float)
    ok = np.all(np.isfinite(X), 1) & np.isfinite(y)
    X, y = X[ok], y[ok]
    if len(y) <= X.shape[1]:
        return [float("nan")] * X.shape[1], float("nan"), float("nan"), len(y)
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ b
    sst = float(np.sum((y - y.mean()) ** 2))
    r2 = float("nan") if sst <= 0 else 1.0 - float(np.sum(res ** 2)) / sst
    return [float(v) for v in b], r2, float(np.std(res)), len(y)


def duyarlilik(rows):
    """Her kaynağın KENDİ geometrik duyarlılık formülüne karşı tek değişkenli sınanması.

    Çok değişkenli uyum, bir geçiş içinde h/along/lat neredeyse sabit olduğu için eşdoğrusaldır;
    burada her terim TEK BAŞINA (OAT ile yalıtılmış hatasına karşı) uydurulur, bu yüzden katsayı
    doğrudan "geometrik formül doğru mu" sorusunu yanıtlar ve 1'e yakın çıkmalıdır."""
    h = np.array([r["irtifa"] for r in rows])
    al = np.array([r["along"] for r in rows])
    la = np.array([r["lat"] for r in rows])
    T = {
        "pitch":     (h * np.array([r["d_pitch"] for r in rows]) * (1 + (al / h) ** 2), "e_pitch_along"),
        "roll":      (-h * np.array([r["d_roll"] for r in rows]) * (1 + (la / h) ** 2), "e_roll_lat"),
        "yaw (boylamasına)": (-la * np.array([r["d_yaw"] for r in rows]), "e_yaw_along"),
        "yaw (yanal)":       (al * np.array([r["d_yaw"] for r in rows]), "e_yaw_lat"),
        "düşey konum (boyl.)": (-(al / h) * np.array([r["d_pos_d"] for r in rows]), "e_poz_d_along"),
        "düşey konum (yanal)": (-(la / h) * np.array([r["d_pos_d"] for r in rows]), "e_poz_d_lat"),
        "yatay konum (boyl.)": (np.array([r["d_pos_along"] for r in rows]), "e_poz_yatay_along"),
        "yatay konum (yanal)": (np.array([r["d_pos_lat"] for r in rows]), "e_poz_yatay_lat"),
    }
    out = {}
    for ad_, (x, ykey) in T.items():
        y = np.array([r[ykey] for r in rows])
        b, r2, sg, n = ols(x.reshape(-1, 1), y)
        out[ad_] = {"katsayi": b[0], "R2": r2, "artik_sigma_m": sg, "n": n}
    return out


def regresyon(rows, yalniz_tutum):
    """Geometrik model regresyonu; (boylamasına, yanal) sonuçları."""
    h = np.array([r["irtifa"] for r in rows])
    al = np.array([r["along"] for r in rows])
    la = np.array([r["lat"] for r in rows])
    sec2_al = 1.0 + (al / h) ** 2
    sec2_la = 1.0 + (la / h) ** 2
    dp = np.array([r["d_pitch"] for r in rows])
    dr = np.array([r["d_roll"] for r in rows])
    dy = np.array([r["d_yaw"] for r in rows])
    dd = np.array([r["d_pos_d"] for r in rows])
    X_long = [h * dp * sec2_al, -la * dy]
    X_lat = [-h * dr * sec2_la, al * dy]
    adlar = ["pitch", "yaw"] if yalniz_tutum else ["pitch", "yaw", "poz_d", "poz_yatay"]
    if not yalniz_tutum:
        X_long += [-(al / h) * dd, np.array([r["d_pos_along"] for r in rows])]
        X_lat += [-(la / h) * dd, np.array([r["d_pos_lat"] for r in rows])]
    y_long = np.array([r["e_toplam_along"] for r in rows])
    y_lat = np.array([r["e_toplam_lat"] for r in rows])
    b1, r1, s1, n1 = ols(np.column_stack(X_long), y_long)
    adlar_lat = ["roll"] + adlar[1:]
    b2, r2, s2, n2 = ols(np.column_stack(X_lat), y_lat)
    return ({"terimler": adlar, "katsayilar": b1, "R2": r1, "artik_sigma_m": s1, "n": n1},
            {"terimler": adlar_lat, "katsayilar": b2, "R2": r2, "artik_sigma_m": s2, "n": n2})


def rms(v):
    v = np.asarray([x for x in v if np.isfinite(x)], float)
    return float(np.sqrt(np.mean(v ** 2))) if v.size else float("nan")


def main():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kosular", nargs="+", help="tam görev koşu dizinleri")
    ap.add_argument("--out", required=True)
    ap.add_argument("--etiket", default="")
    ap.add_argument("--dunya", default=os.path.join(here, "gz_worlds/iha_arena_aruco.sdf"))
    a = ap.parse_args()

    rows, kosu_ad = [], []
    for d in a.kosular:
        try:
            rr = kosu_kareleri(d, a.dunya)
        except Exception as exc:                                     # noqa: BLE001
            print(f"  {d}: ATLANDI ({type(exc).__name__}: {exc})", file=sys.stderr)
            continue
        for r in rr:
            r["kosu"] = os.path.basename(d.rstrip("/"))
        rows += rr
        kosu_ad.append(os.path.basename(d.rstrip("/")))
        print(f"  {d}: {len(rr)} kare")
    if not rows:
        sys.exit("değerlendirilebilir kare yok")

    os.makedirs(a.out, exist_ok=True)
    keys = sorted({k for r in rows for k in r})
    with open(os.path.join(a.out, "butce_kare.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)

    butce = {k: rms([r[f"e_{k}"] for r in rows]) for k in KAYNAKLAR}
    rss = float(np.sqrt(sum(v ** 2 for v in butce.values())))
    olculen = rms([r["e_toplam"] for r in rows])
    sifir = rms([r["e_sifir"] for r in rows])
    reg_tutum = regresyon(rows, True)
    reg_tam = regresyon(rows, False)
    duy = duyarlilik(rows)
    rc_fark = rms([r.get("rc_log_fark_m", float("nan")) for r in rows])
    J = {"etiket": a.etiket, "kosular": kosu_ad, "n_kare": len(rows), "butce_rms_m": butce,
         "karekoklu_toplam_m": rss, "olculen_toplam_m": olculen, "tutarlilik_sifir_m": sifir,
         "regresyon_yalniz_tutum": {"boylamasina": reg_tutum[0], "yanal": reg_tutum[1]},
         "regresyon_tutum_ve_konum": {"boylamasina": reg_tam[0], "yanal": reg_tam[1]},
         "medyan_irtifa_m": float(np.median([r["irtifa"] for r in rows])),
         "medyan_yanal_ofset_m": float(np.median([abs(r["lat"]) for r in rows])),
         "kose_hata_px_rms": rms([r["kose_hata_px"] for r in rows]),
         "duyarlilik": duy, "ucus_ray_cast_farki_m": rc_fark}
    json.dump(J, open(os.path.join(a.out, "butce.json"), "w"), indent=1, ensure_ascii=False)

    L = [f"# Hata bütçesi{(' — ' + a.etiket) if a.etiket else ''}", "",
         f"Koşular: {', '.join(kosu_ad)} ({len(kosu_ad)} koşu, {len(rows)} tespit karesi). ",
         f"Üreten: `analiz/butce.py`. Medyan irtifa {J['medyan_irtifa_m']:.1f} m, "
         f"medyan |yanal ofset| {J['medyan_yanal_ofset_m']:.1f} m, köşe hatası RMS {J['kose_hata_px_rms']:.2f} px.", "",
         "## Tablo — kare başına yatay konum hatasına RMS katkı [m]", "",
         "| Kaynak | RMS katkı [m] |", "|---|---|"]
    for k in KAYNAKLAR:
        L.append(f"| {BASLIK[k]} | {butce[k]:.2f} |")
    L += [f"| **Bileşenlerin kareköklü toplamı** | **{rss:.2f}** |",
          f"| **Ölçülen toplam hata** | **{olculen:.2f}** |", "",
          f"Doğrulama — sayısal tutarlılık (gerçek poz + ideal köşeler, işaret düzleminde kesişim): "
          f"{sifir:.4f} m, sıfır olmalı.",
          f"Doğrulama — bu betiğin yeniden hesapladığı toplam ile UÇUŞTA kaydedilen ray-cast arasındaki "
          f"RMS fark: {rc_fark:.4f} m, sıfır olmalı (aynı kod yolu).", "",
          "Her satır, O KAYNAK TEK BAŞINA açılıp ışın-zemin kesişiminin yeniden koşulmasıyla ölçülmüştür",
          "(gerçek poz Gazebo'dan). Bileşenler bağımsız değildir ve kesişim doğrusal olmadığından",
          "kareköklü toplam ölçülen toplamla birebir eşit değildir.", "",
          "## Geometrik duyarlılıkların tek tek sınanması", "",
          "Her kaynak OAT ile yalıtılmış hatasına karşı KENDİ formülüyle uydurulur; katsayı 1'e yakınsa",
          "geometrik türetme doğrudur. (Çok değişkenli uyumda h, along, lat bir geçiş içinde neredeyse",
          "sabit olduğundan terimler eşdoğrusaldır; bu tablo o sorundan bağışıktır.)", "",
          "| Kaynak | katsayı | R² | artık σ [m] |", "|---|---|---|---|"]
    for ad_, v in duy.items():
        L.append(f"| {ad_} | {v['katsayi']:+.3f} | {v['R2']:.4f} | {v['artik_sigma_m']:.3f} |")
    L += ["", "## Geometrik model regresyonu (ölçülen toplam hataya)", ""]
    for ad_, reg in (("yalnız tutum", reg_tutum), ("tutum + konum", reg_tam)):
        for yon, rr in (("boylamasına", reg[0]), ("yanal", reg[1])):
            kat = ", ".join(f"{t}={v:+.3f}" for t, v in zip(rr["terimler"], rr["katsayilar"]))
            L.append(f"* **{ad_}, {yon}**: R² = {rr['R2']:.3f}, artık σ = {rr['artik_sigma_m']:.2f} m, "
                     f"n = {rr['n']}; katsayılar {kat}")
    L += ["", "Model: `e_boylamasına ~ b·h·δpitch·sec²θ_along + b·(−lat·δyaw)` (+ konum terimleri),",
          "`e_yanal ~ b·h·δroll·sec²θ_lat + b·(along·δyaw)` (+ konum terimleri). Katsayıların 1'e",
          "yakınlığı geometrik türetmenin doğruluğunu, R² ise modelin açıkladığı varyansı gösterir."]
    open(os.path.join(a.out, "butce.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
