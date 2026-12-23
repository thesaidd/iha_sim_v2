#!/usr/bin/env python3
"""tutum_takip.py — PX4 .ulg uçuş loglarından tutum (pitch/yaw) takip ve kestirim hatası + kalkış sonrası yaw teşhisi.

Her koşu dizininde uav0.ulg (keşif; tarama fazı) ve uav1.ulg (dalış; dalış fazı) okunur. Zaman tabanı tuzağına
girmemek için YER GERÇEĞİ olarak log içindeki `vehicle_attitude_groundtruth` (PX4 saati, kestirimle birebir
eşzamanlı; SITL simülatör gerçeği) kullanılır — gercek_poz.csv (gz sim saati) ile çapraz saat hizalaması GEREKMEZ.
`--gercek-dogrula` ile istenirse aruco_log/gercek_poz.csv'den türetilen NED yaw (psi_ned = sarmala(90° − psi_enu))
çapraz-korelasyonla hizalanıp log-içi gerçekle karşılaştırılır (yalnız doğrulama; sonucu etkilemez).

ÇIKTI 1 — takip hatası (setpoint − kestirim) ve kestirim hatası (kestirim − gerçek), pitch & yaw, |hata| derece
          ort/medyan/p95; uav1 DALIŞ, uav0 TARAMA (Hold+şerit) penceresinde; pencereler veriden seçilir.
ÇIKTI 2 — kalkış sonrası yaw sapması teşhisi: EKF yaw − gerçek yaw zaman serisi (tepe, sönüm süresi, kalıcı
          20–120 s ortalama), mag gövde-bias durumları (states[19:22]), başlık-bağımlılığı (sert demir → başlıkta
          sinüs), mag füzyon kipi/sağlığı, kalkıştaki quaternion reset sayısı; temkinli yargı.

Kullanım: ~/bapp/.venv-ros/bin/python tutum_takip.py <kosu...> [--dalis-pencere a b] [--tarama-pencere a b]
          [--gercek-dogrula] [--json cikti.json]   (pencereler kalkıştan itibaren saniye)
"""
import argparse
import csv
import glob
import json
import math
import os

import numpy as np
from pyulog import ULog

TOPIKLER = ["vehicle_attitude", "vehicle_attitude_groundtruth", "vehicle_attitude_setpoint",
            "estimator_states", "estimator_status", "estimator_aid_src_mag", "vehicle_status",
            "vehicle_local_position"]


def euler_deg(q0, q1, q2, q3):
    """PX4 Hamilton quaternion (gövde FRD → NED) → (roll, pitch, yaw) derece. Dizi-uyumlu."""
    roll = np.degrees(np.arctan2(2 * (q0 * q1 + q2 * q3), 1 - 2 * (q1 * q1 + q2 * q2)))
    pitch = np.degrees(np.arcsin(np.clip(2 * (q0 * q2 - q3 * q1), -1.0, 1.0)))
    yaw = np.degrees(np.arctan2(2 * (q0 * q3 + q1 * q2), 1 - 2 * (q2 * q2 + q3 * q3)))
    return roll, pitch, yaw


def sarmala(x):
    return (x + 180.0) % 360.0 - 180.0


def interp_yaw(tq, t, yaw_deg):
    """Yaw'ı sarılma olmadan interpole et (radyanda unwrap)."""
    return np.degrees(np.interp(tq, t, np.unwrap(np.radians(yaw_deg))))


def ist(h):
    """|hata| dizisi → ort/medyan/p95 (derece)."""
    a = np.abs(h)
    if not len(a):
        return None
    return {"ort": round(float(np.mean(a)), 2), "med": round(float(np.median(a)), 2),
            "p95": round(float(np.percentile(a, 95)), 2), "n": int(len(a))}


def adim_bak(tq, tr, vr):
    """Önceki-değer (step) arama: her tq için son tr<=tq'daki vr. nav_state gibi düşük hızlı sinyaller için."""
    idx = np.searchsorted(tr, tq, side="right") - 1
    idx = np.clip(idx, 0, len(vr) - 1)
    return vr[idx]


def en_uzun_blok(t, mask, maks_bosluk=2.0):
    """mask True örneklerinin, araları <= maks_bosluk olan en uzun bitişik bloğunun (t_bas, t_son)'u."""
    idx = np.where(mask)[0]
    if not len(idx):
        return None
    bloklar, b0 = [], idx[0]
    for a, b in zip(idx[:-1], idx[1:]):
        if t[b] - t[a] > maks_bosluk:
            bloklar.append((b0, a)); b0 = b
    bloklar.append((b0, idx[-1]))
    i0, i1 = max(bloklar, key=lambda p: t[p[1]] - t[p[0]])
    return float(t[i0]), float(t[i1])


def dalis_penceresi(tpos, alt, vz, nav_pos, tko, esik=1.0, min_dusus=8.0):
    """OFFBOARD (nav=14) + kalkış sonrası en dik sürekli alçalma segmenti (en çok irtifa kaybeden blok)."""
    k = max(1, int(round(len(tpos) / (tpos[-1] - tpos[0]))))     # ~1 s pencere
    vzs = np.convolve(vz, np.ones(k) / k, mode="same")
    m = (tpos > tko) & (nav_pos == 14) & (alt > 2.0) & (vzs > esik)
    idx = np.where(m)[0]
    if not len(idx):
        return None
    bloklar, b0 = [], idx[0]
    for a, b in zip(idx[:-1], idx[1:]):
        if tpos[b] - tpos[a] > 1.5:
            bloklar.append((b0, a)); b0 = b
    bloklar.append((b0, idx[-1]))
    puan = [(alt[i0] - alt[i1], i0, i1) for i0, i1 in bloklar]
    dusus, i0, i1 = max(puan)
    if dusus < min_dusus:
        return None
    return float(tpos[i0]), float(tpos[i1])


def tarama_penceresi(tpos, alt, nav_pos, tko, tirmanma_payi=15.0, bant=15.0):
    """Kalkış tırmanışı sonrası, seyir irtifasında (±bant), Hold(nav=4)+şerit(OFFBOARD=14) en uzun bitişik blok."""
    havada = (tpos > tko + tirmanma_payi) & (alt > 5.0)
    if not havada.any():
        return None
    seyir = float(np.median(alt[havada]))
    m = (tpos > tko + 5.0) & np.isin(nav_pos, [4, 14]) & (np.abs(alt - seyir) < bant)
    return en_uzun_blok(tpos, m)


def kalkis_ani(d, t0):
    vs = d["vehicle_status"]
    tk = vs["takeoff_time"]
    tk = tk[tk > 0]
    if len(tk):
        return (int(tk[0]) - t0) / 1e6
    return 0.0


def takip_kestirim(d, t0, pen):
    """Pencere [t_bas,t_son] (log-göreli s) içinde pitch/yaw takip hatası (sp−kestirim) ve kestirim hatası (−gerçek)."""
    a = t0  # noqa
    rel = lambda ts: (ts.astype(np.int64) - t0) / 1e6
    va = d["vehicle_attitude"]; ta = rel(va["timestamp"])
    _, pa, ya = euler_deg(va["q[0]"], va["q[1]"], va["q[2]"], va["q[3]"])
    out = {}
    # Takip hatası: setpoint q_d → euler, setpoint zaman damgalarında değerlendir
    sp = d["vehicle_attitude_setpoint"]; tsp = rel(sp["timestamp"])
    qn = np.sqrt(sp["q_d[0]"] ** 2 + sp["q_d[1]"] ** 2 + sp["q_d[2]"] ** 2 + sp["q_d[3]"] ** 2)
    _, psp, ysp = euler_deg(sp["q_d[0]"], sp["q_d[1]"], sp["q_d[2]"], sp["q_d[3]"])
    ok = (tsp >= pen[0]) & (tsp <= pen[1]) & (qn > 0.5) & np.isfinite(psp)
    if ok.any():
        pa_i = np.interp(tsp[ok], ta, pa)
        ya_i = interp_yaw(tsp[ok], ta, ya)
        out["takip_hatasi"] = {"pitch_deg": ist(psp[ok] - pa_i),
                               "yaw_deg": ist(sarmala(ysp[ok] - ya_i))}
    # Kestirim hatası: gerçek (groundtruth) zaman damgalarında, pencere içinde
    gt = d["vehicle_attitude_groundtruth"]; tg = rel(gt["timestamp"])
    _, pg, yg = euler_deg(gt["q[0]"], gt["q[1]"], gt["q[2]"], gt["q[3]"])
    okg = (tg >= pen[0]) & (tg <= pen[1])
    if okg.any():
        pa_i = np.interp(tg[okg], ta, pa)
        ya_i = interp_yaw(tg[okg], ta, ya)
        out["kestirim_hatasi"] = {"pitch_deg": ist(pa_i - pg[okg]),
                                  "yaw_deg": ist(sarmala(ya_i - interp_yaw(tg[okg], tg, yg)))}
    return out


def yaw_teshis(d, t0, tko):
    """Kalkış sonrası yaw sapması teşhisi: EKF yaw − gerçek yaw; mag gövde-biası; başlık bağımlılığı; yargı."""
    rel = lambda ts: (ts.astype(np.int64) - t0) / 1e6
    va = d["vehicle_attitude"]; ta = rel(va["timestamp"])
    _, _, ya = euler_deg(va["q[0]"], va["q[1]"], va["q[2]"], va["q[3]"])
    gt = d["vehicle_attitude_groundtruth"]; tg = rel(gt["timestamp"])
    _, _, yg = euler_deg(gt["q[0]"], gt["q[1]"], gt["q[2]"], gt["q[3]"])
    rg, _, _ = euler_deg(gt["q[0]"], gt["q[1]"], gt["q[2]"], gt["q[3]"])
    ye = sarmala(ya - interp_yaw(ta, tg, yg))               # kestirim − gerçek
    roll_i = np.interp(ta, tg, rg)

    def pencere(a, b, rollmaks=None):
        m = (ta >= tko + a) & (ta <= tko + b)
        if rollmaks is not None:
            m &= np.abs(roll_i) < rollmaks
        return ye[m]

    # Tepe ve sönüm
    me = (ta >= tko - 1) & (ta <= tko + 15)
    tepe = ye[me][np.argmax(np.abs(ye[me]))] if me.any() else float("nan")
    tt, yy = ta[ta >= tko] - tko, np.abs(ye[ta >= tko])
    sonum = float("nan")
    for i in range(len(tt)):
        j = np.searchsorted(tt, tt[i] + 2.0)
        if np.all(yy[i:j] < 1.0):
            sonum = float(tt[i]); break
    kal = pencere(20, 120); kalL = pencere(20, 120, 15.0)

    # Başlık bağımlılığı (sert demir → başlıkta sinüs): ye ≈ A sin ψ + B cos ψ + C
    m = (ta >= tko + 20) & (ta <= tko + 120)
    genlik = sabit = float("nan")
    if m.sum() > 10:
        psi = np.radians(ya[m])
        A = np.c_[np.sin(psi), np.cos(psi), np.ones(psi.size)]
        c, *_ = np.linalg.lstsq(A, ye[m], rcond=None)
        genlik, sabit = float(np.hypot(c[0], c[1])), float(c[2])

    # Mag gövde-biası (states[19:22], Gauss) ve yer alanı (states[16:18])
    es = d["estimator_states"]; tes = rel(es["timestamp"])
    mb = np.c_[es["states[19]"], es["states[20]"], es["states[21]"]] * 1000.0   # mG
    ef = np.linalg.norm(np.c_[es["states[16]"], es["states[17]"], es["states[18]"]], axis=1)
    mm = (tes >= tko + 20) & (tes <= tko + 120)
    bvec = mb[mm].mean(axis=0) if mm.any() else np.zeros(3)
    bbuy = float(np.linalg.norm(bvec))
    bstd = float(np.linalg.norm(mb[mm].std(axis=0))) if mm.any() else float("nan")
    alan_G = float(np.median(ef[ef > 0])) if (ef > 0).any() else float("nan")
    esdeger = math.degrees(math.atan2(bbuy / 1000.0, alan_G)) if alan_G and not math.isnan(alan_G) else float("nan")

    # Füzyon kipi / sağlığı
    st = d["estimator_status"]; cmf = int(st["control_mode_flags"][-1])
    kip = "MAG_3D" if (cmf >> 5) & 1 else ("MAG_HDG" if (cmf >> 4) & 1 else "yok")
    gps_yaw = bool((cmf >> 22) & 1)
    hdg_tr = float(np.mean(st["hdg_test_ratio"][(rel(st["timestamp"]) >= tko) & (rel(st["timestamp"]) <= tko + 120)]))
    mag = d["estimator_aid_src_mag"]
    fused = float(mag["fused"].mean())
    qrc = va["quat_reset_counter"]
    mr = (ta >= tko - 5) & (ta <= tko + 30)
    resetler = int(qrc[mr].max() - qrc[mr].min()) if mr.any() else 0

    # Yargı (temkinli, sayıya dayalı)
    kalici = abs(float(np.mean(kal))) if len(kal) else float("nan")
    if kalici < 1.5 and esdeger < 1.5:
        yargi = ("EKF başlık yakınsama geçicisi: sapma kalkıştan sonra büyük, ~0'a söndü (kalıcı sapma yok); "
                 "mag gövde-biası küçük → sert demir DEĞİL")
    elif esdeger >= max(1.5, 0.6 * kalici):
        yargi = ("sert demir artığına uyumlu: kalıcı sapma var ve mag gövde-biası bunu açıklayacak büyüklükte")
    elif kalici >= 1.5:
        yargi = ("kalıcı küçük sapma var AMA mag gövde-biası (%.1f mG≈%.1f°) bunu açıklamıyor; başlık çoğunlukla "
                 "sabit (sinüs genliği %.1f°) → sert demir değil, mag gürültü/başlık referansı settling; BELİRSİZ"
                 % (bbuy, esdeger, genlik))
    else:
        yargi = "belirsiz"

    return {
        "kalkis_sonrasi_tepe_deg": round(float(tepe), 2), "sonum_suresi_s": (round(sonum, 1) if not math.isnan(sonum) else None),
        "kalici_20_120s": {"ort": round(float(np.mean(kal)), 2) if len(kal) else None,
                           "med": round(float(np.median(kal)), 2) if len(kal) else None,
                           "std": round(float(np.std(kal)), 2) if len(kal) else None,
                           "roll15_ort": round(float(np.mean(kalL)), 2) if len(kalL) else None},
        "baslik_bagimliligi": {"sinus_genlik_deg": round(genlik, 2), "sabit_deg": round(sabit, 2)},
        "mag_govde_biasi": {"buyukluk_mG": round(bbuy, 1), "std_mG": round(bstd, 1),
                            "esdeger_deg": round(esdeger, 2), "vektor_mG": [round(float(v), 1) for v in bvec]},
        "yer_alani_G": round(alan_G, 3), "mag_fuzyon_kipi": kip, "gps_yaw": gps_yaw,
        "mag_fused_oran": round(fused, 3), "hdg_test_orani_ort": round(hdg_tr, 3),
        "kalkista_quat_reset": resetler, "yargi": yargi,
    }


def gercek_dogrula(d, t0, csv_yol, model):
    """aruco_log/gercek_poz.csv (gz ENU, sim saati) → NED yaw; çapraz-korelasyonla PX4-içi gerçekle hizala (doğrulama)."""
    if not os.path.exists(csv_yol):
        return None
    rows = [r for r in csv.DictReader(open(csv_yol)) if r["ad"] == model]
    if len(rows) < 50:
        return None
    ts = np.array([float(r["t_sim"]) for r in rows])
    q = np.array([[float(r[k]) for k in ("qw", "qx", "qy", "qz")] for r in rows])
    _, _, psi_enu = euler_deg(q[:, 0], q[:, 1], q[:, 2], q[:, 3])    # FLU→ENU yaw (doğudan CCW)
    psi_ned = sarmala(90.0 - psi_enu)
    gt = d["vehicle_attitude_groundtruth"]; tg = (gt["timestamp"].astype(np.int64) - t0) / 1e6
    _, _, yg = euler_deg(gt["q[0]"], gt["q[1]"], gt["q[2]"], gt["q[3]"])
    # Ortak 50 Hz ızgara; gz serisini [-20,+20] s kaydırarak en iyi hizayı bul
    dt = 0.05
    gg = np.arange(tg[0], tg[-1], dt)
    ygg = interp_yaw(gg, tg, yg)
    en_iyi = (1e9, 0.0)
    for lag in np.arange(-20, 20, 0.1):
        yv = interp_yaw(gg, ts - lag, psi_ned)
        m = (gg > gg[0] + 25) & (gg < gg[-1] - 25)
        e = np.nanmean(np.abs(sarmala(yv[m] - ygg[m])))
        if e < en_iyi[0]:
            en_iyi = (float(e), float(lag))
    return {"hiza_lag_s": round(en_iyi[1], 2), "gz_vs_logici_yaw_ort_fark_deg": round(en_iyi[0], 2),
            "not": "lag = gz sim − PX4 saati farkı; fark küçükse log-içi gerçek gz gerçeğiyle tutarlı"}


def arac_olc(ulg, rol, args, csv_yol=None, model=None):
    u = ULog(ulg, TOPIKLER)
    d = {x.name: x.data for x in u.data_list}
    t0 = int(u.start_timestamp)
    rel = lambda ts: (ts.astype(np.int64) - t0) / 1e6
    tko = kalkis_ani(d, t0)
    lp = d["vehicle_local_position"]; tpos = rel(lp["timestamp"]); alt = -lp["z"]; vz = lp["vz"]
    vs = d["vehicle_status"]; nav_pos = adim_bak(tpos, rel(vs["timestamp"]), vs["nav_state"])

    if rol == "dalis":
        pen = (args.dalis_pencere if args.dalis_pencere else None)
        pen = (tko + pen[0], tko + pen[1]) if pen else dalis_penceresi(tpos, alt, vz, nav_pos, tko)
        faz_ad = "dalis"
    else:
        pen = (args.tarama_pencere if args.tarama_pencere else None)
        pen = (tko + pen[0], tko + pen[1]) if pen else tarama_penceresi(tpos, alt, nav_pos, tko)
        faz_ad = "tarama"

    o = {"arac": os.path.basename(ulg).replace(".ulg", ""), "rol": rol, "kalkis_s": round(tko, 1),
         "ucus_sonu_s": round(float(rel(np.array([u.last_timestamp]))[0]), 1)}
    if pen is None:
        o["faz"] = {"ad": faz_ad, "not": "pencere bulunamadı"}
        return o
    i0, i1 = np.searchsorted(tpos, pen[0]), np.searchsorted(tpos, min(pen[1], tpos[-1]))
    dz = float(alt[i0] - alt[min(i1, len(alt) - 1)])
    sure = pen[1] - pen[0]
    yatay = float(np.hypot(lp["x"][min(i1, len(alt) - 1)] - lp["x"][i0], lp["y"][min(i1, len(alt) - 1)] - lp["y"][i0]))
    o["faz"] = {"ad": faz_ad, "t_bas_s": round(pen[0], 1), "t_son_s": round(pen[1], 1), "sure_s": round(sure, 1),
                "irtifa_bas_m": round(float(alt[i0]), 1), "irtifa_son_m": round(float(alt[min(i1, len(alt) - 1)]), 1)}
    if faz_ad == "dalis" and sure > 0 and yatay > 1:
        o["faz"]["alcalma_hizi_ms"] = round(dz / sure, 2)
        o["faz"]["alcalma_acisi_deg"] = round(math.degrees(math.atan2(dz, yatay)), 1)
    o.update(takip_kestirim(d, t0, pen))
    o["yaw_teshis"] = yaw_teshis(d, t0, tko)
    if args.gercek_dogrula and csv_yol:
        dg = gercek_dogrula(d, t0, csv_yol, model)
        if dg:
            o["yaw_teshis"]["gercek_dogrulama"] = dg
    return o


def kosu_olc(K, args):
    K = os.path.abspath(K)
    o = {"kosu": os.path.basename(K), "araclar": []}
    for arac, rol, model in (("uav0", "tarama", "tulpar_0"), ("uav1", "dalis", "advanced_plane_1")):
        ulg = os.path.join(K, arac + ".ulg")
        if not os.path.exists(ulg):
            continue
        csv_yol = os.path.join(K, "aruco_log", "gercek_poz.csv")
        o["araclar"].append(arac_olc(ulg, rol, args, csv_yol, model))
    return o


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kosular", nargs="+")
    ap.add_argument("--dalis-pencere", nargs=2, type=float, default=None, help="kalkıştan itibaren s: a b (uav1)")
    ap.add_argument("--tarama-pencere", nargs=2, type=float, default=None, help="kalkıştan itibaren s: a b (uav0)")
    ap.add_argument("--gercek-dogrula", action="store_true", help="gercek_poz.csv ile çapraz saat hizası doğrula")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    cikti = [kosu_olc(k, a) for k in a.kosular]
    print(json.dumps(cikti, ensure_ascii=False, indent=1))
    if a.json:
        json.dump(cikti, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
