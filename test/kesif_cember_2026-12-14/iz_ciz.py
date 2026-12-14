#!/usr/bin/env python3
"""
Keşif uçuşu kuşbakışı iz figürü (rapor için): gz GERÇEK pozundan uçak izi, faz renkleriyle (kalkış + bekleme, transit,
tarama, çıkış, dönüş + iniş); kalkış/iniş noktası, tespit anı, çember dışı anı, arama çemberi, direkler/binalar,
marker gerçeği ve son LoRa raporu (kestirim). Eksenler PX4 NED (uav0 home), yatay Doğu, dikey Kuzey [m];
gz ENU → NED senaryo.gz_enu_ned (WGS84 NavSat → PX4 map_projection) ile.

Kullanım (SIM klasöründen, bapp .venv-ros python ile):
  python test/kesif_cember_2026-12-14/iz_ciz.py <koşu_klasörü> [...]           → her klasöre iz.png
  python test/kesif_cember_2026-12-14/iz_ciz.py --toplu cikti.png k1 k2 ...    → ayrıca tüm koşular tek figürde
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

FAZ_RENK = [("kalkış + bekleme", "#7f7f7f"), ("transit", "#1f77b4"), ("tarama", "#2ca02c"),
            ("çıkış", "#ff7f0e"), ("dönüş + iniş", "#9467bd")]


def olaylar(K):
    ilk = {}
    for s in open(os.path.join(K, "olaylar.jsonl"), encoding="utf-8"):
        o = json.loads(s)
        ilk.setdefault(o["faz"], o)
    return ilk


def sim_duvar(K):
    """(sim, duvar) çiftleri — kareler.csv (t_cam_s = gz sim saati, wall_s)."""
    s, w = [], []
    for r in csv.DictReader(open(os.path.join(K, "aruco_log/kareler.csv"))):
        s.append(float(r["t_cam_s"]))
        w.append(float(r["wall_s"]))
    return np.array(s), np.array(w)


def iz(K, orijin, model="tulpar_0", adim=0.5):
    t, n, e, z = [], [], [], []
    son = -1e9
    for r in csv.DictReader(open(os.path.join(K, "aruco_log/gercek_poz.csv"))):
        if r["ad"] != model:
            continue
        ts = float(r["t_sim"])
        if ts - son < adim:
            continue
        son = ts
        nn, ee = sn.gz_enu_ned(float(r["x_e"]), float(r["y_n"]), orijin)
        t.append(ts); n.append(nn); e.append(ee); z.append(float(r["z_u"]))
    return np.array(t), np.array(n), np.array(e), np.array(z)


def son_rapor(K, orijin):
    """Son LoRa raporu: enlem/boylamı dünya orijinli NED'e (izle aynı çerçeve); hata etiketi degerlendirme.json'dan
    (EKF referansında, degerlendir.py ile birebir aynı sayı)."""
    rows = list(csv.DictReader(open(os.path.join(K, "aruco_log/rapor.csv"))))
    if not rows:
        return None
    r = rows[-1]
    n, e = MapProjection(orijin[0], orijin[1]).project(float(r["lat"]), float(r["lon"]))
    hata = None
    p = os.path.join(K, "degerlendirme.json")
    if os.path.exists(p):
        hata = json.load(open(p)).get("rapor", {}).get("son_hata_m")
    return n, e, float(r["s95"]), int(r["n_obs"]), hata


def ciz(ax, K, baslik=True, efsane=True, eksen=None):
    S = sn.oku(os.path.join(K, "senaryo.json"))
    orijin = sn.dunya_orijini(os.path.join(SIM, S["dunya"]["kaynak_sdf"]))
    O = olaylar(K)
    ts, n, e, z = iz(K, orijin)
    s_k, w_k = sim_duvar(K)

    def w2s(w):
        return float(np.interp(w, w_k, s_k))

    # faz sınırları (sim s)
    iz_t0 = None
    with open(os.path.join(K, "tarama_iz.csv")) as f:
        r = next(csv.DictReader(f), None)
        if r:
            iz_t0 = float(r["t_duvar"])
    sinir = [ts[0],
             w2s(O["tarama"]["t"]) if "tarama" in O else None,
             w2s(iz_t0) if iz_t0 else None,
             w2s(O["tespit"]["t"]) if "tespit" in O else (w2s(O["kesif_donus"]["t"]) if "kesif_donus" in O else None),
             w2s(O["kesif_donus"]["t"]) if "kesif_donus" in O else None,
             ts[-1] + 1]
    havada = z > 0.5
    for i, (ad, renk) in enumerate(FAZ_RENK):
        a, b = sinir[i], sinir[i + 1]
        if a is None or b is None:
            continue
        m = (ts >= a) & (ts <= b) & (havada | (i == 4))
        if m.any():
            ax.plot(e[m], n[m], "-", color=renk, lw=1.4, label=ad, zorder=3)

    g, gc = S["gorev"], S["gercek"]
    cn, ce = g["merkez_ned"]
    R = g["yaricap_m"]
    a = np.linspace(0, 2 * math.pi, 361)
    ax.plot(ce + R * np.sin(a), cn + R * np.cos(a), "--", color="#d62728", lw=1.2, label=f"arama çemberi (R {R:.0f} m)")
    ax.plot(ce, cn, "+", color="#d62728", ms=8)
    for ad, en, ee, h, r in sn.engeller():
        kare = ad.startswith("direk")
        ax.add_patch(plt.Circle((ee, en), 6 if kare else r, color="k" if kare else "#bbbbbb", zorder=2,
                                label=None))
        if kare:
            ax.annotate(f"direk {ad[-1]} ({h:.0f} m)", (ee, en), xytext=(4, 4), textcoords="offset points", fontsize=7)
    mn, me = gc["ned"]
    ax.plot(me, mn, "s", color="k", ms=6, mfc="none", mew=1.5, label="marker (gerçek)", zorder=5)
    rp = son_rapor(K, orijin)
    if rp:
        h = rp[4] if rp[4] is not None else math.hypot(rp[0] - mn, rp[1] - me)
        ax.plot(rp[1], rp[0], "x", color="#e377c2", ms=8, mew=2, zorder=6,
                label=f"son LoRa raporu (hata {h:.2f} m, σ95 {rp[2]:.1f} m)")
    ax.plot(e[0], n[0], "^", color="k", ms=9, label="kalkış (el fırlatma)", zorder=6)
    ax.plot(e[-1], n[-1], "v", color="#9467bd", ms=9, label=f"iniş ({math.hypot(n[-1], e[-1]):.1f} m)", zorder=6)
    for faz, isaret, renk, et in (("tespit", "*", "#2ca02c", "ilk tespit"), ("kesif_cember_disi", "o", "#ff7f0e",
                                                                              "marker'dan 250 m")):
        if faz in O:
            t = w2s(O[faz]["t"])
            i = int(np.argmin(np.abs(ts - t)))
            ax.plot(e[i], n[i], isaret, color=renk, ms=11 if isaret == "*" else 7, mec="k", zorder=7, label=et)
    ax.set_aspect("equal")
    ax.grid(True, lw=0.3, alpha=0.6)
    ax.set_xlabel("Doğu [m]")
    ax.set_ylabel("Kuzey [m]")
    if baslik:
        ax.set_title(f"{os.path.basename(os.path.normpath(K))} — tohum {gc['tohum']}, marker merkeze "
                     f"{gc['merkeze_r_m']:.0f} m", fontsize=9)
    if eksen:
        ax.set_xlim(*eksen[0])
        ax.set_ylim(*eksen[1])
    if efsane:
        ax.legend(fontsize=7, loc="best", framealpha=0.9)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("klasorler", nargs="+")
    ap.add_argument("--toplu", default=None, help="tüm koşular tek figür (PNG)")
    a = ap.parse_args()
    for K in a.klasorler:
        fig, ax = plt.subplots(figsize=(8, 8))
        ciz(ax, K)
        fig.tight_layout()
        fig.savefig(os.path.join(K, "iz.png"), dpi=160)
        plt.close(fig)
        print(os.path.join(K, "iz.png"))
    if a.toplu:
        k = len(a.klasorler)
        sut = min(3, k)
        sat = math.ceil(k / sut)
        fig, axs = plt.subplots(sat, sut, figsize=(5.2 * sut, 5.2 * sat), squeeze=False)
        # ortak eksen sınırları (tüm koşuların izleri + çember), karşılaştırılabilir ölçek
        xs, ys = [], []
        for K in a.klasorler:
            S = sn.oku(os.path.join(K, "senaryo.json"))
            _, n, e, _ = iz(K, sn.dunya_orijini(os.path.join(SIM, S["dunya"]["kaynak_sdf"])), adim=2.0)
            xs += [e.min(), e.max()]
            ys += [n.min(), n.max()]
        pay = 30.0
        eksen = ((min(xs) - pay, max(xs) + pay), (min(ys) - pay, max(ys) + pay))
        for i, K in enumerate(a.klasorler):
            ciz(axs[i // sut][i % sut], K, efsane=False, eksen=eksen)
        h, l = axs[0][0].get_legend_handles_labels()
        bos = [axs[j // sut][j % sut] for j in range(k, sat * sut)]
        for ax in bos:
            ax.axis("off")
        # koşuya özgü etiketler (rapor hatası, iniş uzaklığı) genelleştirilir; değerler her panelin başlığında değil, tabloda
        genel = {"son LoRa raporu": "son LoRa raporu (kestirim)", "iniş": "iniş noktası"}
        l = [next((v for k_, v in genel.items() if x.startswith(k_ + " (")), x) for x in l]
        if bos:
            bos[0].legend(h, l, loc="center", fontsize=9, frameon=False)
        else:
            fig.legend(h, l, loc="lower center", ncol=4, fontsize=8)
        fig.tight_layout()
        fig.savefig(a.toplu, dpi=150)
        plt.close(fig)
        print(a.toplu)


if __name__ == "__main__":
    main()
