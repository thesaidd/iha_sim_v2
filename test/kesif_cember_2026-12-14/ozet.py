#!/usr/bin/env python3
"""
Keşif koşularının özet tablosu (ucussonuc.md için): her koşu klasöründen degerlendirme.json (degerlendir.py),
aruco_log/degerlendirme.csv (aruco_degerlendir.py, kare başına), tarama_sonuc.jsonl, kesif_inis.json okunur.
Kullanım (SIM klasöründen): python3 test/kesif_cember_2026-12-14/ozet.py k1 k2 ... [--json ozet.json]
Çıktı: Markdown tablolar (stdout).
Geçerlilik: kare iletimi (geolocator'ın aldığı / gs_kamera'nın ürettiği) ≥ ILETIM_ESIK olmalı; altındaki koşular
(2026-12-14 k3–k5: önceki koşulardan açık kalan paneller aynı görüntü konusuna abone → DDS kare kaybı) tabloda
gösterilir ama özet istatistiklere girmez.
"""
import csv
import json
import math
import os
import statistics as st
import re
import sys

ILETIM_ESIK = 0.75
KENAR_ESIK_PX = 15.0     # alan_tarama --kenar-px: şerit bu kenar boyuyla tasarlandı


def f(x, d=2):
    return "—" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.{d}f}"


def medyan(a):
    a = [x for x in a if x is not None and not math.isnan(x)]
    return st.median(a) if a else None


def kos(K):
    D = json.load(open(os.path.join(K, "degerlendirme.json")))
    T = json.loads(open(os.path.join(K, "tarama_sonuc.jsonl")).readline())
    I = json.load(open(os.path.join(K, "kesif_inis.json")))
    rows = list(csv.DictReader(open(os.path.join(K, "aruco_log/degerlendirme.csv"))))
    num = lambda r, k: float(r[k]) if r.get(k) not in (None, "", "nan") else float("nan")  # noqa: E731
    bek = [r for r in rows if r.get("beklenen") in ("1", "True", "true")]
    tes = [r for r in bek if int(float(r["n_det"] or 0)) > 0]
    bek15 = [r for r in bek if num(r, "kenar_beklenen_px") >= KENAR_ESIK_PX]      # tarama tasarımı içi (≥ 15 px)
    tes15 = [r for r in bek15 if int(float(r["n_det"] or 0)) > 0]
    sahte = sum(1 for r in rows if r.get("beklenen") not in ("1", "True", "true") and int(float(r["n_det"] or 0)) > 0)
    gs = re.findall(r"\]: (\d+) kare", open(os.path.join(K, "gs_kamera.log"), errors="replace").read())
    iletim = len(rows) / int(gs[-1]) if gs else None
    tp = T.get("tespit") or {}
    inis = I.get("inis") or {}
    return {
        "ad": os.path.basename(os.path.normpath(K)), "durum": D["durum"], "tohum": D["senaryo"]["tohum"],
        "marker_r": D["senaryo"]["marker_merkeze_m"],
        "tespit_hat": tp.get("ucus_sirasi"), "tespit_tarama_sn": tp.get("tarama_sn"),
        "iletim": iletim, "gecerli": iletim is not None and iletim >= ILETIM_ESIK,
        "beklenen": len(bek), "beklenen15": len(bek15), "tespit15": len(tes15), "tespit": len(tes), "sahte": sahte, "islenen": len(rows),
        "kenar_px": medyan([num(r, "side_px") for r in tes]),
        "rc": medyan([num(r, "rc_hata") for r in tes]),
        "rc_max": max([num(r, "rc_hata") for r in tes], default=None),
        "rc_gercek": medyan([num(r, "rc_gercekpoz_hata") for r in tes]),
        "pnp": medyan([num(r, "pnp_hata") for r in tes]),
        "roll": medyan([abs(num(r, "px4_roll_hata")) for r in tes]),
        "pitch": medyan([abs(num(r, "px4_pitch_hata")) for r in tes]),
        "yaw": medyan([abs(num(r, "px4_yaw_hata")) for r in tes]),
        "son_hata": D["rapor"]["son_hata_m"], "s95": D["rapor"]["son_s95_m"], "n_obs": D["rapor"]["son_n_obs"],
        "kapsama": D["rapor"]["s95_icinde_oran"], "n_rapor": D["rapor"]["n"],
        "ayrilma_sn": (T.get("cember_disi") or {}).get("tespitten_sn"),
        "inis_m": D["kesif_inis_gercek"]["kalkis_noktasina_yatay_m"], "devrildi": D["kesif_inis_gercek"]["devrildi"],
        "inis_yonu": D["kesif_inis_px4"]["inis_yonu"], "zorla_disarm": bool(inis.get("disarm_zorla")),
        "faz": D["faz_sn"], "toplam_sn": D["toplam_sn"], "rtf": D["rtf"]["ort"],
    }


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    js = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    if js in args:
        args.remove(js)
    K = [kos(a) for a in args]

    print("| koşu | tohum | marker–merkez m | sonuç | kare iletimi | geçerli | tespit hattı (uçuş sırası) | "
          "tespit/beklenen kare (≥ 15 px) | tümü | sahte | kenar px |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for k in K:
        print(f"| {k['ad']} | {k['tohum']} | {f(k['marker_r'], 1)} | {k['durum']} | %{100 * k['iletim']:.0f} | "
              f"{'evet' if k['gecerli'] else '**hayır**'} | {k['tespit_hat']} | "
              f"{k['tespit15']}/{k['beklenen15']} | {k['tespit']}/{k['beklenen']} | {k['sahte']}/{k['islenen']} | "
              f"{f(k['kenar_px'], 1)} |")
    print()
    print("| koşu | ray-cast medyan m (PX4 poz) | ray-cast gerçek pozla m | PnP medyan m | PX4 \\|roll\\|/\\|pitch\\|/\\|yaw\\| ° | "
          "son rapor hata m | σ95 m | n_obs | hata ≤ σ95 |")
    print("|---|---|---|---|---|---|---|---|---|")
    for k in K:
        print(f"| {k['ad']} | {f(k['rc'])} | {f(k['rc_gercek'])} | {f(k['pnp'])} | "
              f"{f(k['roll'])}/{f(k['pitch'])}/{f(k['yaw'])} | **{f(k['son_hata'])}** | {f(k['s95'])} | {k['n_obs']} | "
              f"%{100 * k['kapsama']:.0f} |")
    print()
    print("| koşu | transit+tarama başı s | tespit s | 250 m ayrılma (tespitten) s | iniş yönü ° | iniş–kalkış noktası m | "
          "disarm | toplam s | RTF |")
    print("|---|---|---|---|---|---|---|---|---|")
    for k in K:
        fz = k["faz"]
        print(f"| {k['ad']} | {f(fz.get('tarama'), 0)} | {f(fz.get('tespit'), 0)} | {f(k['ayrilma_sn'], 1)} | "
              f"{f(k['inis_yonu'], 0)} | {f(k['inis_m'], 1)} | {'zorla' if k['zorla_disarm'] else 'normal'} | "
              f"{f(k['toplam_sn'], 0)} | {f(k['rtf'], 2)} |")
    print()
    G = [k for k in K if k["gecerli"]]
    print(f"Özet yalnız geçerli koşular (kare iletimi ≥ %{100 * ILETIM_ESIK:.0f}): {', '.join(k['ad'] for k in G)} "
          f"(n={len(G)})\n")
    K = G
    tum = lambda a: [k[a] for k in K if k[a] is not None]  # noqa: E731
    son = sorted(tum("son_hata"))
    print(f"- Görev başarısı: {sum(k['durum'] == 'TAMAM' for k in K)}/{len(K)}")
    print(f"- Tespit (beklenen, marker ≥ 15 px): {sum(k['tespit15'] for k in K)}/{sum(k['beklenen15'] for k in K)}; "
          f"tüm beklenen kareler {sum(k['tespit'] for k in K)}/{sum(k['beklenen'] for k in K)}; "
          f"sahte tespit {sum(k['sahte'] for k in K)}/{sum(k['islenen'] for k in K)} kare")
    print(f"- Son rapor hatası: medyan {f(st.median(son))} m, en çok {f(max(son))} m (n={len(son)}); "
          f"σ95 medyan {f(st.median(tum('s95')))} m; tüm raporlarda hata ≤ σ95 oranı en az %{100 * min(tum('kapsama')):.0f}")
    print(f"- Ray-cast kare medyanı (koşu medyanlarının medyanı): PX4 pozla {f(st.median(tum('rc')))} m, "
          f"gerçek pozla {f(st.median(tum('rc_gercek')))} m")
    print(f"- Çemberden 250 m ayrılma: medyan {f(st.median(tum('ayrilma_sn')), 1)} s, en çok {f(max(tum('ayrilma_sn')), 1)} s")
    print(f"- İniş: kalkış noktasına medyan {f(st.median(tum('inis_m')), 1)} m, en çok {f(max(tum('inis_m')), 1)} m; "
          f"devrilme {sum(k['devrildi'] for k in K)}; zorla disarm {sum(k['zorla_disarm'] for k in K)}")
    print(f"- Toplam görev süresi: medyan {f(st.median(tum('toplam_sn')), 0)} s, RTF ort {f(st.mean(tum('rtf')), 2)}")
    if js:
        json.dump(K, open(js, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
