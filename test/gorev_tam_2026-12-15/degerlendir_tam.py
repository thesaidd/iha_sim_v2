#!/usr/bin/env python3
"""
degerlendir_tam.py — Tam BAP görevi (keşif + LoRa anında kalkışlı dalış İHA) bilimsel doğrulama ve güvenlik denetimi.

Gazebo gerçek pozundan (gercek_poz.csv, WGS84 → PX4 NED) ve düğüm günlüklerinden şunları doğrular:
  1. 19/19 görev çizelgesi fazlarının (gorev_durum.FAZLAR) eksiksiz tamamlanması,
  2. LoRa raporunun ulaştığı an ile dalış İHA'sının kalkış komutu arasındaki tepki gecikmesi (anında kalkış kanıtı),
  3. Keşif ArUco tespiti, ilk rapor hatası vs dinamik güncellenen son dalış hedefi hatası, σ95 tutarlılığı,
  4. Dalış İHA'sının dalış profili, 3B durma mesafesi (PX4 kestirimi VE durma anının Gazebo gerçek poziyla ölçümü:
     `dalis_durma_gercek`, farkı PX4 konum hatası ile hedef kestirim hatasına ayrıştırır), gerçek en yakın geçiş,
     dalışta ArUco okuma kare sayısı/boyutu,
  5. Çarpışma ve güvenlik denetimi (Gazebo gerçeği):
       - Dalış/pull-up esnasında gerçek en düşük yer irtifası (yere çarpma yok, devrilme yok),
       - Tüm 10 arena engeline (4× 140 m direk + 6 bina) en yakın yatay açıklık,
       - İki İHA aynı anda havadayken eşzamanlı gerçek en küçük 3B, yatay ve dikey ayrım,
  6. Her iki İHA'nın kalktığı yere iniş doğruluğu ve disarm durumu.

Çıktı: stdout JSON + <klasör>/tam_degerlendirme.json
"""
import csv
import json
import math
import os
import sys

import numpy as np

SIM = os.path.expanduser("~/sim/iha_sim_v2")
sys.path.insert(0, SIM)
sys.path.insert(0, os.path.join(SIM, "gz_worlds"))
sys.path.insert(0, os.path.expanduser(os.environ.get("BAPP", "~/bapp")))

import senaryo as sn  # noqa: E402
from bap_geo.geodesy import MapProjection  # noqa: E402


def _fazlar_oku():
    """gorev_durum.FAZLAR'ı ROS (rclpy) yüklemeden kaynak koddan okur (değerlendirme ROS'suz ortamda da çalışsın)."""
    import ast
    agac = ast.parse(open(os.path.join(SIM, "gorev_durum.py"), encoding="utf-8").read())
    for dugum in agac.body:
        if isinstance(dugum, ast.Assign) and any(getattr(h, "id", None) == "FAZLAR" for h in dugum.targets):
            return list(ast.literal_eval(dugum.value))
    raise RuntimeError("gorev_durum.py içinde FAZLAR bulunamadı")


gd = type("gd", (), {"FAZLAR": _fazlar_oku()})


def euler_deg(qw, qx, qy, qz):
    roll = math.degrees(math.atan2(2 * (qw * qx + qy * qz), 1 - 2 * (qx * qx + qy * qy)))
    pitch = math.degrees(math.asin(max(-1.0, min(1.0, 2 * (qw * qy - qz * qx)))))
    return roll, pitch


def gercek_oku(csv_yol, model, orijin):
    rows = [r for r in csv.DictReader(open(csv_yol)) if r["ad"] == model]
    if not rows:
        return None
    t = np.array([float(r["t_sim"]) for r in rows])
    enu = np.array([[float(r["x_e"]), float(r["y_n"]), float(r["z_u"])] for r in rows])
    q = np.array([[float(r[k]) for k in ("qw", "qx", "qy", "qz")] for r in rows])
    ned = np.array([[*sn.gz_enu_ned(e[0], e[1], orijin), e[2]] for e in enu])  # (N, E, alt_up)
    return t, enu, ned, q


def engel_denetimi(ned_izh, engeller):
    """ned_izh: Nx3 (N, E, alt_m) yalnız havadayken. Her engel için dikeyde çakışan (alt < yuk + 15 m) örneklerin
    engel yüzeyine en küçük yatay uzaklığı [m]."""
    havada = ned_izh[ned_izh[:, 2] > 1.0]
    if not len(havada):
        return {"en_kucuk_m": None, "engel": None, "tum": {}}
    tum = {}
    en_ad, en_m = None, math.inf
    for ad, en_n, en_e, yuk, r in engeller:
        alt_kesit = havada[havada[:, 2] < yuk + 15.0]
        if not len(alt_kesit):
            continue
        d = float(np.min(np.hypot(alt_kesit[:, 0] - en_n, alt_kesit[:, 1] - en_e)) - r)
        tum[ad] = round(d, 1)
        if d < en_m:
            en_m, en_ad = d, ad
    return {"en_kucuk_m": None if math.isinf(en_m) else round(en_m, 1), "engel": en_ad, "tum": tum}


def durma_gercek(g1, durma, gc, orijin):
    """Dalış DURMA KARARININ Gazebo gerçek poziyla ölçümü (düğümün `durma` kaydı yalnız PX4 kestirimidir).

    Aynı an (`durma.t_sim`, PX4 timestamp = gz sim saati) için gerçek 3B/yatay mesafe doğrudan **gz ENU
    metrelerinde** hesaplanır; harita izdüşümü kullanılmaz, çünkü PX4 MapProjection küre, gz WGS84 kullanır
    (~%0,29 ölçek farkı → uzak orijinlerde yapay metreler; rapor §8 tuzak notu).

    PX4 − gerçek farkı iki kaynağa ayrıştırılır, ikisi de gerçek pozla ölçülür:
      - `uav1_konum_hatasi_m`: PX4'ün kendi konum kestirimi − gerçek konum,
      - `hedef_kestirim_hatasi_m`: dalışta hedef alınan kestirim − gerçek marker.
    """
    t_sim = (durma or {}).get("t_sim")
    if g1 is None or not durma:
        return {"not": "gerçek poz ya da durma kaydı yok"}
    if t_sim is None:
        return {"not": "durma kaydında t_sim yok (2026-12-22 öncesi koşu) — gerçek ölçüm yapılamaz"}
    t1, enu1, _, _ = g1
    if not (t1[0] <= t_sim <= t1[-1]):
        return {"not": f"durma anı (t_sim {t_sim:.2f}) gerçek poz kaydının dışında"}
    ac = np.array([np.interp(t_sim, t1, enu1[:, k]) for k in range(3)])     # uçak gerçek ENU
    mk = np.array(gc["enu_gz"], dtype=float)                               # marker gerçek ENU
    d = ac - mk
    out = {
        "t_sim": round(float(t_sim), 3),
        "gercek_3b_m": round(float(np.linalg.norm(d)), 2),
        "gercek_yatay_m": round(float(math.hypot(d[0], d[1])), 2),
        "gercek_irtifa_m": round(float(ac[2] - mk[2]), 2),
        "px4_3b_m": durma.get("3b_m"),
        "px4_yatay_m": durma.get("yatay_m"),
        "px4_irtifa_m": durma.get("irtifa_m"),
        "ucak_gercek_enu": [round(float(v), 2) for v in ac],
    }
    if out["px4_3b_m"] is not None:
        out["fark_3b_m"] = round(out["px4_3b_m"] - out["gercek_3b_m"], 2)
        out["fark_yatay_m"] = round(out["px4_yatay_m"] - out["gercek_yatay_m"], 2)

    # Ayrıştırma: PX4'ün kendi konumu ve hedef kestirimi, uav1 EKF NED'inden gz ENU'ya (kendi ref'iyle)
    ref = durma.get("ref_latlon_alt")
    if ref and all(v is not None and math.isfinite(v) for v in ref):
        mp = MapProjection(ref[0], ref[1])
        px4 = durma.get("px4_ned")
        if px4:
            la, lo = mp.reproject(px4[0], px4[1])
            p_enu = np.array(sn.latlon_enu(la, lo, ref[2] + px4[2], orijin))
            out["uav1_konum_hatasi_m"] = round(float(np.linalg.norm(p_enu - ac)), 2)
            out["uav1_konum_hatasi_yatay_m"] = round(float(math.hypot(*(p_enu[:2] - ac[:2]))), 2)
            out["uav1_konum_hatasi_dikey_m"] = round(float(p_enu[2] - ac[2]), 2)
        hed = durma.get("hedef_ned")
        if hed:
            la, lo = mp.reproject(hed[0], hed[1])
            h_enu = np.array(sn.latlon_enu(la, lo, ref[2], orijin))
            out["hedef_kestirim_hatasi_m"] = round(float(math.hypot(*(h_enu[:2] - mk[:2]))), 2)
    return out


def iki_iha_ayrim(g0, g1):
    """İki İHA da havadayken (z_u > 1.0 m) eşzamanlı (aynı t_sim) gerçek 3B, yatay ve dikey en küçük mesafe."""
    t0, _, ned0, _ = g0
    t1, _, ned1, _ = g1
    t_bas, t_son = max(t0[0], t1[0]), min(t0[-1], t1[-1])
    m = (t1 >= t_bas) & (t1 <= t_son) & (ned1[:, 2] > 1.0)
    if not np.any(m):
        return None
    ts = t1[m]
    p1 = ned1[m]
    n0 = np.interp(ts, t0, ned0[:, 0])
    e0 = np.interp(ts, t0, ned0[:, 1])
    z0 = np.interp(ts, t0, ned0[:, 2])
    both = z0 > 1.0
    if not np.any(both):
        return {"not": "iki araç aynı anda havada kalmadı"}
    ts, p1, n0, e0, z0 = ts[both], p1[both], n0[both], e0[both], z0[both]
    yat = np.hypot(p1[:, 0] - n0, p1[:, 1] - e0)
    dik = np.abs(p1[:, 2] - z0)
    d3 = np.hypot(yat, dik)
    i = int(np.argmin(d3))
    iy = int(np.argmin(yat))
    return {
        "en_kucuk_3b_m": round(float(d3[i]), 1),
        "o_anda_yatay_m": round(float(yat[i]), 1),
        "o_anda_dikey_m": round(float(dik[i]), 1),
        "o_anda_uav0_irtifa_m": round(float(z0[i]), 1),
        "o_anda_uav1_irtifa_m": round(float(p1[i, 2]), 1),
        "t_sim": round(float(ts[i]), 2),
        "en_kucuk_yatay_m": round(float(yat[iy]), 1),
        "yatay_en_yakinda_dikey_m": round(float(dik[iy]), 1),
    }


def main():
    K = os.path.abspath(sys.argv[1])
    sen_yol = sys.argv[sys.argv.index("--senaryo") + 1] if "--senaryo" in sys.argv else os.path.join(K, "senaryo.json")
    S = sn.oku(sen_yol)
    orijin = sn.dunya_orijini(os.path.join(SIM, S["dunya"]["kaynak_sdf"]))
    gc = S["gercek"]

    # 1) Görev çizelgesi (19/19 faz)
    olaylar = [json.loads(s) for s in open(os.path.join(K, "olaylar.jsonl"), encoding="utf-8") if s.strip()]
    durum_yol = os.path.join(K, "durum.json")
    durum_js = json.load(open(durum_yol, encoding="utf-8")) if os.path.exists(durum_yol) else {}
    faz_zaman = dict(durum_js.get("faz_zamanlari") or {})
    t0 = next((o["t"] for o in olaylar if o.get("faz") == "hazirlik"), None)
    for o in olaylar:
        fz = o.get("faz")
        if fz and fz not in faz_zaman and t0 is not None:
            faz_zaman[fz] = round(o["t"] - t0, 2)
    eksik_fazlar = [f for f in gd.FAZLAR if f not in faz_zaman]

    # LoRa -> kamikaze kalkış tepki süresi
    lora_kalkis_sn = None
    if "rapor_gonderildi" in faz_zaman and "kamikaze_kalkis" in faz_zaman:
        lora_kalkis_sn = round(faz_zaman["kamikaze_kalkis"] - faz_zaman["rapor_gonderildi"], 2)

    # 2) Dalış İHA sonuç JSONL (ilk rapor vs güncellenen hedef, dalış, okuma)
    sonuc_yol = os.path.join(K, "sonuc.jsonl")
    sonuc = json.loads(open(sonuc_yol, encoding="utf-8").readlines()[-1]) if os.path.exists(sonuc_yol) else {}
    hedef_guncel = {
        "guncelleme_sayisi": len(sonuc.get("hedef_guncellemeleri") or []),
        "guncellemeler": sonuc.get("hedef_guncellemeleri") or [],
    }
    for ad, rk in (("ilk_rapor_hata_m", "ilk_rapor"), ("son_kilitli_rapor_hata_m", "rapor")):
        rp = sonuc.get(rk)
        if isinstance(rp, dict) and rp.get("lat") is not None:
            dn, de = MapProjection(gc["lat"], gc["lon"]).project(rp["lat"], rp["lon"])
            hedef_guncel[ad] = round(math.hypot(dn, de), 2)
            hedef_guncel[f"{rk}_n_obs"] = rp.get("n_obs")

    # 3) Gazebo gerçeği: çarpışma, engel, dalış dip irtifası, iki İHA ayrımı
    gp_yol = os.path.join(K, "aruco_log/gercek_poz.csv")
    g0 = gercek_oku(gp_yol, "tulpar_0", orijin) if os.path.exists(gp_yol) else None
    g1 = gercek_oku(gp_yol, "advanced_plane_1", orijin) if os.path.exists(gp_yol) else None
    eng = sn.engeller()
    guvenlik = {}
    if g0 is not None:
        r0, p0 = euler_deg(*g0[3][-1])
        guvenlik["uav0_engel"] = engel_denetimi(g0[2], eng)
        guvenlik["uav0_inis_yatay_m"] = round(float(np.hypot(*(g0[1][-1][:2] - g0[1][0][:2]))), 2)
        guvenlik["uav0_devrildi"] = abs(r0) > 60 or abs(p0) > 60
    if g1 is not None:
        t1, enu1, ned1, q1 = g1
        r1, p1_deg = euler_deg(*q1[-1])
        guvenlik["uav1_engel"] = engel_denetimi(ned1, eng)
        guvenlik["uav1_inis_yatay_m"] = round(float(np.hypot(*(enu1[-1][:2] - enu1[0][:2]))), 2)
        guvenlik["uav1_devrildi"] = abs(r1) > 60 or abs(p1_deg) > 60
        # Dalış + pull-up penceresi: hedefe yatay < 250 m iken en düşük gerçek yer irtifası
        mn, me = gc["ned"]
        yak = np.hypot(ned1[:, 0] - mn, ned1[:, 1] - me) < 250.0
        if np.any(yak):
            guvenlik["uav1_dalis_gercek_dip_irtifa_m"] = round(float(np.min(ned1[yak, 2])), 2)
            d3_hedef = np.sqrt((ned1[:, 0] - mn) ** 2 + (ned1[:, 1] - me) ** 2 + (ned1[:, 2] - gc["enu_gz"][2]) ** 2)
            dh_hedef = np.hypot(ned1[:, 0] - mn, ned1[:, 1] - me)
            i3 = int(np.argmin(d3_hedef))
            ih = int(np.argmin(dh_hedef))
            guvenlik["uav1_hedefe_gercek_en_yakin_3b_m"] = round(float(d3_hedef[i3]), 2)
            guvenlik["uav1_hedefe_gercek_en_yakin_yatay_m"] = round(float(dh_hedef[ih]), 2)
            guvenlik["uav1_yatay_en_yakinda_irtifa_m"] = round(float(ned1[ih, 2]), 2)
    if g0 is not None and g1 is not None:
        guvenlik["iki_iha_es_zamanli_ayrim"] = iki_iha_ayrim(g0, g1)

    # 4) Temel değerlendirme (degerlendirme.json varsa birleştir)
    baz = {}
    dj = os.path.join(K, "degerlendirme.json")
    if os.path.exists(dj):
        baz = json.load(open(dj, encoding="utf-8"))

    # Kurallar (2026-12-16: keşif İHA engel payı eklendi — önceki bayrak yalnız dalış İHA'sına bakıyordu ve gerçekçi
    # koşularda kalkış Hold'unun 140 m direğe 5,5 m yaklaşmasını işaretlememişti)
    ihlaller = []
    if guvenlik.get("uav0_devrildi", True):
        ihlaller.append("keşif devrildi / veri yok")
    if guvenlik.get("uav1_devrildi", True):
        ihlaller.append("dalış devrildi / veri yok")
    if (guvenlik.get("uav1_dalis_gercek_dip_irtifa_m") or 0.0) < 8.0:
        ihlaller.append("dalış dip irtifası < 8 m")
    for ad, k in (("keşif", "uav0_engel"), ("dalış", "uav1_engel")):
        m = (guvenlik.get(k) or {}).get("en_kucuk_m")
        if m is not None and m < 40.0:
            ihlaller.append(f"{ad} engel payı {m:.1f} m < 40 m ({guvenlik[k].get('engel')})")
    if ((guvenlik.get("iki_iha_es_zamanli_ayrim") or {}).get("en_kucuk_3b_m") or 999.0) < 40.0:
        ihlaller.append("iki İHA ayrımı < 40 m")
    guvenlik["ihlaller"] = ihlaller
    carpma_yok = not ihlaller

    out = {
        "klasor": K,
        "durum": baz.get("durum"),
        "tohum": gc["tohum"],
        "gorev_cizelgesi": {
            "toplam_faz": len(gd.FAZLAR),
            "tamamlanan_faz": len(gd.FAZLAR) - len(eksik_fazlar),
            "eksiksiz": len(eksik_fazlar) == 0,
            "eksik_fazlar": eksik_fazlar,
            "lora_kalkis_tepki_sn": lora_kalkis_sn,
            "faz_zamanlari_sn": faz_zaman,
        },
        "hedef_dinamik_guncelleme": hedef_guncel,
        "dalis_okuma": sonuc.get("okuma"),
        "dalis_ozet": {
            "durma_nedeni": sonuc.get("durma_nedeni"),
            "durma": sonuc.get("durma"),
            "dalis": sonuc.get("dalis"),
            "dip_irtifa_px4_m": sonuc.get("dip_irtifa_m"),
        },
        "dalis_durma_gercek": durma_gercek(g1, sonuc.get("durma"), gc, orijin),
        "guvenlik_gercek_poz": guvenlik,
        "carpma_ve_ihlal_yok": carpma_yok,
        "kesif_rapor": baz.get("rapor"),
        "rtf": baz.get("rtf"),
    }
    with open(os.path.join(K, "tam_degerlendirme.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
