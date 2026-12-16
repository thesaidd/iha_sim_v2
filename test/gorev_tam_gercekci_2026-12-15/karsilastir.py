#!/usr/bin/env python3
"""
karsilastir.py — İdeal (GERCEKCI=0) ve gerçekçi (GERCEKCI=1) çoklu tohum tam görev koşularının karşılaştırması.

Üretir (--out): karsilastirma.md (tablolar), karsilastirma.json, kars1_dogruluk.{png,pdf}, kars2_hata_kaynaklari.{png,pdf},
kars3_tohum_bazinda.{png,pdf}.

Kullanım:
  ~/bapp/.venv-ros/bin/python test/gorev_tam_gercekci_2026-12-15/karsilastir.py \
      --ideal test/gorev_tam_rapor_2026-12-15/t{1..6} --gercekci test/gorev_tam_gercekci_2026-12-15/t{1..6} --out <klasör>
"""
import argparse
import json
import os
import statistics as st
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

sys.path.insert(0, os.path.expanduser("~/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15"))
import rapor_analiz as ra  # noqa: E402
import senaryo  # noqa: E402,F401  (sim kökü rapor_analiz ile sys.path'te)

C_ID, C_GR = "#1f77b4", "#d62728"
MOD = [("ideal", "İdeal (GERCEKCI=0)", C_ID), ("gercekci", "Gerçekçi (GERCEKCI=1)", C_GR)]   # etiketler --etiket-* ile


def oku(klasorler):
    ks, rows = [], []
    for K in klasorler:
        if not os.path.exists(os.path.join(K, "tam_degerlendirme.json")):
            print(f"atlandı (değerlendirme yok): {K}")
            continue
        k = ra.kosu_oku(K)
        ks.append(k)
        rows.append(ra.satir(k))
    return ks, rows


def kare_rc(ks):
    return [x for k in ks for x in k["det0"]["rc_hata"]]


def kaynak(ks, cam, a):
    return [x for k in ks for x in k[cam]["kaynak"].get(a, [])]


def med(xs):
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else None


def sekil_dogruluk(V, out):
    gruplar = [
        ("Keşif kare başı\nray-cast", lambda m: kare_rc(V[m][0])),
        ("Son LoRa\nraporu", lambda m: [r["son_rapor_hata_m"] for r in V[m][1]]),
        ("Son LoRa\nσ95 (raporlanan)", lambda m: [r["son_rapor_s95_m"] for r in V[m][1]]),
        ("Dalış İHA\nkendi füzyonu", lambda m: [r["dalis_fuzyon_hata_m"] for r in V[m][1]]),
        ("Dalış gerçek\nyatay geçiş", lambda m: [r["dalis_yatay_gecis_m"] for r in V[m][1]]),
    ]
    fig, ax = plt.subplots(figsize=(10, 4.6))
    rng = np.random.default_rng(0)
    for gi, (_, fn) in enumerate(gruplar):
        for mi, (m, et, c) in enumerate(MOD):
            v = [x for x in fn(m) if x is not None]
            if not v:
                continue
            x0 = gi * 3 + mi
            ax.boxplot([v], positions=[x0], widths=0.7, showfliers=False,
                       medianprops={"color": "k"}, boxprops={"color": c}, whiskerprops={"color": c}, capprops={"color": c})
            ax.scatter(x0 + rng.uniform(-0.18, 0.18, len(v)), v, s=8 if len(v) > 20 else 22, color=c,
                       alpha=0.45 if len(v) > 20 else 0.9, zorder=3)
            ax.annotate(f"{st.median(v):.2f}", (x0, max(v)), xytext=(0, 4), textcoords="offset points", ha="center",
                        fontsize=7, color=c)
    ax.set_xticks([gi * 3 + 0.5 for gi in range(len(gruplar))], [g[0] for g in gruplar])
    for m, et, c in MOD:
        ax.plot([], [], "s", color=c, label=et)
    ax.set_ylabel("Yatay hata [m]  (etiket: medyan)")
    ax.set_title(f"{MOD[0][1]} ve {MOD[1][1]}: konum doğruluğu (6 tohum, Gazebo gerçeğine göre)")
    ax.grid(True, axis="y", lw=0.3, alpha=0.6)
    ax.legend(fontsize=8, loc="upper left")
    fig.tight_layout()
    ra.kaydet(fig, out, "kars1_dogruluk")


def sekil_kaynaklar(V, out):
    olcut = [
        ("Ray-cast hata\nGERÇEK pozla [m]", "rc_gercekpoz_hata", 1.0),
        ("PX4 yatay konum\nhatası [m]", "px4_poz_hata_yatay", 1.0),
        ("PX4 düşey\nhatası [m]", "px4_poz_hata_d", 1.0),
        ("|roll| hatası\n[°]", "px4_roll_hata", 1.0),
        ("|pitch| hatası\n[°]", "px4_pitch_hata", 1.0),
        ("|yaw| hatası\n[°]", "px4_yaw_hata", 1.0),
    ]   # köşe hatası (gerçek izdüşüme göre) boresight'ı da içerir → ölçeği bozar, yalnız Tablo K2'de
    fig, ax = plt.subplots(figsize=(10, 4))
    x = np.arange(len(olcut))
    for mi, (m, et, c) in enumerate(MOD):
        vals = [med(kaynak(V[m][0], "det0", a)) or 0.0 for _, a, _ in olcut]
        b = ax.bar(x + (mi - 0.5) * 0.38, vals, 0.38, color=c, label=et)
        for xi, v in zip(x, vals):
            ax.annotate(f"{v:.2f}", (xi + (mi - 0.5) * 0.38, v), xytext=(0, 2), textcoords="offset points",
                        ha="center", fontsize=7)
    ax.set_xticks(x, [o[0] for o in olcut], fontsize=8)
    ax.set_ylabel("Medyan (keşif kamerası, tespitli kareler)")
    ax.set_title("Hata kaynaklarının ayrıştırılması — keşif İHA, 100 m")
    ax.grid(True, axis="y", lw=0.3, alpha=0.6)
    ax.legend(fontsize=8)
    fig.tight_layout()
    ra.kaydet(fig, out, "kars2_hata_kaynaklari")


def sekil_tohum(V, out):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
    for mi, (m, et, c) in enumerate(MOD):
        rows = V[m][1]
        t = np.array([r["tohum"] for r in rows]) + (mi - 0.5) * 0.25
        a1.errorbar(t, [r["son_rapor_hata_m"] for r in rows], fmt="o", color=c, label=f"{et}: hata")
        a1.scatter(t, [r["son_rapor_s95_m"] for r in rows], marker="_", s=260, color=c, lw=2,
                   label=f"{et}: σ95")
        a2.plot(t, [r["dalis_yatay_gecis_m"] for r in rows], "o", color=c, label=et)
    a1.set_xlabel("Tohum"); a1.set_ylabel("[m]")
    a1.set_title("Son LoRa raporu: gerçek hata (nokta) ve σ95 (çizgi)")
    a1.grid(True, lw=0.3, alpha=0.6); a1.legend(fontsize=7)
    a2.axhline(1.0, color="#2ca02c", ls=":", lw=1.0, label="İşaret yarı kenarı (1 m)")
    a2.set_xlabel("Tohum"); a2.set_ylabel("Gerçek yatay geçiş [m]")
    a2.set_title("Dalış İHA'nın işaret merkezine en yakın geçişi")
    a2.grid(True, lw=0.3, alpha=0.6); a2.legend(fontsize=7)
    fig.tight_layout()
    ra.kaydet(fig, out, "kars3_tohum_bazinda")


def sekil_hold(V, out):
    """Keşif İHA el fırlatma sonrası ilk Hold çemberi ve 140 m direk D (rüzgârla kayma)."""
    import senaryo as sn
    eng = {e[0]: e for e in sn.engeller()}
    fig, axs = plt.subplots(1, 2, figsize=(11, 5), sharey=True)
    for ax, (m, et, c) in zip(axs, MOD):
        for k in V[m][0]:
            t, n, e, z = k["iz0"]
            sec = (t - t[0] < 100) & (z > 1)
            dmin = k["td"]["guvenlik_gercek_poz"]["uav0_engel"]["tum"].get("direk_D")
            ax.plot(e[sec], n[sec], "-", lw=1.1, label=f"{k['ad']} (direk D'ye {dmin:.1f} m)")
        for ad in ("direk_D", "direk_K"):
            _, en, ee, h, r = eng[ad]
            ax.add_patch(plt.Circle((ee, en), r, color="k", zorder=5))
            ax.add_patch(plt.Circle((ee, en), 40, fill=False, ls="--", color="#d62728", zorder=4))
            ax.annotate(f"{ad} ({h:.0f} m)", (ee, en), xytext=(6, 6), textcoords="offset points", fontsize=8)
        ax.plot(0, 0, "^", color="k", ms=8)
        ax.set_aspect("equal"); ax.grid(True, lw=0.3, alpha=0.6)
        ax.set_xlabel("Doğu [m]"); ax.set_title(f"{et}: ilk 100 s (el fırlatma + 100 m Hold)")
        ax.legend(fontsize=7, loc="lower left")
    axs[0].set_ylabel("Kuzey [m]")
    axs[1].annotate("rüzgâr: doğudan 4 m/s ←", (0.98, 0.97), xycoords="axes fraction", ha="right", va="top", fontsize=8)
    fig.suptitle("Keşif İHA kalkış Hold çemberi ve 140 m direkler (kırmızı kesikli: 40 m pay)", fontsize=10)
    fig.tight_layout()
    ra.kaydet(fig, out, "kars4_kalkis_hold")


def tablo(V, out):
    olcut = [
        ("Görev tamamlanan koşu", None),
        ("Son LoRa raporu yatay hata [m]", "son_rapor_hata_m"),
        ("Son LoRa raporu σ95 [m]", "son_rapor_s95_m"),
        ("İlk LoRa raporu yatay hata [m]", "ilk_rapor_hata_m"),
        ("Dalış İHA kendi füzyon hatası [m]", "dalis_fuzyon_hata_m"),
        ("Dalış gerçek yatay geçiş [m]", "dalis_yatay_gecis_m"),
        ("Dalış durma 3B (PX4) [m]", "dalis_durma_3b_px4_m"),
        ("Dalış gerçek dip irtifa [m]", "dalis_dip_irtifa_m"),
        ("Dalışta okunan kare", "dalis_okuma_kare"),
        ("LoRa → kalkış tepkisi [s]", "lora_kalkis_sn"),
        ("İki İHA min. 3B ayrım [m]", "iki_iha_min_3b_m"),
        ("Keşif iniş sapması [m]", "uav0_inis_m"),
        ("Dalış iniş sapması [m]", "uav1_inis_m"),
        ("Toplam görev süresi [s]", "toplam_sn"),
    ]
    L = [f"## Tablo K1 — {MOD[0][1]} ve {MOD[1][1]} (medyan [min – maks])\n",
         f"| Ölçüt | {MOD[0][1]} | {MOD[1][1]} |", "|---|---|---|"]
    js = {}
    for et, a in olcut:
        hucre = []
        for m, _, _ in MOD:
            rows = V[m][1]
            if a is None:
                ok = sum(1 for r in rows if r["durum"] == "TAMAM" and r["faz"] == "19/19" and r["carpma_ihlal_yok"])
                hucre.append(f"{ok}/{len(rows)}")
                js.setdefault(m, {})["tamam"] = ok
                continue
            s = ra.ist([r[a] for r in rows])
            js.setdefault(m, {})[a] = s
            hucre.append("—" if not s["n"] else f"{s['medyan']:.2f} [{s['min']:.2f} – {s['max']:.2f}]")
        L.append(f"| {et} | " + " | ".join(hucre) + " |")
    for m, et, _ in MOD:
        ks, rows = V[m]
        rap = [r for k in ks for r in k["rap0"]]
        ic = sum(r["hata"] <= r["s95"] for r in rap)
        bek = sum(r["kesif_kare_beklenen"] for r in rows)
        tes = sum(r["kesif_kare_tespit"] for r in rows)
        sah = sum(r["kesif_sahte"] for r in rows) + sum(r["dalis_sahte"] for r in rows)
        krc = ra.ist(kare_rc(ks))
        js[m].update({"rapor_s95_icinde": [ic, len(rap)], "kesif_tespit": [tes, bek], "sahte": sah,
                      "kare_rc": krc})
        L.append(f"\n**{et}:** σ95 içinde kalan LoRa raporu {ic}/{len(rap)} (%{100 * ic / max(len(rap), 1):.1f}); "
                 f"keşif tespit {tes}/{bek} (%{100 * tes / max(bek, 1):.1f}); sahte tespit {sah}; "
                 f"keşif kare başı ray-cast medyan {krc.get('medyan', float('nan')):.2f} m, "
                 f"en çok {krc.get('max', float('nan')):.2f} m (n = {krc['n']}).")
    L.append("\n## Tablo K2 — Hata kaynakları (keşif kamerası, tespitli karelerde medyan)\n")
    L.append(f"| Kaynak | {MOD[0][1]} | {MOD[1][1]} |")
    L.append("|---|---|---|")
    for et, a in (("Ray-cast hatası, Gazebo GERÇEK pozla [m] (kamera + tespit)", "rc_gercekpoz_hata"),
                  ("Ray-cast hatası, PX4 pozuyla [m] (toplam)", None),
                  ("PX4 yatay konum hatası [m]", "px4_poz_hata_yatay"),
                  ("PX4 düşey konum hatası [m]", "px4_poz_hata_d"),
                  ("PX4 roll hatası, mutlak [°]", "px4_roll_hata"),
                  ("PX4 pitch hatası, mutlak [°]", "px4_pitch_hata"),
                  ("PX4 yaw hatası, mutlak [°]", "px4_yaw_hata"),
                  ("Köşe hatası RMS [px]", "kose_hata_px")):
        h = []
        for m, _, _ in MOD:
            v = med(kare_rc(V[m][0])) if a is None else med(kaynak(V[m][0], "det0", a))
            h.append("—" if v is None else f"{v:.2f}")
        L.append(f"| {et} | " + " | ".join(h) + " |")
    L.append(f"\n## Tablo K3 — {MOD[1][1]}, koşu başına\n")
    L.append("| Koşu | Sonuç | Faz | Son rapor hata [m] | σ95 [m] | n_obs | Keşif tespit | Dalış okuma | Dalış füzyon [m] | "
             "Geçiş [m] | Dip [m] | İki İHA min [m] | Keşif / dalış iniş [m] |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in V["gercekci"][1]:
        L.append(f"| {r['kosu']} | {r['durum']} | {r['faz']} | **{ra.f(r['son_rapor_hata_m'])}** | "
                 f"{ra.f(r['son_rapor_s95_m'])} | {r['son_rapor_n_obs']} | {r['kesif_kare_tespit']}/{r['kesif_kare_beklenen']} | "
                 f"{r['dalis_okuma_kare']} | {ra.f(r['dalis_fuzyon_hata_m'])} | **{ra.f(r['dalis_yatay_gecis_m'])}** | "
                 f"{ra.f(r['dalis_dip_irtifa_m'])} | {ra.f(r['iki_iha_min_3b_m'], 1)} | "
                 f"{ra.f(r['uav0_inis_m'])} / {ra.f(r['uav1_inis_m'])} |")
    open(os.path.join(out, "karsilastirma.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    json.dump(js, open(os.path.join(out, "karsilastirma.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2,
              default=float)
    print(os.path.join(out, "karsilastirma.md"))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ideal", nargs="+", required=True)
    ap.add_argument("--gercekci", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--etiket-ideal", default=MOD[0][1], help="--ideal kümesinin etiketi")
    ap.add_argument("--etiket-gercekci", default=MOD[1][1], help="--gercekci kümesinin etiketi")
    a = ap.parse_args()
    MOD[0] = ("ideal", a.etiket_ideal, C_ID)
    MOD[1] = ("gercekci", a.etiket_gercekci, C_GR)
    os.makedirs(a.out, exist_ok=True)
    V = {"ideal": oku(a.ideal), "gercekci": oku(a.gercekci)}
    tablo(V, a.out)
    sekil_dogruluk(V, a.out)
    sekil_kaynaklar(V, a.out)
    sekil_tohum(V, a.out)
    sekil_hold(V, a.out)


if __name__ == "__main__":
    main()
