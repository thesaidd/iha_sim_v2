#!/usr/bin/env python3
"""
rapor_analiz.py — Çoklu tohum tam BAP görevi: araştırma raporu için tablo (Markdown + CSV) ve şekil (PNG 300 dpi + PDF) üreteci.

Girdi: gorev_tam.sh çıktı klasörleri (t1, t2, ...). Her klasörde tam_degerlendirme.json, senaryo.json, sonuc.jsonl,
aruco_log/ (keşif) ve aruco_log_uav1/ (dalış) bulunmalı. Gerçek değerler ("gercek", gercek_poz.csv) yalnız burada,
uçuş sonrası değerlendirmede kullanılır.

Kullanım:
  ~/bapp/.venv-ros/bin/python test/gorev_tam_rapor_2026-12-15/rapor_analiz.py t1 t2 ... --out rapor
"""
import argparse
import csv
import json
import math
import os
import statistics as st
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon  # noqa: E402
import numpy as np  # noqa: E402

SIM = os.path.expanduser("~/sim/iha_sim_v2")
sys.path.insert(0, SIM)
sys.path.insert(0, os.path.join(SIM, "test/gorev_tam_2026-12-15"))
sys.path.insert(0, os.path.expanduser(os.environ.get("BAPP", "~/bapp")))

import senaryo as sn  # noqa: E402
import gorev_durum as gd  # noqa: E402
from iz_tam_ciz import gercek_iz, toplu_ciz  # noqa: E402
from bap_geo.geodesy import MapProjection  # noqa: E402

plt.rcParams.update({"font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9, "legend.fontsize": 8,
                     "figure.dpi": 100, "savefig.dpi": 300})
RENK = plt.get_cmap("tab10")
BASLIK_EK = ""   # --etiket ile şekil başlıklarına eklenir (ör. " — gerçekçi hata modeli")
C0, C1 = "#1f77b4", "#ff7f0e"


# ----------------------------------------------------------------------------- veri okuma
def _csv(p):
    return list(csv.DictReader(open(p))) if os.path.exists(p) else []


def _f(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def kosu_oku(K):
    K = os.path.abspath(K)
    S = sn.oku(os.path.join(K, "senaryo.json"))
    td = json.load(open(os.path.join(K, "tam_degerlendirme.json"), encoding="utf-8"))
    sonuc = json.loads(open(os.path.join(K, "sonuc.jsonl"), encoding="utf-8").readlines()[-1])
    orijin = sn.dunya_orijini(os.path.join(SIM, S["dunya"]["kaynak_sdf"]))
    gc = S["gercek"]
    P_m = MapProjection(gc["lat"], gc["lon"])   # marker merkezli yerel düzlem: hata = (dN, dE)

    def hata_latlon(lat, lon):
        return P_m.project(lat, lon)

    def kareler(alt):
        geo = json.load(open(os.path.join(K, alt, "geo_ref.json")))
        P_ref = MapProjection(geo["lat"], geo["lon"])
        out = []
        for r in _csv(os.path.join(K, alt, "kareler.csv")):
            if int(r.get("n_det") or 0) <= 0 or _f(r.get("rc_n")) is None:
                continue
            la, lo = P_ref.reproject(float(r["rc_n"]), float(r["rc_e"]))
            dn, de = hata_latlon(la, lo)
            out.append({"t": float(r["t_cam_s"]), "side_px": _f(r["side_px"]), "dn": dn, "de": de,
                        "irtifa": -(_f(r["pose_d"]) or 0.0)})
        return out

    def raporlar(alt):
        out = []
        for r in _csv(os.path.join(K, alt, "rapor.csv")):
            dn, de = hata_latlon(float(r["lat"]), float(r["lon"]))
            out.append({"t": float(r["t_px4_s"]), "lat": float(r["lat"]), "lon": float(r["lon"]), "dn": dn, "de": de,
                        "hata": math.hypot(dn, de), "s95": float(r["s95"]), "n_obs": int(r["n_obs"])})
        return out

    def tespit_orani(alt):
        rows = _csv(os.path.join(K, alt, "degerlendirme.csv"))
        bek = [r for r in rows if r["beklenen"] == "True"]
        tes = [r for r in bek if int(r["n_det"] or 0) > 0]
        sahte = [r for r in rows if r["beklenen"] != "True" and int(r["n_det"] or 0) > 0]
        rc = [_f(r.get("rc_hata")) for r in rows if int(r["n_det"] or 0) > 0 and _f(r.get("rc_hata")) is not None]
        detr = [r for r in rows if int(r["n_det"] or 0) > 0]
        kaynak = {a: [abs(v) for v in (_f(r.get(a)) for r in detr) if v is not None]
                  for a in ("rc_gercekpoz_hata", "px4_poz_hata_yatay", "px4_poz_hata_d", "px4_roll_hata",
                            "px4_pitch_hata", "px4_yaw_hata", "kose_hata_px")}
        return {"kare": len(rows), "beklenen": len(bek), "tespit": len(tes), "sahte": len(sahte), "kaynak": kaynak,
                "tespitli_toplam": sum(1 for r in rows if int(r["n_det"] or 0) > 0), "rc_hata": rc}

    t0, n0, e0, z0 = gercek_iz(K, orijin, "tulpar_0", adim=0.2)
    t1, n1, e1, z1 = gercek_iz(K, orijin, "advanced_plane_1", adim=0.1)
    return {"K": K, "ad": os.path.basename(K), "S": S, "td": td, "sonuc": sonuc, "gc": gc, "orijin": orijin,
            "kare0": kareler("aruco_log"), "kare1": kareler("aruco_log_uav1"),
            "rap0": raporlar("aruco_log"), "rap1": raporlar("aruco_log_uav1"),
            "det0": tespit_orani("aruco_log"), "det1": tespit_orani("aruco_log_uav1"),
            "iz0": (t0, n0, e0, z0), "iz1": (t1, n1, e1, z1)}


def dalis_ekseni(k):
    """Dalış hattı ekseninde (s ileri, x sağ; hedef = gerçek marker) uav1 izi."""
    yon = math.radians((k["sonuc"].get("plan") or {}).get("yon_deg", 0.0))
    mn, me = k["gc"]["ned"]
    t1, n1, e1, z1 = k["iz1"]
    s = (n1 - mn) * math.cos(yon) + (e1 - me) * math.sin(yon)
    x = -(n1 - mn) * math.sin(yon) + (e1 - me) * math.cos(yon)
    m = (s >= -320) & (s <= 220) & (np.abs(x) < 80) & (z1 > 2) & (z1 < 105)
    idx = np.where(m)[0]
    if len(idx) == 0:
        return None
    parcalar = np.split(idx, np.where(np.diff(idx) > 20)[0] + 1)
    idx = min(parcalar, key=lambda p: float(np.min(z1[p])))
    return {"t": t1[idx], "s": s[idx], "x": x[idx], "z": z1[idx]}


def ayrim_zaman(k):
    t0, n0, e0, z0 = k["iz0"]
    t1, n1, e1, z1 = k["iz1"]
    m = (t1 >= t0[0]) & (t1 <= t0[-1]) & (z1 > 1.0)
    ts = t1[m]
    nn, ee, zz = (np.interp(ts, t0, a) for a in (n0, e0, z0))
    both = zz > 1.0
    d3 = np.sqrt((n1[m] - nn) ** 2 + (e1[m] - ee) ** 2 + (z1[m] - zz) ** 2)
    return ts[both], d3[both]


# ----------------------------------------------------------------------------- yardımcılar
def ist(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return {"n": 0}
    return {"n": len(xs), "ort": st.mean(xs), "std": st.stdev(xs) if len(xs) > 1 else 0.0, "medyan": st.median(xs),
            "min": min(xs), "max": max(xs)}


def f(x, d=2):
    return "—" if x is None else (f"{x:.{d}f}" if isinstance(x, (int, float)) else str(x))


def kaydet(fig, out, ad):
    for uz in ("png", "pdf"):
        fig.savefig(os.path.join(out, f"{ad}.{uz}"), bbox_inches="tight")
    plt.close(fig)
    print(os.path.join(out, f"{ad}.png"))


def satir(k):
    td, gc, son = k["td"], k["gc"], k["sonuc"]
    g = td["guvenlik_gercek_poz"]
    ay = g.get("iki_iha_es_zamanli_ayrim") or {}
    r0, r1 = k["rap0"], k["rap1"]
    ok = son.get("okuma") or {}
    gcz = td["gorev_cizelgesi"]
    return {
        "kosu": k["ad"], "tohum": gc["tohum"], "durum": td["durum"],
        "faz": f"{gcz['tamamlanan_faz']}/{gcz['toplam_faz']}",
        "marker_lat": gc["lat"], "marker_lon": gc["lon"], "marker_merkeze_r_m": gc.get("merkeze_r_m"),
        "tespit_sn": gcz["faz_zamanlari_sn"].get("tespit"),
        "lora_kalkis_sn": gcz["lora_kalkis_tepki_sn"],
        "kesif_kare_beklenen": k["det0"]["beklenen"], "kesif_kare_tespit": k["det0"]["tespit"],
        "kesif_sahte": k["det0"]["sahte"], "kesif_kare_toplam": k["det0"]["kare"],
        "kesif_kare_rc_medyan_m": st.median(k["det0"]["rc_hata"]) if k["det0"]["rc_hata"] else None,
        "lora_rapor_n": len(r0),
        "ilk_rapor_hata_m": r0[0]["hata"] if r0 else None, "ilk_rapor_s95_m": r0[0]["s95"] if r0 else None,
        "son_rapor_lat": r0[-1]["lat"] if r0 else None, "son_rapor_lon": r0[-1]["lon"] if r0 else None,
        "son_rapor_dn_m": r0[-1]["dn"] if r0 else None, "son_rapor_de_m": r0[-1]["de"] if r0 else None,
        "son_rapor_hata_m": r0[-1]["hata"] if r0 else None, "son_rapor_s95_m": r0[-1]["s95"] if r0 else None,
        "son_rapor_n_obs": r0[-1]["n_obs"] if r0 else None,
        "rapor_s95_icinde_oran": (sum(r["hata"] <= r["s95"] for r in r0) / len(r0)) if r0 else None,
        "kilitli_hedef_hata_m": td["hedef_dinamik_guncelleme"].get("son_kilitli_rapor_hata_m"),
        "dalis_okuma_kare": ok.get("n"), "dalis_okuma_max_px": ok.get("kenar_max_px"),
        "dalis_ilk_okuma_3b_m": (ok.get("ilk") or {}).get("mesafe_3b_m"),
        "dalis_sahte": k["det1"]["sahte"],
        "dalis_fuzyon_hata_m": r1[-1]["hata"] if r1 else None, "dalis_fuzyon_s95_m": r1[-1]["s95"] if r1 else None,
        "dalis_yatay_gecis_m": g.get("uav1_hedefe_gercek_en_yakin_yatay_m"),
        "dalis_durma_3b_px4_m": (son.get("durma") or {}).get("3b_m"),
        "dalis_dip_irtifa_m": g.get("uav1_dalis_gercek_dip_irtifa_m"),
        "dalis_yanal_max_m": (son.get("dalis") or {}).get("en_buyuk_yanal_m"),
        "dalis_aci_deg": (son.get("dalis") or {}).get("olculen_aci_deg"),
        "iki_iha_min_3b_m": ay.get("en_kucuk_3b_m"),
        "uav0_engel_min_m": (g.get("uav0_engel") or {}).get("en_kucuk_m"),
        "uav1_engel_min_m": (g.get("uav1_engel") or {}).get("en_kucuk_m"),
        "uav0_inis_m": g.get("uav0_inis_yatay_m"), "uav1_inis_m": g.get("uav1_inis_yatay_m"),
        "trafik_kapisi": ((son.get("uav0") or {}).get("trafik_kapisi") or {}).get("durum"),
        "carpma_ihlal_yok": td["carpma_ve_ihlal_yok"],
        "toplam_sn": gcz["faz_zamanlari_sn"].get("tamam"),
        "rtf_ort": (td.get("rtf") or {}).get("ort"),
    }


# ----------------------------------------------------------------------------- şekiller
def sekil_konum_kestirimi(ks, out):
    """Her tohum: marker merkezli ±4 m yakın plan; kare başı ray-cast, LoRa füzyon izi, son rapor σ95, dalış füzyonu."""
    k_ = len(ks)
    sut = min(3, k_)
    sat = math.ceil(k_ / sut)
    fig, axs = plt.subplots(sat, sut, figsize=(4.2 * sut, 4.2 * sat), squeeze=False)
    lim = 4.0
    for k in ks:
        for r in (k["rap0"][-1:] + k["rap1"][-1:] + k["kare0"] + k["kare1"]):
            lim = max(lim, abs(r["dn"]) * 1.2, abs(r["de"]) * 1.2)
    lim = min(math.ceil(lim), 12)
    for i, k in enumerate(ks):
        ax = axs[i // sut][i % sut]
        gc = k["gc"]
        # marker köşeleri (marker merkezli NE → çizimde x=E, y=N)
        mn, me = gc["ned"]
        kose = [(e - me, n - mn) for n, e in gc["kose_ned"]]
        ax.add_patch(Polygon(kose, closed=True, fc="#2ca02c22", ec="#2ca02c", lw=1.5, label="Marker 2×2 m (gerçek)"))
        if k["kare0"]:
            ax.scatter([r["de"] for r in k["kare0"]], [r["dn"] for r in k["kare0"]], s=9, c="#7f7f7f", alpha=0.7,
                       label="Keşif kare başı ray-cast", zorder=3)
        if k["kare1"]:
            ax.scatter([r["de"] for r in k["kare1"]], [r["dn"] for r in k["kare1"]], s=12, marker="D", c="#ffbb78",
                       ec=C1, lw=0.5, label="Dalış kare başı ray-cast", zorder=3)
        r0 = k["rap0"]
        if r0:
            ax.plot([r["de"] for r in r0], [r["dn"] for r in r0], "-", color=C0, lw=1.0, alpha=0.8, zorder=4)
            ax.plot(r0[0]["de"], r0[0]["dn"], "o", color=C0, mfc="w", ms=6, zorder=5, label="İlk LoRa raporu")
            son = r0[-1]
            ax.plot(son["de"], son["dn"], "*", color=C0, ms=13, mec="k", mew=0.6, zorder=6,
                    label="Son LoRa raporu (dalış hedefi)")
            ang = np.linspace(0, 2 * math.pi, 200)
            ax.plot(son["de"] + son["s95"] * np.cos(ang), son["dn"] + son["s95"] * np.sin(ang), "--", color=C0,
                    lw=1.0, label="Son raporun σ95 çemberi")
        r1 = k["rap1"]
        if r1:
            ax.plot(r1[-1]["de"], r1[-1]["dn"], "P", color=C1, ms=10, mec="k", mew=0.6, zorder=6,
                    label="Dalış İHA kendi füzyonu (son)")
        ax.plot(0, 0, "+", color="k", ms=10, mew=1.2, zorder=7)
        ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim)
        ax.set_aspect("equal")
        ax.grid(True, lw=0.3, alpha=0.6)
        ax.set_title(f"{k['ad']} (tohum {gc['tohum']})")
        ax.set_xlabel("Doğu hatası ΔE [m]"); ax.set_ylabel("Kuzey hatası ΔN [m]")
        ax.text(0.02, 0.02, f"LoRa: {r0[-1]['hata']:.2f} m (σ95 {r0[-1]['s95']:.2f})\n"
                f"Dalış füzyonu: {r1[-1]['hata']:.2f} m" if r0 and r1 else "", transform=ax.transAxes,
                fontsize=7, va="bottom", bbox={"fc": "w", "alpha": 0.85, "lw": 0.3})
    for j in range(k_, sat * sut):
        axs[j // sut][j % sut].axis("off")
    fig.suptitle(f"Hedef konum kestirimi — gerçek marker merkezine göre (Gazebo gerçeği){BASLIK_EK}", fontsize=11)
    h, l = axs[0][0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=4, fontsize=8)
    fig.tight_layout(rect=(0, 0.05 if sat > 1 else 0.13, 1, 1))
    kaydet(fig, out, "sekil3_konum_kestirimi")


def sekil_rapor_yakinsama(ks, out):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4), gridspec_kw={"width_ratios": [1.4, 1]})
    for i, k in enumerate(ks):
        r0 = k["rap0"]
        if not r0:
            continue
        tek = {}
        for r in r0:                     # paso bittikten sonra aynı füzyon tekrar gönderilir: n_obs başına bir nokta
            tek[r["n_obs"]] = r
        nn = sorted(tek)
        a1.plot(nn, [tek[n]["hata"] for n in nn], "o-", color=RENK(i), ms=3.5, lw=1.4, label=f"{k['ad']}")
        a1.plot(nn, [tek[n]["s95"] for n in nn], ":", color=RENK(i), lw=1.2)
    a1.plot([], [], ":", color="k", label="σ95 (raporlanan belirsizlik)")
    a1.set_xlabel("Füzyondaki gözlem sayısı n_obs")
    a1.set_ylabel("Yatay hata [m]")
    a1.set_title("LoRa raporu: gerçek hata (düz) ve raporlanan σ95 (noktalı)")
    a1.grid(True, lw=0.3, alpha=0.6); a1.legend(fontsize=7, ncol=2)
    x = np.arange(len(ks))
    son = [k["rap0"][-1] if k["rap0"] else None for k in ks]
    a2.bar(x - 0.2, [r["hata"] if r else 0 for r in son], 0.4, color=C0, label="Son rapor hatası")
    a2.bar(x + 0.2, [r["s95"] if r else 0 for r in son], 0.4, color="#c7c7c7", ec="k", lw=0.4, label="σ95")
    for xi, r, k in zip(x, son, ks):
        if r:
            oran = 100 * sum(q["hata"] <= q["s95"] for q in k["rap0"]) / len(k["rap0"])
            a2.annotate(f"%{oran:.0f}\n≤σ95", (xi, max(r["hata"], r["s95"])), xytext=(0, 3),
                        textcoords="offset points", ha="center", fontsize=6.5)
    a2.set_xticks(x, [k["ad"] for k in ks])
    a2.set_ylabel("[m]")
    a2.set_ylim(0, 1.45 * max([r['s95'] for r in son if r] + [r['hata'] for r in son if r] + [1.0]))
    a2.set_title("Son rapor hatası, σ95 ve σ95 içinde kalan rapor oranı")
    a2.grid(True, axis="y", lw=0.3, alpha=0.6); a2.legend(fontsize=7, loc="upper left")
    fig.tight_layout()
    kaydet(fig, out, "sekil4_rapor_yakinsama")


def sekil_dogruluk_kutu(ks, out):
    gruplar = [
        ("Keşif\nkare başı\nray-cast", [x for k in ks for x in k["det0"]["rc_hata"]]),
        ("Keşif\nilk LoRa\nraporu", [k["rap0"][0]["hata"] for k in ks if k["rap0"]]),
        ("Keşif\nson LoRa\nraporu", [k["rap0"][-1]["hata"] for k in ks if k["rap0"]]),
        ("Dalış İHA\nkendi\nfüzyonu", [k["rap1"][-1]["hata"] for k in ks if k["rap1"]]),
        ("Dalış İHA\ngerçek yatay\ngeçiş", [k["td"]["guvenlik_gercek_poz"].get("uav1_hedefe_gercek_en_yakin_yatay_m")
                                         for k in ks]),
    ]
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    veri = [[x for x in g[1] if x is not None] for g in gruplar]
    ax.boxplot(veri, widths=0.5, showfliers=False, medianprops={"color": "#d62728"})
    rng = np.random.default_rng(0)
    for i, v in enumerate(veri, 1):
        jit = rng.uniform(-0.12, 0.12, len(v))
        ax.scatter(np.full(len(v), i) + jit, v, s=10 if len(v) > 20 else 26, alpha=0.55 if len(v) > 20 else 0.9,
                   color=C0 if i < 4 else C1, zorder=3)
        ax.annotate(f"medyan {st.median(v):.2f} m\nn={len(v)}", (i, max(v)), xytext=(0, 6),
                    textcoords="offset points", ha="center", fontsize=7)
    ax.set_xticks(range(1, len(gruplar) + 1), [g[0] for g in gruplar])
    ax.set_ylabel("Yatay hata [m]")
    ax.set_ylim(0, max(max(v) for v in veri) * 1.3)
    ax.set_title(f"Konum doğruluğu özeti — {len(ks)} tohum (Gazebo gerçeğine göre)")
    ax.grid(True, axis="y", lw=0.3, alpha=0.6)
    fig.tight_layout()
    kaydet(fig, out, "sekil5_dogruluk_ozeti")


def sekil_dalis(ks, out):
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(9, 7), sharex=True, gridspec_kw={"height_ratios": [1.5, 1]})
    for i, k in enumerate(ks):
        d = dalis_ekseni(k)
        if d is None:
            continue
        a1.plot(d["s"], d["z"], "-", color=RENK(i), lw=1.4, label=k["ad"])
        j = int(np.argmin(d["z"]))
        a1.plot(d["s"][j], d["z"][j], "v", color=RENK(i), ms=6)
        a2.plot(d["s"], d["x"], "-", color=RENK(i), lw=1.4)
        okuma = [r["t"] for r in k["kare1"]]
        if okuma:
            a1.scatter(np.interp(okuma, d["t"], d["s"]), np.interp(okuma, d["t"], d["z"]), s=12, color=RENK(i),
                       ec="k", lw=0.4, zorder=5)
    a1.scatter([], [], s=12, color="w", ec="k", lw=0.6, label="ArUco okuma karesi")
    a1.plot([], [], "v", color="k", label="pull-up dip noktası")
    a1.axhline(8.0, color="#d62728", ls="--", lw=1.0, label="Güvenlik tabanı 8 m")
    a1.axvline(0, color="#2ca02c", ls=":", lw=1.1)
    a1.set_ylim(0, 75); a1.set_ylabel("Yer irtifası [m]")
    a1.set_title("Dalış profilleri — dalış hattı ekseninde (s = 0: gerçek marker hizası)")
    a1.grid(True, lw=0.3, alpha=0.6); a1.legend(fontsize=7, ncol=4, loc="upper right")
    a2.axhline(0, color="k", lw=0.6)
    a2.axvline(0, color="#2ca02c", ls=":", lw=1.1)
    a2.set_ylim(-2, 2)
    a2.set_xlim(-260, 200)
    a2.set_xlabel("Dalış hattı ilerlemesi s [m]")
    a2.set_ylabel("Yanal sapma x [m]")
    a2.set_title("Gerçek marker merkezine göre yanal sapma")
    a2.grid(True, lw=0.3, alpha=0.6)
    fig.tight_layout()
    kaydet(fig, out, "sekil6_dalis_profilleri")


def sekil_tespit(ks, out):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
    for i, k in enumerate(ks):
        t1, n1, e1, z1 = k["iz1"]
        mn, me = k["gc"]["ned"]
        if k["kare1"]:
            tt = np.array([r["t"] for r in k["kare1"]])
            d3 = np.sqrt((np.interp(tt, t1, n1) - mn) ** 2 + (np.interp(tt, t1, e1) - me) ** 2
                         + np.interp(tt, t1, z1) ** 2)
            a1.plot(d3, [r["side_px"] for r in k["kare1"]], "o-", color=RENK(i), ms=3.5, lw=0.9, label=k["ad"])
    d = np.linspace(15, 90, 100)
    a1.plot(d, 2.0 * 1739 / d, "k:", lw=1.0, label="f·L/d (dik bakış üst sınırı)")
    a1.set_xlabel("Dalış İHA – marker 3B mesafe [m]")
    a1.set_ylabel("Marker kenarı [px]")
    a1.set_title("Dalış İHA burun kamerası (15° aşağı): okuma kareleri")
    a1.grid(True, lw=0.3, alpha=0.6); a1.legend(fontsize=7, ncol=2)
    x = np.arange(len(ks))
    oran0 = [100 * k["det0"]["tespit"] / k["det0"]["beklenen"] if k["det0"]["beklenen"] else 0 for k in ks]
    a2.bar(x, oran0, 0.6, color=C0)
    for xi, k, o in zip(x, ks, oran0):
        d0 = k["det0"]
        a2.annotate(f"{d0['tespit']}/{d0['beklenen']}\nsahte {d0['sahte']}/{d0['kare']}", (xi, o), xytext=(0, 3),
                    textcoords="offset points", ha="center", fontsize=6.5)
    a2.axhline(90, color="#d62728", ls="--", lw=1.0, label="H3 hedefi %90")
    a2.set_xticks(x, [k["ad"] for k in ks])
    a2.set_ylim(0, 118)
    a2.set_ylabel("Kare başına tespit oranı [%]")
    a2.set_title("Keşif İHA dik kamera, 100 m (marker tam kadrajdayken)")
    a2.grid(True, axis="y", lw=0.3, alpha=0.6); a2.legend(fontsize=7, loc="lower right")
    fig.tight_layout()
    kaydet(fig, out, "sekil7_tespit")


def sekil_ayrim(ks, out):
    fig, ax = plt.subplots(figsize=(9, 3.8))
    for i, k in enumerate(ks):
        ts, d3 = ayrim_zaman(k)
        if len(ts):
            ax.plot(ts - ts[0], d3, "-", color=RENK(i), lw=1.2,
                    label=f"{k['ad']} (en az {np.min(d3):.0f} m)")
    ax.axhline(40, color="#d62728", ls="--", lw=1.1, label="Ayrım kuralı 40 m")
    ax.set_yscale("log")
    ax.set_xlabel("Dalış İHA kalkışından bu yana süre [s] (sim)")
    ax.set_ylabel("İki İHA arası gerçek 3B mesafe [m]")
    ax.set_title("İki İHA eşzamanlı havadayken ayrım (Gazebo gerçeği)")
    ax.grid(True, which="both", lw=0.3, alpha=0.6); ax.legend(fontsize=7, ncol=2)
    fig.tight_layout()
    kaydet(fig, out, "sekil8_ayrim")


GANTT = [  # (şerit, başlangıç fazı, bitiş fazı, etiket, renk)
    ("Keşif", "kesif_kalkis", "tarama", "kalkış + tırmanış", "#aec7e8"),
    ("Keşif", "tarama", "tespit", "transit + tarama", C0),
    ("Keşif", "tespit", "kesif_donus", "çıkış", "#9edae5"),
    ("Keşif", "kesif_donus", "kesif_inis", "dönüş (160 m)", "#17becf"),
    ("Keşif", "kesif_inis", "kesif_disarm", "iniş", "#7f7f7f"),
    ("Dalış", "kamikaze_kalkis", "yaklasma", "kalkış", "#ffbb78"),
    ("Dalış", "yaklasma", "dalis", "yaklaşma + trafik kapısı", C1),
    ("Dalış", "dalis", "tirmanis", "dalış + okuma", "#d62728"),
    ("Dalış", "tirmanis", "kamikaze_donus", "tırmanış", "#ff9896"),
    ("Dalış", "kamikaze_donus", "kamikaze_inis", "dönüş (120 m)", "#c49c94"),
    ("Dalış", "kamikaze_inis", "kamikaze_disarm", "iniş", "#7f7f7f"),
]


def sekil_zaman_cizelgesi(ks, out):
    fig, ax = plt.subplots(figsize=(10, 0.9 * len(ks) + 1.4))
    yt, yl = [], []
    eklenen = set()
    for i, k in enumerate(ks):
        fz = k["td"]["gorev_cizelgesi"]["faz_zamanlari_sn"]
        for serit, a, b, et, renk in GANTT:
            if a not in fz or b not in fz:
                continue
            y = i * 2.4 + (0 if serit == "Keşif" else 1)
            ax.barh(y, fz[b] - fz[a], left=fz[a], height=0.8, color=renk, ec="k", lw=0.3,
                    label=f"{serit}: {et}" if (serit, et) not in eklenen else None)
            eklenen.add((serit, et))
        for nm, mk in (("tespit", "*"), ("okuma", "o")):
            if nm in fz:
                ax.plot(fz[nm], i * 2.4 + (0 if nm == "tespit" else 1), mk, color="k", ms=6)
        yt += [i * 2.4, i * 2.4 + 1]
        yl += [f"{k['ad']} keşif", f"{k['ad']} dalış"]
    ax.plot([], [], "*", color="k", label="ilk ArUco tespiti")
    ax.plot([], [], "o", color="k", label="dalışta ilk okuma")
    ax.set_yticks(yt, yl, fontsize=7.5)
    ax.invert_yaxis()
    ax.set_xlabel("Görev zamanı [s] (duvar saati, hazırlıktan itibaren)")
    ax.set_title("19 fazlı görev çizelgesi — eşzamanlı iki İHA zaman çizgisi")
    ax.grid(True, axis="x", lw=0.3, alpha=0.6)
    ax.legend(fontsize=6.5, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.16 - 0.02 * (6 - len(ks))))
    fig.tight_layout()
    kaydet(fig, out, "sekil2_zaman_cizelgesi")


# ----------------------------------------------------------------------------- tablolar
def tablolar(ks, rows, out):
    with open(os.path.join(out, "kosular.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

    L = []
    L.append("## Tablo 1 — Koşu başına görev sonucu\n")
    L.append("| Koşu | Tohum | Sonuç | Faz | Tespit [s] | LoRa→kalkış [s] | Trafik kapısı | Toplam [s] | RTF | Çarpma/ihlal |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        L.append(f"| {r['kosu']} | {r['tohum']} | {r['durum']} | {r['faz']} | {f(r['tespit_sn'], 1)} | "
                 f"{f(r['lora_kalkis_sn'], 1)} | {r['trafik_kapisi']} | {f(r['toplam_sn'], 0)} | {f(r['rtf_ort'])} | "
                 f"{'yok' if r['carpma_ihlal_yok'] else 'VAR'} |")

    L.append("\n## Tablo 2 — Hedef koordinatı: gerçek ve kestirilen (WGS84)\n")
    L.append("| Koşu | Gerçek enlem | Gerçek boylam | Kestirilen enlem (son LoRa) | Kestirilen boylam | ΔN [m] | ΔE [m] | "
             "Hata [m] | σ95 [m] | n_obs | Raporların σ95 içinde oranı |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        L.append(f"| {r['kosu']} | {r['marker_lat']:.7f} | {r['marker_lon']:.7f} | {f(r['son_rapor_lat'], 7)} | "
                 f"{f(r['son_rapor_lon'], 7)} | {f(r['son_rapor_dn_m'])} | {f(r['son_rapor_de_m'])} | "
                 f"**{f(r['son_rapor_hata_m'])}** | {f(r['son_rapor_s95_m'])} | {r['son_rapor_n_obs']} | "
                 f"{f(100 * r['rapor_s95_icinde_oran'], 1)} % ({r['lora_rapor_n']} rapor) |")

    L.append("\n## Tablo 3 — Tespit ve dalış\n")
    L.append("| Koşu | Keşif tespit/beklenen | Keşif sahte | Kare başı ray-cast medyan [m] | İlk rapor hata [m] | "
             "Dalış okuma [kare] | Okuma max [px] | İlk okuma 3B [m] | Dalış sahte | Dalış füzyon hata [m] | "
             "Gerçek yatay geçiş [m] | Durma 3B [m] | Dip irtifa [m] | Yanal max [m] |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        oran = 100 * r["kesif_kare_tespit"] / r["kesif_kare_beklenen"] if r["kesif_kare_beklenen"] else None
        L.append(f"| {r['kosu']} | {r['kesif_kare_tespit']}/{r['kesif_kare_beklenen']} ({f(oran, 1)} %) | "
                 f"{r['kesif_sahte']}/{r['kesif_kare_toplam']} | {f(r['kesif_kare_rc_medyan_m'])} | "
                 f"{f(r['ilk_rapor_hata_m'])} | {r['dalis_okuma_kare']} | {f(r['dalis_okuma_max_px'], 0)} | "
                 f"{f(r['dalis_ilk_okuma_3b_m'], 1)} | {r['dalis_sahte']} | {f(r['dalis_fuzyon_hata_m'])} | "
                 f"**{f(r['dalis_yatay_gecis_m'])}** | {f(r['dalis_durma_3b_px4_m'])} | {f(r['dalis_dip_irtifa_m'])} | "
                 f"{f(r['dalis_yanal_max_m'], 1)} |")

    L.append("\n## Tablo 4 — Güvenlik (Gazebo gerçeği)\n")
    L.append("| Koşu | İki İHA min 3B [m] | Keşif engel min [m] | Dalış engel min [m] | Keşif iniş sapması [m] | "
             "Dalış iniş sapması [m] |")
    L.append("|---|---|---|---|---|---|")
    for r in rows:
        L.append(f"| {r['kosu']} | {f(r['iki_iha_min_3b_m'], 1)} | {f(r['uav0_engel_min_m'], 1)} | "
                 f"{f(r['uav1_engel_min_m'], 1)} | {f(r['uav0_inis_m'])} | {f(r['uav1_inis_m'])} |")

    metr = [
        ("Son LoRa raporu yatay hata [m]", "son_rapor_hata_m"),
        ("Son LoRa raporu σ95 [m]", "son_rapor_s95_m"),
        ("İlk LoRa raporu yatay hata [m]", "ilk_rapor_hata_m"),
        ("Dalış İHA'nın kilitlediği hedef hatası [m]", "kilitli_hedef_hata_m"),
        ("Dalış İHA kendi füzyon hatası [m]", "dalis_fuzyon_hata_m"),
        ("Dalış gerçek yatay geçiş [m]", "dalis_yatay_gecis_m"),
        ("Dalış durma 3B (PX4) [m]", "dalis_durma_3b_px4_m"),
        ("Dalış gerçek dip irtifa [m]", "dalis_dip_irtifa_m"),
        ("Dalışta okunan kare", "dalis_okuma_kare"),
        ("İlk tespit zamanı [s]", "tespit_sn"),
        ("LoRa → kalkış tepkisi [s]", "lora_kalkis_sn"),
        ("İki İHA min 3B ayrım [m]", "iki_iha_min_3b_m"),
        ("Keşif iniş sapması [m]", "uav0_inis_m"),
        ("Dalış iniş sapması [m]", "uav1_inis_m"),
        ("Toplam görev süresi [s]", "toplam_sn"),
    ]
    L.append(f"\n## Tablo 5 — Tohumlar arası istatistik (n = {len(rows)})\n")
    L.append("| Ölçüt | Ortalama | Std | Medyan | Min | Maks |")
    L.append("|---|---|---|---|---|---|")
    ozet = {}
    for et, a in metr:
        s = ist([r[a] for r in rows])
        ozet[a] = s
        if s["n"]:
            L.append(f"| {et} | {f(s['ort'])} | {f(s['std'])} | {f(s['medyan'])} | {f(s['min'])} | {f(s['max'])} |")

    kare_rc = ist([x for k in ks for x in k["det0"]["rc_hata"]])
    bek = sum(r["kesif_kare_beklenen"] for r in rows)
    tes = sum(r["kesif_kare_tespit"] for r in rows)
    L.append(f"\nKeşif kare başı ray-cast hatası (tüm tohumlar, n = {kare_rc['n']}): medyan {f(kare_rc['medyan'])} m, "
             f"en çok {f(kare_rc['max'])} m. Keşif tespit oranı toplam {tes}/{bek} "
             f"({f(100 * tes / bek if bek else None, 1)} %), sahte tespit {sum(r['kesif_sahte'] for r in rows)}/"
             f"{sum(r['kesif_kare_toplam'] for r in rows)} kare; dalış kamerasında sahte tespit "
             f"{sum(r['dalis_sahte'] for r in rows)}.")

    L.append("\n## Tablo 6 — Faz zamanları [s] (duvar saati, hazırlıktan itibaren)\n")
    L.append("| # | Faz | " + " | ".join(r["kosu"] for r in rows) + " |")
    L.append("|---|---|" + "---|" * len(rows))
    for j, fz in enumerate(gd.FAZLAR, 1):
        L.append(f"| {j} | `{fz}` | " + " | ".join(
            f(k["td"]["gorev_cizelgesi"]["faz_zamanlari_sn"].get(fz), 1) for k in ks) + " |")

    open(os.path.join(out, "tablolar.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    json.dump({"kosular": rows, "istatistik": ozet, "kesif_kare_rc": kare_rc,
               "kesif_tespit": {"beklenen": bek, "tespit": tes}},
              open(os.path.join(out, "ozet.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(os.path.join(out, "tablolar.md"))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("klasorler", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--etiket", default="", help="şekil başlıklarına eklenecek mod etiketi")
    a = ap.parse_args()
    global BASLIK_EK
    BASLIK_EK = f" — {a.etiket}" if a.etiket else ""
    os.makedirs(a.out, exist_ok=True)
    ks = [kosu_oku(K) for K in a.klasorler]
    rows = [satir(k) for k in ks]
    tablolar(ks, rows, a.out)
    toplu = os.path.join(a.out, "sekil1_yorungeler.png")
    toplu_ciz([k["K"] for k in ks], toplu)
    sekil_zaman_cizelgesi(ks, a.out)
    sekil_konum_kestirimi(ks, a.out)
    sekil_rapor_yakinsama(ks, a.out)
    sekil_dogruluk_kutu(ks, a.out)
    sekil_dalis(ks, a.out)
    sekil_tespit(ks, a.out)
    sekil_ayrim(ks, a.out)


if __name__ == "__main__":
    main()
