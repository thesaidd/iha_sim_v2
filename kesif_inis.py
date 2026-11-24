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
import yer_gorevi as yg

MAV_CMD_DO_SET_MODE, MAV_CMD_DO_REPOSITION = 176, 192
MAV_CMD_SET_MESSAGE_INTERVAL, MAV_CMD_REQUEST_MESSAGE = 511, 512
MSG_LOCAL_POSITION_NED, MSG_GPS_GLOBAL_ORIGIN, MSG_EXTENDED_SYS_STATE = 32, 49, 245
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


def inis_plani(yon_adaylari, td_uzaklik=80.0, yaklasma_m=250.0, giris_irtifa=25.0, yaricap=80.0, direk_pay=30.0,
               dikey_pay=15.0, kacin=()):
    """Her aday iniş yönü için yer_gorevi.inis_deseni (Td orijinin td_uzaklik m gerisinde) kurulur; alçalma diski ve
    yaklaşma hattı (G → Td, giriş irtifasından 0'a) arena engellerine karşı denetlenir. kacin: [(n, e, r)] yaklaşma
    hattının alçak kısmında üstünden geçilmemesi istenen noktalar (ör. hedef marker: düşük irtifada sahte gözlem).
    Dönüş: en geniş açıklıklı uygun desen (dict, 'aciklik_m' ile) ya da None + tüm adayların özeti."""
    engeller = [{"ad": ad, "n": n, "e": e, "yuk": yuk, "r": r, "pay_y": direk_pay, "pay_d": dikey_pay}
                for ad, n, e, yuk, r in ly.ARENA_ENGELLER_UAV0]
    ozet, en_iyi = [], None
    for yon in yon_adaylari:
        d = yg.inis_deseni(yon, td_uzaklik, yaklasma_m, giris_irtifa, yaricap)
        disk = _disk_acikligi(d["Lc"], yaricap, giris_irtifa, engeller)
        hat = ly._parca(d["G"], d["Td"], giris_irtifa, 0.0, "yaklasma")
        ihlal, acik = ly.yol_ihlalleri(hat, engeller)
        hat_acik = min(acik.values()) if acik else math.inf
        kac = min((math.hypot(n - k[0], e - k[1]) - k[2] for n, e, _a, _t in hat for k in kacin), default=math.inf)
        uygun = disk >= 0 and not ihlal and kac >= 0
        skor = min(disk, hat_acik)
        ozet.append({"yon": yon, "uygun": uygun, "disk_acik_m": round(disk, 1), "hat_acik_m": round(hat_acik, 1),
                     "kacin_m": round(kac, 1)})
        if uygun and (en_iyi is None or skor > en_iyi["aciklik_m"]):
            en_iyi = dict(d, aciklik_m=round(skor, 1), disk_acik_m=round(disk, 1), hat_acik_m=round(hat_acik, 1))
    return en_iyi, ozet


def gorev_ogeleri(desen, transit_irtifa, ne_to_latlon, ref_lat, ref_lon):
    """WAYPOINT Lc @ transit → LOITER_TO_ALT Lc → LAND Td (irtifa eve göre; ev = el fırlatma noktası, yerde)."""
    la, lo = ne_to_latlon(desen["Lc"][0], desen["Lc"][1], ref_lat, ref_lon)
    wp = {"cmd": 16, "p1": 0.0, "p2": 30.0, "p3": 0.0, "p4": math.nan, "lat": la, "lon": lo, "alt": transit_irtifa}
    return [wp] + yg.inis_gorevi(desen, ne_to_latlon, ref_lat, ref_lon)


# ---- uçuş ---------------------------------------------------------------------------------------------------

def _mesaj(arac, tip, t0=0.0):
    m = arac.m.messages.get(tip)
    return m if m is not None and getattr(m, "_timestamp", 0.0) >= t0 else None


def _hold_merkezi(tarama_sonuc):
    """alan_tarama sonuç JSONL'ündeki çıkış Hold merkezi (uav0 NED) ya da None."""
    if not tarama_sonuc or not os.path.exists(tarama_sonuc):
        return None
    son = None
    for satir in open(tarama_sonuc):
        satir = satir.strip()
        if satir:
            son = json.loads(satir)
    m = ((son or {}).get("cikis_hold") or {}).get("merkez")
    return tuple(m) if m else None


def ucus(args, desen, res):
    import mavlink_takeoff as mt
    from v2_orbit_mission import ne_to_latlon
    arac = mt.Vehicle(args.uav)
    if not arac.heartbeat_seen.wait(15):
        log("HATA: 15 sn içinde uav0 kalp atışı yok (14540'ı başka süreç mi tutuyor?)"); return 1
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
    for ad, (deger, _geri) in yg.INIS_PARAMS.items():
        if not arac.ensure_param(ad, deger):
            log(f"HATA: {ad} yazılamadı"); return 1

    def abort():
        return os.path.exists(args.abort_file)

    def hold_komutu():
        arac.command(MAV_CMD_DO_SET_MODE, 1.0, 4.0, 3.0)

    # 1) Tırmanış: aynı Hold merkezinde transit irtifasına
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
        if -p.z >= args.transit_irtifa - 5.0:
            break
        if time.time() - t1 > 120.0:
            log(f"HATA: 120 sn'de transit irtifasına çıkılamadı ({-p.z:.0f} m) — Hold"); hold_komutu(); return 4
        if time.time() >= nxt:
            nxt += 5.0
            log(f"tırmanış: ({p.x:6.0f}, {p.y:6.0f}) irtifa {-p.z:5.1f} m  mod {arac.mode}")
        time.sleep(0.2)
    res["tirmanis_sn"] = round(time.time() - t1, 1)
    # 2) Görev yükle + AUTO_MISSION
    ogeler = gorev_ogeleri(desen, args.transit_irtifa, ne_to_latlon, ref_lat, ref_lon)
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
    log(f"AUTO_MISSION ✔ — WAYPOINT Lc ({desen['Lc'][0]:.0f}, {desen['Lc'][1]:.0f}) @ {args.transit_irtifa:.0f} m → "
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
    ap.add_argument("--hedef", type=float, nargs=2, default=(-60.0, -60.0), metavar=("N", "E"),
                    help="yaklaşmanın alçak kısmında üstünden geçilmeyecek nokta (marker), uav0 NED")
    ap.add_argument("--hedef-pay", type=float, default=60.0)
    ap.add_argument("--hold-merkez", type=float, nargs=2, default=None, metavar=("N", "E"))
    ap.add_argument("--tarama-sonuc", default=None, help="alan_tarama sonuç JSONL (çıkış Hold merkezi)")
    ap.add_argument("--inis-asimi", type=float, default=600.0)
    ap.add_argument("--abort-file", default="/tmp/kesif_inis.abort")
    ap.add_argument("--olay-dosya", default=None, help="görev olayları JSONL")
    ap.add_argument("--sonuc", default=None, help="sonuç JSON")
    ap.add_argument("--kuru", action="store_true", help="yalnız planı yazdır")
    args = ap.parse_args(argv)
    adaylar = [args.inis_yonu] if args.inis_yonu is not None else [float(a) for a in range(0, 360, 5)]
    desen, ozet = inis_plani(adaylar, args.td_uzaklik, args.yaklasma, args.giris_irtifa, args.yaricap, args.direk_pay,
                             kacin=[(args.hedef[0], args.hedef[1], args.hedef_pay)])
    res = {"baslangic_saat": time.strftime("%H:%M:%S"), "arg": vars(args), "plan": desen,
           "uygun_yonler": [o["yon"] for o in ozet if o["uygun"]]}
    if desen is None:
        log(f"NO-GO: uygun iniş yönü yok ({len(ozet)} aday) — uçak Hold'da kalır")
        res["sonuc"] = "no-go"
    else:
        log(f"iniş planı: yön {desen['inis_yonu_deg']:.0f}°, Td ({desen['Td'][0]:.0f}, {desen['Td'][1]:.0f}), G "
            f"({desen['G'][0]:.0f}, {desen['G'][1]:.0f}) @ {desen['giris_irtifa_m']:.0f} m, Lc ({desen['Lc'][0]:.0f}, "
            f"{desen['Lc'][1]:.0f}) R {desen['yaricap']:.0f}, süzülme {desen['suzulme_deg']:.1f}°, açıklık "
            f"{desen['aciklik_m']:.0f} m (disk {desen['disk_acik_m']:.0f}, hat {desen['hat_acik_m']:.0f}); "
            f"uygun yönler {res['uygun_yonler']}")
    kod = 3
    if args.kuru:
        kod = 0 if desen else 3
    elif desen is not None:
        try:
            kod = ucus(args, desen, res)
        except Exception as e:                           # noqa: BLE001 — sonuç dosyası yine yazılsın
            log(f"HATA: {type(e).__name__}: {e}"); res["hata"] = repr(e); kod = 1
    res["kod"], res["bitis_saat"] = kod, time.strftime("%H:%M:%S")
    if args.sonuc:
        with open(args.sonuc, "w") as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
    return kod


if __name__ == "__main__":
    sys.exit(main())
