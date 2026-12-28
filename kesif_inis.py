#!/usr/bin/env python3
"""
kesif_inis.py — keşif İHA'nın (uav0, Tulpar) tespit sonrası KALKTIĞI YERE DÖNÜŞÜ ve İNİŞİ (SİMÜLASYON; 2026-11-24).

Tulpar el fırlatmayla kalkar, iniş takımı yok → gövde üstüne (sürtünmeli) iniş. PX4 v1.17'de pist hizalı düz iniş
yalnız GÖREVDE mümkün (yer_gorevi.py modül notu); burada da aynı desen yeniden kullanılır:
  1. Tırmanış: çıkış Hold'unun AYNI merkezinde (DO_REPOSITION) transit irtifasına (vars. 160 m) — Hold diski tarama
     planlayıcısının direk denetiminden geçmiş (alan_tarama çıkış Hold'u), bu yüzden tırmanış güvenli.
  2. Görev (PX4'e yüklenir, MISSION_SET_CURRENT(0) + doğrulama — yer_gorevi.gorev_yukle / gorev_basa_al):
       WAYPOINT Lc @ transit  →  LOITER_TO_ALT Lc R 80 → giriş irtifası (teğet çıkış)  →  LAND Td
     Transit irtifası tüm arena engellerinin tepe + dikey payının (direk 140 + 15) üstünde: transit bacağı engelsiz.
     Alçalma diski (Lc, R) ve yaklaşma hattı (G → Td) engel listesine (lora_yaklasma.ARENA_ENGELLER_UAV0) karşı
     planlanır; uygun yön yoksa NO-GO: uçak Hold'da kalır (çıkış kodu 3).
  3. AUTO_MISSION (DO_SET_MODE), iniş izlenir: EXTENDED_SYS_STATE yerde + disarm (PX4 COM_DISARM_LAND).
Td varsayılan olarak kalkış noktasının (uav0 NED orijin) --td-uzaklik m gerisinde (iniş yönünde kayma orijine doğru).
Uzak görev çemberi (2026-12-14): --tirmanis seyir → 1. adım yerine, çıkış Hold'undan Lc'ye engel denetimli rota (düz ya
da tek ara nokta; engellere yatayda ≥ --seyir-pay, tırmanış başlangıç irtifasında sayılır) varsa görev Hold'da
beklemeden başlar, tırmanış bacak boyunca. --yon-tercihi kisa → açıklığı yeterli iniş yönleri içinde rotası en kısa;
desen + rota marker KESTİRİMİNDEN (tarama sonucu; gerçek değil) ≥ --marker-ayrilma, kamikaze üs→hedef hattından
≥ --kamikaze-pay olanlar önce.

Yalnız MAVLink (mavlink_takeoff.Vehicle, udp 14540): bu düğüm çalışırken uav0 için başka MAVLink GCS süreci
(mavlink_takeoff --watch) KAPALI olmalı. Simülasyona özgü iniş parametreleri (FW_LND_USETER 0, MIS_TKO_LAND_REQ 0;
yer_gorevi.INIS_PARAMS) yalnız uav0'a ve yalnız bu senaryoda yazılır; gerçek uçağa TAŞINMAZ (Tulpar'da mesafe
sensörü yok → arazi kestirimi kapalı; düz sim zemini).

Kullanım (ROS ortamı kaynaklanmış; v2_orbit_mission.ne_to_latlon için):
  UAV0_MODEL=tulpar python3 kesif_inis.py --kuru                         # yalnız plan (uçak gerekmez)
  UAV0_MODEL=tulpar python3 kesif_inis.py --tarama-sonuc T.jsonl --sonuc S.json --olay-dosya olaylar.jsonl
Çıkış kodu: 0 indi + disarm, 1 hazırlık hatası, 2 abort, 3 NO-GO (plan yok, Hold), 4 iniş başarısız (Hold).
"""
import argparse
import json
import math
import os
import sys
import time

import lora_yaklasma as ly
import ortam
import yer_gorevi as yg

MAV_CMD_DO_SET_MODE, MAV_CMD_DO_REPOSITION = 176, 192
MAV_CMD_SET_MESSAGE_INTERVAL, MAV_CMD_REQUEST_MESSAGE = 511, 512
MSG_LOCAL_POSITION_NED, MSG_GPS_GLOBAL_ORIGIN, MSG_EXTENDED_SYS_STATE, MSG_WIND_COV = 32, 49, 245, 231
LANDED_ON_GROUND = 1


def log(msg):
    print(f"{time.strftime('%H:%M:%S')}  {msg}", flush=True)


def olay(yol, faz, aciklama, **ek):
    """Görev olay dosyasına (JSONL) faz kaydı: orkestratör/gorev_durum.py okur."""
    log(f"[faz] {faz}: {aciklama}")
    if not yol:
        return
    with open(yol, "a") as f:
        f.write(json.dumps({"t": round(time.time(), 3), "faz": faz, "aciklama": aciklama, "kaynak": "kesif_inis", **ek},
                           ensure_ascii=False) + "\n")


# ---- plan (saf geometri; kuru test edilebilir) ---------------------------------------------------------------

def _disk_acikligi(merkez, yaricap, alt_alt, engeller):
    """Alçalma diski (merkez, yaricap; alt_alt..transit irtifası) için en küçük yatay açıklık [m] (engel tepesi +
    dikey pay alt_alt'ın altında kalanlar dikey olarak ayrık sayılır)."""
    en = math.inf
    for g in engeller:
        if g["yuk"] + g["pay_d"] <= alt_alt:
            continue
        en = min(en, math.hypot(merkez[0] - g["n"], merkez[1] - g["e"]) - yaricap - g["r"] - g["pay_y"])
    return en


def _engeller(pay_y, dikey_pay=15.0):
    return [{"ad": ad, "n": n, "e": e, "yuk": yuk, "r": r, "pay_y": pay_y, "pay_d": dikey_pay}
            for ad, n, e, yuk, r in ly.ARENA_ENGELLER_UAV0]


def _bacak_acikligi(a, b, alt, engeller):
    """a → b düz bacağının (sabit 'alt' irtifasında sayılır — tırmanışta en kötü durum = başlangıç irtifası) engellere
    en küçük yatay açıklığı [m] (dikeyde ayrık engeller sayılmaz; açıklık = uzaklık − r − pay_y)."""
    _ihlal, acik = ly.yol_ihlalleri(ly._parca(a, b, alt, alt, "seyir"), engeller)
    return min(acik.values()) if acik else math.inf


def seyir_rotasi(bas, hedef, alt_min, pay=65.0, dikey_pay=15.0, yaricaplar=tuple(range(200, 751, 50)), hold_r=80.0):
    """Seyir halinde tırmanış rotası (2026-12-14): bas → hedef (alçalma orbiti merkezi Lc) düz bacak, en düşük irtifa
    alt_min'de (tırmanış sürerken) engellerden (direk 140 m + 15 dikey pay; binalar irtifada ayrıksa sayılmaz) yatayda
    ≥ pay (40 + iz payı 25) açık mı; değilse orijin çevresi halkalardaki (yaricaplar × 10°) tek ara noktalı en kısa yol
    (ara nokta da köşe kesmesi için engellerden ≥ pay + hold_r). Dönüş: {"noktalar": [ara..., hedef], "uzunluk",
    "aciklik_m"} ya da None."""
    eng = _engeller(pay, dikey_pay)
    ac = _bacak_acikligi(bas, hedef, alt_min, eng)
    if ac >= 0:
        return {"noktalar": [tuple(hedef)], "uzunluk": math.dist(bas, hedef), "aciklik_m": round(ac, 1)}
    en = None
    eng_v = _engeller(pay + hold_r, dikey_pay)
    for R in yaricaplar:
        for k in range(36):
            w = (R * math.cos(math.radians(10 * k)), R * math.sin(math.radians(10 * k)))
            if ly.yol_ihlalleri([(w[0], w[1], alt_min, "ara")], eng_v)[0]:
                continue
            a1 = _bacak_acikligi(bas, w, alt_min, eng)
            if a1 < 0:
                continue
            a2 = _bacak_acikligi(w, hedef, alt_min, eng)
            if a2 < 0:
                continue
            L = math.dist(bas, w) + math.dist(w, hedef)
            if en is None or L < en["uzunluk"]:
                en = {"noktalar": [w, tuple(hedef)], "uzunluk": L, "aciklik_m": round(min(a1, a2), 1)}
    return en


def inis_plani(yon_adaylari, td_uzaklik=80.0, yaklasma_m=250.0, giris_irtifa=25.0, yaricap=80.0, direk_pay=30.0,
               dikey_pay=15.0, kacin=(), bas=None, tercih="aciklik", min_aciklik=30.0, kamikaze_hat=None,
               kamikaze_pay=150.0, seyir_pay=65.0, alt_min=100.0, hedef=None, marker_ayrilma=250.0, ruzgar=None,
               kuyruk_max=1.0):
    """Her aday iniş yönü için yer_gorevi.inis_deseni (Td orijinin td_uzaklik m gerisinde) kurulur; alçalma diski ve
    yaklaşma hattı (G → Td, giriş irtifasından 0'a) arena engellerine karşı denetlenir. kacin: [(n, e, r)] yaklaşma
    hattının alçak kısmında üstünden geçilmemesi istenen noktalar (ör. marker KESTİRİMİ: düşük irtifada sahte gözlem).
    tercih "aciklik" (eski): en geniş açıklıklı uygun desen. "kisa" (2026-12-14, bas verilmişse): açıklığı ≥ min_aciklik
    desenler içinde bas'tan (çıkış Hold merkezi) Lc'ye seyir rotası (seyir_rotasi) en kısa olan. kamikaze_hat ((N, E),
    (N, E)) verilirse alçalma diski ve yaklaşma hattı bu parçadan ≥ kamikaze_pay olanlar önce gelir (yumuşak koşul).
    hedef (marker KESTİRİMİ) verilirse kisa'da alçalma diski, yaklaşma hattı ve seyir rotası marker'dan ≥ marker_ayrilma
    olanlar önce gelir (keşif marker çevresinde kamikaze dalarken dönmesin; yumuşak koşul, en öncelikli).
    ruzgar (kuzey, doğu) [m/s, havanın gittiği yön; PX4 WIND_COV] verilirse kuyruk rüzgârı bileşeni kuyruk_max'ı aşan
    yönler (kisa'da güvenlik koşullarından sonra, uzunluktan önce; aciklik'ta uygun olanlar içinde) sona atılır:
    kuyruk rüzgârlı iniş Tulpar'ı 56–126 m uzun indiriyordu (2026-12-15 gerçekçi koşular, doğudan 4 m/s).
    Dönüş: seçilen desen (dict, 'aciklik_m' ile; kisa'da 'seyir' rotasıyla) ya da None + tüm adayların özeti."""
    engeller = _engeller(direk_pay, dikey_pay)
    ozet, en_iyi, uygunlar = [], None, []
    for yon in yon_adaylari:
        d = yg.inis_deseni(yon, td_uzaklik, yaklasma_m, giris_irtifa, yaricap)
        disk = _disk_acikligi(d["Lc"], yaricap, giris_irtifa, engeller)
        hat = ly._parca(d["G"], d["Td"], giris_irtifa, 0.0, "yaklasma")
        ihlal, acik = ly.yol_ihlalleri(hat, engeller)
        hat_acik = min(acik.values()) if acik else math.inf
        kac = min((math.hypot(n - k[0], e - k[1]) - k[2] for n, e, _a, _t in hat for k in kacin), default=math.inf)
        uygun = disk >= 0 and not ihlal and kac >= 0
        skor = min(disk, hat_acik)
        o = {"yon": yon, "uygun": uygun, "disk_acik_m": round(disk, 1), "hat_acik_m": round(hat_acik, 1),
             "kacin_m": round(kac, 1)}
        kuyruk = 0.0 if ruzgar is None else ruzgar_bileseni(ruzgar, yon)
        o["kuyruk_m_s"] = round(kuyruk, 2)
        if kamikaze_hat is not None:
            from gorev_alani import parca_uzakligi
            km = min([parca_uzakligi(d["Lc"], *kamikaze_hat) - yaricap]
                     + [parca_uzakligi((n, e), *kamikaze_hat) for n, e, _a, _t in hat])
            o["kamikaze_m"] = round(km, 1)
        ozet.append(o)
        if uygun:
            uygunlar.append((d, o, skor))
        if uygun and (en_iyi is None or (kuyruk > kuyruk_max, -skor) < (en_iyi["kuyruk_m_s"] > kuyruk_max,
                                                                         -en_iyi["aciklik_m"])):
            en_iyi = dict(d, aciklik_m=round(skor, 1), disk_acik_m=round(disk, 1), hat_acik_m=round(hat_acik, 1),
                          kuyruk_m_s=round(kuyruk, 2))
    if tercih == "kisa" and bas is not None:
        aday = []
        for d, o, skor in uygunlar:
            if skor < min_aciklik:
                continue
            rota = seyir_rotasi(bas, d["Lc"], alt_min, seyir_pay, dikey_pay)
            kam_ok = o.get("kamikaze_m", math.inf) >= kamikaze_pay
            mm = math.inf
            if hedef is not None:
                yol = [] if rota is None else [bas] + list(rota["noktalar"])
                nk = [(n, e) for a, b in zip(yol, yol[1:]) for n, e, _a, _t in ly._parca(a, b, 0, 0, "s", 10.0)]
                mm = min([math.dist(d["Lc"], hedef) - yaricap] + [math.dist((n, e), hedef) for n, e, _a, _t in hat]
                         + [math.dist(q, hedef) for q in nk])
                o["marker_m"] = round(mm, 1)
            aday.append(((rota is None, mm < marker_ayrilma, not kam_ok, o["kuyruk_m_s"] > kuyruk_max,
                          math.inf if rota is None else rota["uzunluk"], -skor), d, o, skor, rota))
        if aday:
            _k, d, o, skor, rota = min(aday, key=lambda a: a[0])
            en_iyi = dict(d, aciklik_m=round(skor, 1), disk_acik_m=o["disk_acik_m"], hat_acik_m=o["hat_acik_m"],
                          seyir=rota, kamikaze_m=o.get("kamikaze_m"), marker_m=o.get("marker_m"),
                          kuyruk_m_s=o["kuyruk_m_s"])
    return en_iyi, ozet


def ruzgar_bileseni(ruzgar, yon_deg):
    """Rüzgârın (havanın gittiği yön, kuzey/doğu m/s) iniş yönü boyunca bileşeni: > 0 kuyruk, < 0 karşı rüzgâr."""
    a = math.radians(yon_deg)
    return ruzgar[0] * math.cos(a) + ruzgar[1] * math.sin(a)


def ruzgar_oku(arac, sure=5.0):
    """PX4 rüzgâr kestirimi (MAVLink WIND_COV, kuzey/doğu m/s) — sure boyunca ortalama; alınamazsa None."""
    arac.command(MAV_CMD_SET_MESSAGE_INTERVAL, MSG_WIND_COV, 1e6 / 4.0)
    ornek, t0, son = [], time.time(), None
    while time.time() - t0 < sure:
        m = arac.m.messages.get("WIND_COV")
        if m is not None and m is not son and math.isfinite(m.wind_x) and math.isfinite(m.wind_y):
            ornek.append((m.wind_x, m.wind_y)); son = m
        time.sleep(0.1)
    if len(ornek) < 3:
        return None
    return (sum(o[0] for o in ornek) / len(ornek), sum(o[1] for o in ornek) / len(ornek))


def gorev_ogeleri(desen, transit_irtifa, ne_to_latlon, ref_lat, ref_lon, ara=()):
    """[WAYPOINT ara @ transit …] → WAYPOINT Lc @ transit → LOITER_TO_ALT Lc → LAND Td (irtifa eve göre; ev = el
    fırlatma noktası, yerde). ara: seyir rotasının ara noktaları (uav0 NED)."""
    out = []
    for n, e in list(ara) + [desen["Lc"]]:
        la, lo = ne_to_latlon(n, e, ref_lat, ref_lon)
        out.append({"cmd": 16, "p1": 0.0, "p2": 30.0, "p3": 0.0, "p4": math.nan, "lat": la, "lon": lo, "alt": transit_irtifa})
    return out + yg.inis_gorevi(desen, ne_to_latlon, ref_lat, ref_lon)


# ---- uçuş ---------------------------------------------------------------------------------------------------

def _mesaj(arac, tip, t0=0.0):
    m = arac.m.messages.get(tip)
    return m if m is not None and getattr(m, "_timestamp", 0.0) >= t0 else None


def _tarama_son(tarama_sonuc):
    if not tarama_sonuc or not os.path.exists(tarama_sonuc):
        return None
    son = None
    for satir in open(tarama_sonuc):
        satir = satir.strip()
        if satir:
            son = json.loads(satir)
    return son


def _hold_merkezi(tarama_sonuc):
    """alan_tarama sonuç JSONL'ündeki çıkış Hold merkezi (uav0 NED) ya da None."""
    m = ((_tarama_son(tarama_sonuc) or {}).get("cikis_hold") or {}).get("merkez")
    return tuple(m) if m else None


def _tespit_kestirimi(tarama_sonuc):
    """alan_tarama sonucundaki marker KESTİRİMİ (geolocator /hedef_konum; uav0 NED) ya da None. Gerçek konum değil."""
    t = (_tarama_son(tarama_sonuc) or {}).get("tespit") or {}
    try:
        return float(t["x_kuzey"]), float(t["y_dogu"])
    except (KeyError, TypeError, ValueError):
        return None


def arac_baglan(uav):
    import mavlink_takeoff as mt
    arac = mt.Vehicle(uav)
    if not arac.heartbeat_seen.wait(15):
        log("HATA: 15 sn içinde uav0 kalp atışı yok (14540'ı başka süreç mi tutuyor?)"); return None
    return arac


def ucus(args, desen, res, arac=None):
    from v2_orbit_mission import ne_to_latlon
    arac = arac or arac_baglan(args.uav)
    if arac is None:
        return 1
    for msg_id, hz in ((MSG_LOCAL_POSITION_NED, 5.0), (MSG_EXTENDED_SYS_STATE, 2.0)):
        arac.command(MAV_CMD_SET_MESSAGE_INTERVAL, msg_id, 1e6 / hz)
    t0 = time.time()
    while time.time() - t0 < 10.0:
        arac.command(MAV_CMD_REQUEST_MESSAGE, MSG_GPS_GLOBAL_ORIGIN, timeout=1.0)
        if _mesaj(arac, "GPS_GLOBAL_ORIGIN") and _mesaj(arac, "LOCAL_POSITION_NED"):
            break
        time.sleep(0.5)
    org, lp = _mesaj(arac, "GPS_GLOBAL_ORIGIN"), _mesaj(arac, "LOCAL_POSITION_NED")
    if org is None or lp is None:
        log("HATA: GPS_GLOBAL_ORIGIN / LOCAL_POSITION_NED alınamadı"); return 1
    ref_lat, ref_lon, ref_alt = org.latitude * 1e-7, org.longitude * 1e-7, org.altitude * 1e-3
    if not arac.armed or -lp.z < 30.0:
        log(f"HATA: uav0 havada değil (arm={arac.armed}, irtifa {-lp.z:.1f} m)"); return 1
    res["baslangic"] = {"konum": [round(lp.x, 1), round(lp.y, 1), round(-lp.z, 1)], "mod": arac.mode}
    if ortam.gercek():
        log("gerçek kip: benzetime özgü iniş parametreleri (" + ", ".join(yg.INIS_PARAMS) + ") yazılmadı")
    else:
        for ad, (deger, _geri) in yg.INIS_PARAMS.items():
            if not arac.ensure_param(ad, deger):
                log(f"HATA: {ad} yazılamadı"); return 1

    def abort():
        return os.path.exists(args.abort_file)

    def hold_komutu():
        arac.command(MAV_CMD_DO_SET_MODE, 1.0, 4.0, 3.0)

    # kesif_cember_disi fazı: alan_tarama yazmadıysa (eski çıkış / tespit sonrası hâlâ yakında) ilk kez marker
    # kestiriminden ≥ marker_ayrilma ve arama çemberi dışında olunca bu düğüm yazar (bir kez).
    ts = _tarama_son(args.tarama_sonuc) or {}
    gv = ts.get("gorev") or {}
    cd = {"yazildi": bool(ts.get("cember_disi")), "hedef": res.get("hedef_kestirimi"),
          "merkez": gv.get("merkez_ned"), "R": gv.get("yaricap_m") or 0.0}

    def cember_disi(px, py):
        if cd["yazildi"] or cd["hedef"] is None:
            return
        dT = math.dist((px, py), cd["hedef"])
        if dT >= args.marker_ayrilma and (cd["merkez"] is None or math.dist((px, py), cd["merkez"]) > cd["R"]):
            cd["yazildi"] = True
            olay(args.olay_dosya, "kesif_cember_disi", f"keşif çemberden ayrıldı: marker kestirimine {dT:.0f} m",
                 konum=[round(px, 1), round(py, 1)], marker_uzaklik_m=round(dT, 1))

    # 1a) Seyir halinde tırmanış (--tirmanis seyir): uçağın gerçek konumundan Lc'ye rota planlanır (engellere yatayda
    #     ≥ seyir_pay, tırmanış başlangıç irtifasında sayılır); rota varsa Hold'da tırmanılmaz: görev (ara noktalar dahil)
    #     ÖNCE yüklenir, AUTO_MISSION Hold çemberinde rota ilk noktaya ±45° içindeyken VE o anki konumdan ilk bacak
    #     hâlâ açıkken verilir (qr_pass rota kapısı: çıkış dönüşü küçük kalsın); PX4 bacak boyunca tırmanır. Rota yok /
    #     yükleme başarısız / 60 sn'de kapı tutmadı → eski yol (Hold'da tırmanış).
    rota = None
    if args.tirmanis == "seyir":
        p = _mesaj(arac, "LOCAL_POSITION_NED")
        alt0 = min(-p.z, args.transit_irtifa)
        rota = seyir_rotasi((p.x, p.y), desen["Lc"], alt0, args.seyir_pay)
        if rota is None:
            log("seyir rotası yok (engel payı) — Hold'da tırmanışa dönülüyor")
        else:
            ok, acik = yg.gorev_yukle(arac, gorev_ogeleri(desen, args.transit_irtifa, ne_to_latlon, ref_lat, ref_lon,
                                                         rota["noktalar"][:-1]))
            log(f"seyir: iniş görevi yükleme {'✔' if ok else '✘'} ({acik})")
            if not ok:
                rota = None
        if rota is not None:
            ilk, eng = rota["noktalar"][0], _engeller(args.seyir_pay)
            t1 = time.time()
            while True:
                if abort():
                    hold_komutu(); return 2
                p = _mesaj(arac, "LOCAL_POSITION_NED")
                cember_disi(p.x, p.y)
                hata = math.degrees(math.remainder(math.atan2(p.vy, p.vx) - math.atan2(ilk[1] - p.y, ilk[0] - p.x),
                                                   2 * math.pi))
                if (math.hypot(p.vx, p.vy) > 3.0 and abs(hata) <= 45.0
                        and _bacak_acikligi((p.x, p.y), ilk, alt0, eng) >= 0):
                    break
                if time.time() - t1 > 60.0:
                    log("seyir: 60 sn'de rota kapısı tutmadı — Hold'da tırmanışa dönülüyor"); rota = None; break
                time.sleep(0.05)
    if rota is not None:
        res["tirmanis"] = "seyir"
        res["seyir"] = {"baslangic": [round(p.x, 1), round(p.y, 1), round(-p.z, 1)],
                        "noktalar": [[round(a, 1), round(b, 1)] for a, b in rota["noktalar"]],
                        "uzunluk_m": round(rota["uzunluk"]), "aciklik_m": rota["aciklik_m"]}
        olay(args.olay_dosya, "kesif_donus", f"seyir halinde tırmanış {args.transit_irtifa:.0f} m → "
             + " → ".join(f"({a:.0f}, {b:.0f})" for a, b in rota["noktalar"])
             + f" ({rota['uzunluk']:.0f} m, engel açıklığı {rota['aciklik_m']:.0f} m) → iniş deseni, iniş yönü "
             f"{desen['inis_yonu_deg']:.0f}°")
        return _gorev_ve_inis(arac, args, desen, res, ref_lat, ref_lon, rota["noktalar"][:-1], abort, hold_komutu,
                              yuklu=True, izle=cember_disi)
    # 1b) Tırmanış: aynı Hold merkezinde transit irtifasına
    res["tirmanis"] = "hold"
    M = args.hold_merkez or _hold_merkezi(args.tarama_sonuc)
    if M is None:                                       # sonuç yoksa: 30 sn konum ortalaması (Hold çemberi merkezi)
        ornek, t1 = [], time.time()
        while time.time() - t1 < 30.0:
            p = _mesaj(arac, "LOCAL_POSITION_NED")
            ornek.append((p.x, p.y)); time.sleep(0.2)
        M = (sum(o[0] for o in ornek) / len(ornek), sum(o[1] for o in ornek) / len(ornek))
    res["hold_merkez"] = [round(M[0], 1), round(M[1], 1)]
    olay(args.olay_dosya, "kesif_donus", f"tırmanış {args.transit_irtifa:.0f} m (Hold merkezi {M[0]:.0f}, {M[1]:.0f}) "
         f"→ iniş deseni, iniş yönü {desen['inis_yonu_deg']:.0f}°")
    la, lo = ne_to_latlon(M[0], M[1], ref_lat, ref_lon)
    r = arac.command(MAV_CMD_DO_REPOSITION, -1.0, 1.0, 0.0, math.nan, la, lo, ref_alt + args.transit_irtifa)
    log(f"DO_REPOSITION Hold merkezi ({M[0]:.0f}, {M[1]:.0f}) @ {args.transit_irtifa:.0f} m → ack {r}")
    t1 = time.time(); nxt = t1
    while True:
        if abort():
            hold_komutu(); return 2
        p = _mesaj(arac, "LOCAL_POSITION_NED")
        cember_disi(p.x, p.y)
        if -p.z >= args.transit_irtifa - 5.0:
            break
        if time.time() - t1 > 120.0:
            log(f"HATA: 120 sn'de transit irtifasına çıkılamadı ({-p.z:.0f} m) — Hold"); hold_komutu(); return 4
        if time.time() >= nxt:
            nxt += 5.0
            log(f"tırmanış: ({p.x:6.0f}, {p.y:6.0f}) irtifa {-p.z:5.1f} m  mod {arac.mode}")
        time.sleep(0.2)
    res["tirmanis_sn"] = round(time.time() - t1, 1)
    return _gorev_ve_inis(arac, args, desen, res, ref_lat, ref_lon, (), abort, hold_komutu, izle=cember_disi)


def _gorev_ve_inis(arac, args, desen, res, ref_lat, ref_lon, ara, abort, hold_komutu, yuklu=False, izle=None):
    from v2_orbit_mission import ne_to_latlon
    # 2) Görev yükle (seyir dalında önceden yüklendi) + AUTO_MISSION
    if not yuklu:
        ogeler = gorev_ogeleri(desen, args.transit_irtifa, ne_to_latlon, ref_lat, ref_lon, ara)
        ok, acik = yg.gorev_yukle(arac, ogeler)
        log(f"iniş görevi yükleme: {'✔' if ok else '✘'} ({acik})")
        if not ok:
            hold_komutu(); return 4
    t1 = time.time()
    while "MISSION" not in arac.mode:
        if time.time() - t1 > 15.0:
            log(f"HATA: AUTO_MISSION'a geçilemedi (mod {arac.mode}) — Hold"); hold_komutu(); return 4
        arac.command(MAV_CMD_DO_SET_MODE, 1.0, 4.0, 4.0, timeout=1.0)
        time.sleep(0.5)
    log("AUTO_MISSION ✔ — " + "".join(f"WAYPOINT ({a:.0f}, {b:.0f}) → " for a, b in ara)
        + f"WAYPOINT Lc ({desen['Lc'][0]:.0f}, {desen['Lc'][1]:.0f}) @ {args.transit_irtifa:.0f} m → "
        f"LOITER_TO_ALT R {desen['yaricap']:.0f} → {desen['giris_irtifa_m']:.0f} m → LAND ({desen['Td'][0]:.0f}, "
        f"{desen['Td'][1]:.0f}), iniş yönü {desen['inis_yonu_deg']:.0f}°")
    # 3) İniş izleme
    dl, rl = yg._birim(desen["inis_yonu_deg"])
    Td = desen["Td"]
    ins = {}
    res["inis"] = ins
    t1 = time.time(); nxt = t1; faz_inis = False; t_yer = None; en_dusuk = math.inf
    while True:
        if abort():
            hold_komutu(); return 2
        p = _mesaj(arac, "LOCAL_POSITION_NED")
        if izle is not None:
            izle(p.x, p.y)
        ess = _mesaj(arac, "EXTENDED_SYS_STATE")
        alt = -p.z
        en_dusuk = min(en_dusuk, alt)
        if not faz_inis and alt < desen["giris_irtifa_m"] + 3.0 and math.dist((p.x, p.y), Td) < desen["yaklasma_m"] + 60:
            faz_inis = True
            olay(args.olay_dosya, "kesif_inis", f"son yaklaşma: {alt:.0f} m, Td'ye {math.dist((p.x, p.y), Td):.0f} m")
        yerde = ess is not None and ess.landed_state == LANDED_ON_GROUND
        if yerde and t_yer is None and alt < 5.0:
            t_yer = time.time()
            boy = (p.x - Td[0]) * dl[0] + (p.y - Td[1]) * dl[1]
            yan = (p.x - Td[0]) * rl[0] + (p.y - Td[1]) * rl[1]
            ins.update(yer_algilama_saat=time.strftime("%H:%M:%S"), konum=[round(p.x, 1), round(p.y, 1)],
                       boyuna_m=round(boy, 1), yanal_m=round(yan, 1), yer_hizi_m_s=round(math.hypot(p.vx, p.vy), 1),
                       gorevden_sn=round(t_yer - t1, 1))
            log(f"YER ALGILANDI: Td'ye göre boyuna {boy:+.1f} m, yanal {yan:+.1f} m; kalkış noktasına "
                f"{math.hypot(p.x, p.y):.1f} m")
        if t_yer is not None and not arac.armed:
            ins["disarm_sn"] = round(time.time() - t_yer, 1)
            time.sleep(3.0)                              # kayma bitsin
            p = _mesaj(arac, "LOCAL_POSITION_NED")
            ins["son_konum"] = [round(p.x, 1), round(p.y, 1)]
            ins["kalkis_noktasina_m"] = round(math.hypot(p.x, p.y), 1)
            olay(args.olay_dosya, "kesif_disarm", f"keşif İHA indi ve disarm: kalkış noktasına {ins['kalkis_noktasina_m']:.1f} m",
                 kalkis_noktasina_m=ins["kalkis_noktasina_m"])
            res["sonuc"] = "indi"
            return 0
        # i1: PX4 FW yer algılayıcısı gövde inişinden sonra "Landing/Takeoff detected" arasında gidip geliyor (sim hava
        # hızı gürültüsü) → COM_DISARM_LAND sayacı dolmuyor. Uçak durmuşsa (yer hızı < 0,5) 8 sn sonra DISARM komutu.
        # g1: o anda PX4 "Takeoff detected" dediği için normal DISARM reddedildi (ack 1) → yer_gorevi kuralı: araç
        # YERDEYSE (irtifa < 1 m, |vz| < 0,5, yer hızı < 0,5) ZORLA DISARM (21196); havadayken asla.
        duruyor = math.hypot(p.vx, p.vy) < 0.5 and abs(p.vz) < yg.YERDE_VZ and alt < yg.YERDE_IRTIFA
        if t_yer is not None and time.time() - t_yer > 8.0 and "disarm_komut" not in ins and duruyor:
            ins["disarm_komut"] = arac.command(yg.MAV_CMD_COMPONENT_ARM_DISARM, 0)
            log(f"yer algılandı, uçak durdu, 8 sn'de otomatik disarm yok → DISARM komutu (ack {ins['disarm_komut']})")
            if ins["disarm_komut"] != 0:
                time.sleep(1.0)
                p = _mesaj(arac, "LOCAL_POSITION_NED")
                if math.hypot(p.vx, p.vy) < 0.5 and abs(p.vz) < yg.YERDE_VZ and -p.z < yg.YERDE_IRTIFA:
                    ins["disarm_zorla"] = arac.command(yg.MAV_CMD_COMPONENT_ARM_DISARM, 0, yg.ZORLA_DISARM)
                    log(f"DISARM reddedildi (PX4 yer algılayıcısı kararsız) → araç yerde ve duruyor: ZORLA DISARM "
                        f"(ack {ins['disarm_zorla']})")
        if t_yer is not None and time.time() - t_yer > 40.0:      # zorla disarm da olmadı
            res["sonuc"] = "indi_disarm_yok"; return 4
        if t_yer is None and arac.mode not in ("MISSION", "LAND") and time.time() - t1 > 5.0:
            ins["hata"] = f"görev modu bırakıldı ({arac.mode})"
            log(f"İNİŞ BAŞARISIZ: {ins['hata']}; irtifa {alt:.1f} m")
            if alt > 10.0:
                hold_komutu()
            res["sonuc"] = "inis_basarisiz"; return 4
        if t_yer is None and time.time() - t1 > args.inis_asimi:
            ins["hata"] = f"iniş zaman aşımı ({args.inis_asimi:.0f} sn)"
            log(f"İNİŞ BAŞARISIZ: {ins['hata']} — Hold"); hold_komutu()
            res["sonuc"] = "inis_basarisiz"; return 4
        if time.time() >= nxt:
            nxt += 5.0
            log(f"iniş: mod {arac.mode:8s} ({p.x:6.0f}, {p.y:6.0f}) irtifa {alt:5.1f} m  yer hızı "
                f"{math.hypot(p.vx, p.vy):4.1f}  vz {-p.vz:+.1f}  Td'ye {math.dist((p.x, p.y), Td):5.0f} m  "
                f"yerde={yerde}  arm={arac.armed}")
        time.sleep(0.1)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--uav", type=int, default=0)
    ap.add_argument("--inis-yonu", type=float, default=None, help="iniş yönü [°]; verilmezse 0–355 arası en açığı")
    # i1 (2026-11-24): Tulpar Td'yi 62 m geçip yere değdi (flare süzülmesi), 15 m kaydı → toplam +76 m. Td'yi 80 m geri
    # koymak durma noktasını kalkış noktasına getirir (advanced_plane'de de +52…+78 m sistematik taşma ölçülmüştü).
    ap.add_argument("--td-uzaklik", type=float, default=80.0, help="Td, kalkış noktasının bu kadar gerisinde [m]")
    ap.add_argument("--yaklasma", type=float, default=250.0, help="son yaklaşma hattı uzunluğu G → Td [m]")
    ap.add_argument("--giris-irtifa", type=float, default=25.0, help="yaklaşma girişi irtifası [m] (FW_LND_ANG 8° altı)")
    ap.add_argument("--yaricap", type=float, default=80.0, help="alçalma orbiti yarıçapı [m]")
    ap.add_argument("--transit-irtifa", type=float, default=160.0, help="transit irtifası [m] (direk 140 + pay 15 üstü)")
    ap.add_argument("--direk-pay", type=float, default=30.0, help="engellere yatay pay [m]")
    ap.add_argument("--hedef", type=float, nargs=2, default=None, metavar=("N", "E"),
                    help="yaklaşmanın alçak kısmında üstünden geçilmeyecek nokta (marker), uav0 NED. Verilmezse "
                         "--tarama-sonuc'taki tespit KESTİRİMİ (geolocator); o da yoksa yok. (2026-12-14'e dek varsayılan "
                         "−60 −60 = arena marker GERÇEĞİ idi; keşif gerçeği okumamalı)")
    ap.add_argument("--hedef-pay", type=float, default=60.0)
    ap.add_argument("--hold-merkez", type=float, nargs=2, default=None, metavar=("N", "E"))
    ap.add_argument("--tarama-sonuc", default=None, help="alan_tarama sonuç JSONL (çıkış Hold merkezi)")
    ap.add_argument("--inis-asimi", type=float, default=600.0)
    ap.add_argument("--tirmanis", choices=("hold", "seyir"), default="hold",
                    help="hold: çıkış Hold merkezinde transit irtifasına tırman, sonra görev (eski). seyir: engel "
                         "denetimli rota (Lc'ye düz ya da tek ara nokta, engellere yatayda ≥ --seyir-pay) varsa Hold'da "
                         "beklemeden görev başlar, tırmanış bacak boyunca (keşif çemberden hemen uzaklaşır); yoksa hold")
    ap.add_argument("--seyir-pay", type=float, default=65.0, help="seyir bacakları – engel yatay payı [m] (40 + iz payı 25)")
    ap.add_argument("--yon-tercihi", choices=("aciklik", "kisa"), default="aciklik",
                    help="aciklik: engellere en açık iniş yönü (eski). kisa: açıklığı ≥ --min-aciklik yönler içinde "
                         "çıkış Hold merkezinden Lc'ye seyir rotası en kısa olan")
    ap.add_argument("--min-aciklik", type=float, default=30.0)
    ap.add_argument("--kamikaze-us", type=float, nargs=2, default=None, metavar=("N", "E"),
                    help="kamikaze üssü (uav0 NED, ör. 200 −950): iniş deseni üs → marker kestirimi hattından uzak seçilir")
    ap.add_argument("--kamikaze-pay", type=float, default=150.0)
    ap.add_argument("--marker-ayrilma", type=float, default=250.0,
                    help="kisa: iniş deseni ve seyir rotası marker kestiriminden en az bu kadar uzak olanlar önce [m]")
    ap.add_argument("--ruzgar", type=float, nargs=2, default=None, metavar=("N", "E"),
                    help="rüzgâr (havanın gittiği yön, m/s); verilmezse uçuşta PX4 WIND_COV'dan okunur (--kuru'da yok)")
    ap.add_argument("--ruzgar-yok", action="store_true", help="iniş yönü seçiminde rüzgârı yok say (eski davranış)")
    ap.add_argument("--kuyruk-max", type=float, default=1.0, help="izin verilen en büyük kuyruk rüzgârı bileşeni [m/s]")
    ap.add_argument("--abort-file", default="/tmp/kesif_inis.abort")
    ap.add_argument("--olay-dosya", default=None, help="görev olayları JSONL")
    ap.add_argument("--sonuc", default=None, help="sonuç JSON")
    ap.add_argument("--kuru", action="store_true", help="yalnız planı yazdır")
    args = ap.parse_args(argv)
    log(ortam.kip_satiri())
    if ortam.gercek() and args.ruzgar is None and not args.ruzgar_yok:
        # PX4 rüzgâr kestirimine dayanan iniş yönü seçimi benzetimde hiç sınanmadı (gz hava hızı sensörü rüzgârı
        # görmüyor). Gerçek kipte kapalı; ölçülmüş rüzgâr --ruzgar N E ile elle verilebilir.
        args.ruzgar_yok = True
        log("gerçek kip: rüzgâra duyarlı iniş seçimi kapalı (benzetimde doğrulanmadı); elle vermek için --ruzgar N E")
    adaylar = [args.inis_yonu] if args.inis_yonu is not None else [float(a) for a in range(0, 360, 5)]
    hedef = tuple(args.hedef) if args.hedef is not None else _tespit_kestirimi(args.tarama_sonuc)
    bas = tuple(args.hold_merkez) if args.hold_merkez else _hold_merkezi(args.tarama_sonuc)
    kam = None
    if args.kamikaze_us is not None and hedef is not None:
        ku = tuple(args.kamikaze_us)
        dn_k, de_k = hedef[0] - ku[0], hedef[1] - ku[1]
        uz_k = math.hypot(dn_k, de_k)
        # Kamikaze dalıştan sonra da aynı doğrultuda ~550 m tırmanır (S → C); koridoru tırmanış sonuna dek uzat
        kam_son = (hedef[0] + 550.0 * dn_k / uz_k, hedef[1] + 550.0 * de_k / uz_k) if uz_k > 1.0 else hedef
        kam = (ku, kam_son)
    arac, ruzgar = None, None if args.ruzgar_yok else (tuple(args.ruzgar) if args.ruzgar else None)
    if not args.kuru:
        arac = arac_baglan(args.uav)
        if arac is None:
            return 1
        if ruzgar is None and not args.ruzgar_yok:
            ruzgar = ruzgar_oku(arac)
            log("PX4 rüzgâr kestirimi: " + ("yok (WIND_COV gelmedi) — rüzgârsız plan" if ruzgar is None else
                f"kuzey {ruzgar[0]:+.1f}, doğu {ruzgar[1]:+.1f} m/s ({math.hypot(*ruzgar):.1f} m/s)"))
    desen, ozet = inis_plani(adaylar, args.td_uzaklik, args.yaklasma, args.giris_irtifa, args.yaricap, args.direk_pay,
                             kacin=[] if hedef is None else [(hedef[0], hedef[1], args.hedef_pay)], bas=bas,
                             tercih=args.yon_tercihi, min_aciklik=args.min_aciklik, kamikaze_hat=kam,
                             kamikaze_pay=args.kamikaze_pay, seyir_pay=args.seyir_pay, hedef=hedef,
                             marker_ayrilma=args.marker_ayrilma, ruzgar=ruzgar, kuyruk_max=args.kuyruk_max)
    res = {"baslangic_saat": time.strftime("%H:%M:%S"), "arg": vars(args), "plan": desen, "ruzgar": ruzgar,
           "hedef_kestirimi": hedef, "uygun_yonler": [o["yon"] for o in ozet if o["uygun"]]}
    if desen is None:
        log(f"NO-GO: uygun iniş yönü yok ({len(ozet)} aday) — uçak Hold'da kalır")
        res["sonuc"] = "no-go"
    else:
        log(f"iniş planı: yön {desen['inis_yonu_deg']:.0f}°, Td ({desen['Td'][0]:.0f}, {desen['Td'][1]:.0f}), G "
            f"({desen['G'][0]:.0f}, {desen['G'][1]:.0f}) @ {desen['giris_irtifa_m']:.0f} m, Lc ({desen['Lc'][0]:.0f}, "
            f"{desen['Lc'][1]:.0f}) R {desen['yaricap']:.0f}, süzülme {desen['suzulme_deg']:.1f}°, açıklık "
            f"{desen['aciklik_m']:.0f} m (disk {desen['disk_acik_m']:.0f}, hat {desen['hat_acik_m']:.0f}), kuyruk rüzgârı "
            f"{desen.get('kuyruk_m_s', 0.0):+.1f} m/s; "
            f"uygun yönler {res['uygun_yonler']}")
        if bas is not None:
            sr = desen.get("seyir") or seyir_rotasi(bas, desen["Lc"], 100.0, args.seyir_pay)
            log(f"  çıkış Hold merkezi ({bas[0]:.0f}, {bas[1]:.0f}) → Lc seyir rotası: " + (
                "YOK (Hold'da tırmanış)" if sr is None else " → ".join(f"({a:.0f}, {b:.0f})" for a, b in sr["noktalar"])
                + f", {sr['uzunluk']:.0f} m ≈ {sr['uzunluk'] / 15.0:.0f} sn, engel açıklığı {sr['aciklik_m']:.0f} m "
                f"({args.seyir_pay:.0f} m payın ötesinde)") + ("" if desen.get("kamikaze_m") is None else
                                                          f"; iniş deseni kamikaze hattına {desen['kamikaze_m']:.0f} m")
                + ("" if desen.get("marker_m") is None else f"; desen + rota marker kestirimine ≥ {desen['marker_m']:.0f} m"))
    kod = 3
    if args.kuru:
        kod = 0 if desen else 3
    elif desen is not None:
        try:
            kod = ucus(args, desen, res, arac)
        except Exception as e:                           # noqa: BLE001 — sonuç dosyası yine yazılsın
            log(f"HATA: {type(e).__name__}: {e}"); res["hata"] = repr(e); kod = 1
    res["kod"], res["bitis_saat"] = kod, time.strftime("%H:%M:%S")
    if args.sonuc:
        with open(args.sonuc, "w") as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
    return kod


if __name__ == "__main__":
    sys.exit(main())
