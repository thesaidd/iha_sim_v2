#!/usr/bin/env python3
"""
iz_tam_ciz.py — Tam BAP görevi (Keşif İHA + Dalış İHA) bilimsel yörünge ve dalış profili figürü.

Üretilen figürler:
  1. <klasör>/iz_tam.png   : Sol panel = Kuşbakışı 2B yörünge (Gazebo gerçek pozu, WGS84 → PX4 NED; keşif uav0 + dalış uav1,
                             arama çemberi, 140 m direkler, binalar, gerçek ArUco ve LoRa hedef kestirimi, üsler).
                             Sağ üst = Zaman–İrtifa profili (uav0 100 m tarama → 160 m dönüş; uav1 anında kalkış → dalış →
                             ArUco okuma penceresi → 120 m tırmanış → dönüş/iniş).
                             Sağ alt = Dalış İHA'sının hedefe yaklaşma s–irtifa kesiti (dalış hattı, ArUco okuma kareleri,
                             3B 20 m durma ve pull-up dip noktası).
  2. --toplu <dosya.png>   : Birden çok tohum koşusunun kuşbakışı karşılaştırma paneli.
"""
import argparse
import csv
import json
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

SIM = os.path.expanduser("~/sim/iha_sim_v2")
sys.path.insert(0, SIM)
sys.path.insert(0, os.path.join(SIM, "gz_worlds"))
sys.path.insert(0, os.path.expanduser(os.environ.get("BAPP", "~/bapp")))

import senaryo as sn  # noqa: E402
from bap_geo.geodesy import MapProjection  # noqa: E402


def gercek_iz(K, orijin, model, adim=0.25):
    t, n, e, z = [], [], [], []
    son = -1e9
    p = os.path.join(K, "aruco_log/gercek_poz.csv")
    for r in csv.DictReader(open(p)):
        if r["ad"] != model:
            continue
        ts = float(r["t_sim"])
        if ts - son < adim:
            continue
        son = ts
        nn, ee = sn.gz_enu_ned(float(r["x_e"]), float(r["y_n"]), orijin)
        t.append(ts); n.append(nn); e.append(ee); z.append(float(r["z_u"]))
    return np.array(t), np.array(n), np.array(e), np.array(z)


def tek_kosu_ciz(K):
    S = sn.oku(os.path.join(K, "senaryo.json"))
    orijin = sn.dunya_orijini(os.path.join(SIM, S["dunya"]["kaynak_sdf"]))
    g, gc = S["gorev"], S["gercek"]
    mn, me = gc["ned"]

    t0, n0, e0, z0 = gercek_iz(K, orijin, "tulpar_0", adim=0.4)
    t1, n1, e1, z1 = gercek_iz(K, orijin, "advanced_plane_1", adim=0.15)
    t_ref = min(t0[0], t1[0])

    fig = plt.figure(figsize=(15, 8.5))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.25, 1.0], height_ratios=[1.0, 1.0], hspace=0.28, wspace=0.22)
    ax_map = fig.add_subplot(gs[:, 0])
    ax_alt = fig.add_subplot(gs[0, 1])
    ax_dive = fig.add_subplot(gs[1, 1])

    # --- 1) Kuşbakışı harita ---
    m0_air = z0 > 0.6
    m1_air = z1 > 0.6
    ax_map.plot(e0[m0_air], n0[m0_air], "-", color="#1f77b4", lw=1.6, label="Keşif İHA (uav0, Tulpar)", zorder=3)
    ax_map.plot(e1[m1_air], n1[m1_air], "-", color="#ff7f0e", lw=1.8, label="Dalış İHA (uav1, anında kalkış)", zorder=4)

    cn, ce = g["merkez_ned"]
    R = g["yaricap_m"]
    ang = np.linspace(0, 2 * math.pi, 361)
    ax_map.plot(ce + R * np.sin(ang), cn + R * np.cos(ang), "--", color="#d62728", lw=1.2,
                label=f"Arama çemberi (R={R:.0f} m)")

    for ad, en, ee, h, r in sn.engeller():
        kare = ad.startswith("direk")
        ax_map.add_patch(plt.Circle((ee, en), 7 if kare else r, color="k" if kare else "#cccccc", zorder=2))
        if kare:
            ax_map.annotate(f"{ad[-1]} ({h:.0f}m)", (ee, en), xytext=(4, 4), textcoords="offset points", fontsize=7.5)

    ax_map.plot(me, mn, "s", color="#2ca02c", ms=8, mfc="none", mew=2.0, label="ArUco marker (gerçek)", zorder=6)
    sonuc_yol = os.path.join(K, "sonuc.jsonl")
    sonuc = json.loads(open(sonuc_yol, encoding="utf-8").readlines()[-1]) if os.path.exists(sonuc_yol) else {}
    rap = sonuc.get("rapor")
    if isinstance(rap, dict) and rap.get("lat") is not None:
        rn, re_ = MapProjection(orijin[0], orijin[1]).project(rap["lat"], rap["lon"])
        ax_map.plot(re_, rn, "x", color="#e377c2", ms=9, mew=2.2, label="LoRa dalış hedefi (füzyon)", zorder=7)

    ax_map.plot(e0[0], n0[0], "^", color="#1f77b4", ms=9, mec="k", label="Keşif üssü (kalkış/iniş)", zorder=6)
    ax_map.plot(e1[0], n1[0], "^", color="#ff7f0e", ms=9, mec="k", label="Dalış üssü (N 200, E −950)", zorder=6)
    ax_map.set_aspect("equal")
    ax_map.grid(True, lw=0.35, alpha=0.6)
    ax_map.set_xlabel("Doğu [m]")
    ax_map.set_ylabel("Kuzey [m]")
    ax_map.set_title(f"Kuşbakışı Gerçek Yörünge — Tohum {gc['tohum']} ({os.path.basename(os.path.normpath(K))})", fontsize=10.5)
    ax_map.legend(fontsize=8, loc="lower left", framealpha=0.92)

    # --- 2) Zaman - İrtifa (eşzamanlı uçuş ve dikey ayrım) ---
    ax_alt.plot(t0 - t_ref, z0, "-", color="#1f77b4", lw=1.5, label="Keşif İHA (uav0)")
    ax_alt.plot(t1 - t_ref, z1, "-", color="#ff7f0e", lw=1.7, label="Dalış İHA (uav1)")

    # Dalışta ArUco okuma anlarını işaretle
    kp1 = os.path.join(K, "aruco_log_uav1/kareler.csv")
    okuma_ts = []
    if os.path.exists(kp1):
        okuma_ts = [float(r["t_cam_s"]) for r in csv.DictReader(open(kp1)) if int(r.get("n_det") or 0) > 0]
    if okuma_ts:
        ok_z = np.interp(okuma_ts, t1, z1)
        ax_alt.scatter(np.array(okuma_ts) - t_ref, ok_z, color="#2ca02c", s=22, zorder=6,
                       label=f"Dalışta ArUco okuma ({len(okuma_ts)} kare)")

    ax_alt.axhline(140.0, color="gray", ls=":", lw=0.9, label="Direk tepesi (140 m)")
    ax_alt.set_xlabel("Simülasyon zamanı [s]")
    ax_alt.set_ylabel("Yer irtifası [m]")
    ax_alt.set_title("Eşzamanlı İrtifa Profili ve Dikey Katman Ayrımı", fontsize=10)
    ax_alt.grid(True, lw=0.35, alpha=0.6)
    ax_alt.legend(fontsize=8, loc="upper left")

    # --- 3) Dalış kesiti (yatay mesafe vs irtifa) ---
    yon_deg = (sonuc.get("plan") or {}).get("yon_deg", 70.0)
    a_rad = math.radians(yon_deg)
    d_vec = (math.cos(a_rad), math.sin(a_rad))
    s1 = (n1 - mn) * d_vec[0] + (e1 - me) * d_vec[1]
    x1 = -(n1 - mn) * d_vec[1] + (e1 - me) * d_vec[0]
    mask_d = (s1 >= -300.0) & (s1 <= 220.0) & (np.abs(x1) < 80.0) & (z1 > 2.0) & (z1 < 105.0)
    if np.any(mask_d):
        # en düşük irtifaya inen kesintisiz geçişi (gerçek dalış + tırmanış bacağını) seç
        idx = np.where(mask_d)[0]
        kes = np.where(np.diff(idx) > 20)[0]
        parcalar = np.split(idx, kes + 1)
        idx = min(parcalar, key=lambda p_: float(np.min(z1[p_])))
        ax_dive.plot(s1[idx], z1[idx], "-", color="#ff7f0e", lw=2.0, label="Dalış + pull-up gerçek iz")
        i_dip = idx[int(np.argmin(z1[idx]))]
        ax_dive.plot(s1[i_dip], z1[i_dip], "v", color="#d62728", ms=8,
                     label=f"Gerçek dip irtifa: {z1[i_dip]:.1f} m")
    if okuma_ts:
        ok_s = np.interp(okuma_ts, t1, s1)
        ok_z = np.interp(okuma_ts, t1, z1)
        ax_dive.scatter(ok_s, ok_z, color="#2ca02c", s=30, zorder=6,
                        label=f"ArUco okuma penceresi ({len(okuma_ts)} kare)")
    ax_dive.axhline(8.0, color="#d62728", ls="--", lw=1.0, label="Güvenlik tabanı (8 m)")
    ax_dive.axvline(0.0, color="#2ca02c", ls=":", lw=1.1, label="Gerçek marker hizası (s=0)")
    ax_dive.set_xlim(-280, 180)
    ax_dive.set_ylim(0, 75)
    ax_dive.set_xlabel("Dalış hattı ilerlemesi s [m] (hedef = 0)")
    ax_dive.set_ylabel("Yer irtifası [m]")
    ax_dive.set_title("Dalış Profili, ArUco Okuma Penceresi ve Pull-Up Güvenliği", fontsize=10)
    ax_dive.grid(True, lw=0.35, alpha=0.6)
    ax_dive.legend(fontsize=8, loc="upper right")

    out_png = os.path.join(K, "iz_tam.png")
    fig.savefig(out_png, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(out_png)


def toplu_ciz(klasorler, cikti):
    k = len(klasorler)
    sut = min(3, k)
    sat = math.ceil(k / sut)
    fig, axs = plt.subplots(sat, sut, figsize=(5.6 * sut, 5.2 * sat), squeeze=False)
    for idx, K in enumerate(klasorler):
        ax = axs[idx // sut][idx % sut]
        S = sn.oku(os.path.join(K, "senaryo.json"))
        orijin = sn.dunya_orijini(os.path.join(SIM, S["dunya"]["kaynak_sdf"]))
        g, gc = S["gorev"], S["gercek"]
        mn, me = gc["ned"]
        _, n0, e0, z0 = gercek_iz(K, orijin, "tulpar_0", adim=0.5)
        _, n1, e1, z1 = gercek_iz(K, orijin, "advanced_plane_1", adim=0.3)
        ax.plot(e0[z0 > 0.6], n0[z0 > 0.6], "-", color="#1f77b4", lw=1.3, label="Keşif İHA (uav0)")
        ax.plot(e1[z1 > 0.6], n1[z1 > 0.6], "-", color="#ff7f0e", lw=1.5, label="Dalış İHA (uav1)")
        cn, ce = g["merkez_ned"]; R = g["yaricap_m"]
        ang = np.linspace(0, 2 * math.pi, 361)
        ax.plot(ce + R * np.sin(ang), cn + R * np.cos(ang), "--", color="#d62728", lw=1.1, label="Arama çemberi")
        for ad, en, ee, _h, r in sn.engeller():
            ax.add_patch(plt.Circle((ee, en), 7 if ad.startswith("direk") else r,
                                    color="k" if ad.startswith("direk") else "#cccccc", zorder=2))
        ax.plot(me, mn, "s", color="#2ca02c", ms=7, mfc="none", mew=1.8, label="Marker (gerçek)", zorder=5)
        ax.set_aspect("equal")
        ax.grid(True, lw=0.3, alpha=0.6)
        ax.set_title(f"{os.path.basename(os.path.normpath(K))} — tohum {gc['tohum']}", fontsize=9.5)
        ax.set_xlabel("Doğu [m]"); ax.set_ylabel("Kuzey [m]")
    for j in range(k, sat * sut):
        axs[j // sut][j % sut].axis("off")
    h, l = axs[0][0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=4, fontsize=9)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(cikti, dpi=155)
    plt.close(fig)
    print(cikti)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("klasorler", nargs="+")
    ap.add_argument("--toplu", default=None)
    a = ap.parse_args()
    for K in a.klasorler:
        tek_kosu_ciz(K)
    if a.toplu:
        toplu_ciz(a.klasorler, a.toplu)


if __name__ == "__main__":
    main()
