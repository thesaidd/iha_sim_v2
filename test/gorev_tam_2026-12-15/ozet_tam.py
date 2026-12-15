#!/usr/bin/env python3
"""
ozet_tam.py — Çoklu tohum tam BAP görevi (keşif + LoRa anında kalkışlı dalış İHA) Markdown ve JSON özet üreteci.
Kullanım: python3 test/gorev_tam_2026-12-15/ozet_tam.py <koşu1> <koşu2> ... [--json ozet.json]
"""
import json
import os
import statistics as st
import sys


def f(x, d=2):
    return "—" if x is None else f"{x:.{d}f}"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    js_out = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    if js_out in args:
        args.remove(js_out)

    rows = []
    for K in args:
        td = json.load(open(os.path.join(K, "tam_degerlendirme.json"), encoding="utf-8"))
        gc = td["gorev_cizelgesi"]
        hg = td["hedef_dinamik_guncelleme"]
        guv = td["guvenlik_gercek_poz"]
        ok = td.get("dalis_okuma") or {}
        ayr = guv.get("iki_iha_es_zamanli_ayrim") or {}
        rap = td.get("kesif_rapor") or {}
        rows.append({
            "ad": os.path.basename(os.path.normpath(K)),
            "tohum": td["tohum"],
            "durum": td["durum"],
            "faz": f"{gc['tamamlanan_faz']}/{gc['toplam_faz']}",
            "eksiksiz": gc["eksiksiz"],
            "lora_kalkis_sn": gc["lora_kalkis_tepki_sn"],
            "kesif_son_hata_m": rap.get("son_hata_m"),
            "kesif_s95_m": rap.get("son_s95_m"),
            "ilk_hedef_hata_m": hg.get("ilk_rapor_hata_m"),
            "son_hedef_hata_m": hg.get("son_kilitli_rapor_hata_m"),
            "guncelleme_n": hg.get("guncelleme_sayisi", 0),
            "okuma_n": ok.get("n", 0),
            "okuma_max_px": ok.get("kenar_max_px"),
            "dalis_yatay_m": guv.get("uav1_hedefe_gercek_en_yakin_yatay_m"),
            "dalis_3b_m": guv.get("uav1_hedefe_gercek_en_yakin_3b_m"),
            "dalis_dip_m": guv.get("uav1_dalis_gercek_dip_irtifa_m"),
            "uav1_engel_m": (guv.get("uav1_engel") or {}).get("en_kucuk_m"),
            "iki_iha_3b_m": ayr.get("en_kucuk_3b_m"),
            "uav0_inis_m": guv.get("uav0_inis_yatay_m"),
            "uav1_inis_m": guv.get("uav1_inis_yatay_m"),
            "carpma_yok": td["carpma_ve_ihlal_yok"],
            "toplam_sn": gc["faz_zamanlari_sn"].get("tamam"),
            "rtf": (td.get("rtf") or {}).get("ort"),
        })

    print("| Koşu | Tohum | Sonuç | Çizelge | LoRa→Kalkış [s] | İlk→Kilitli Hedef Hatası [m] | Dalış Okuma [kare] | Gerçek Yatay Geçiş [m] | Gerçek Dip [m] | Engel Min [m] | İki İHA 3B Min [m] | Keşif/Dalış İniş [m] | Süre [s] | RTF |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        ih = f"{f(r['ilk_hedef_hata_m'])}→{f(r['son_hedef_hata_m'])} ({r['guncelleme_n']}×)"
        ins = f"{f(r['uav0_inis_m'], 1)} / {f(r['uav1_inis_m'], 1)}"
        print(f"| {r['ad']} | {r['tohum']} | {r['durum']} | {r['faz']} | {f(r['lora_kalkis_sn'])} | {ih} | "
              f"{r['okuma_n']} (≤{f(r['okuma_max_px'], 0)} px) | {f(r['dalis_yatay_m'])} | {f(r['dalis_dip_m'], 1)} | "
              f"{f(r['uav1_engel_m'], 1)} | {f(r['iki_iha_3b_m'], 1)} | {ins} | {f(r['toplam_sn'], 0)} | {f(r['rtf'], 2)} |")

    if rows:
        print()
        print(f"- Eksiksiz görev başarısı: {sum(r['durum'] == 'TAMAM' and r['eksiksiz'] and r['carpma_yok'] for r in rows)}/{len(rows)}")
        print(f"- LoRa→Kalkış komutu gecikmesi medyan: {f(st.median([r['lora_kalkis_sn'] for r in rows if r['lora_kalkis_sn'] is not None]))} s")
        print(f"- Kilitli dalış hedefi hatası medyan: {f(st.median([r['son_hedef_hata_m'] for r in rows if r['son_hedef_hata_m'] is not None]))} m")
        print(f"- Dalış İHA gerçek en yakın yatay geçiş medyan: {f(st.median([r['dalis_yatay_m'] for r in rows if r['dalis_yatay_m'] is not None]))} m")
        print(f"- Dalış İHA en düşük yer irtifası (tüm koşular min): {f(min(r['dalis_dip_m'] for r in rows if r['dalis_dip_m'] is not None), 1)} m")
        print(f"- İki İHA eşzamanlı en küçük 3B ayrım (tüm koşular min): {f(min(r['iki_iha_3b_m'] for r in rows if r['iki_iha_3b_m'] is not None), 1)} m")

    if js_out:
        json.dump(rows, open(js_out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
