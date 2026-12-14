#!/usr/bin/env python3
"""kesif_inis.py kuru testleri (sim gerekmez): iniş planı geometrisi, engel denetimi, görev öğeleri, olay dosyası."""
import json
import math
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kesif_inis as ki  # noqa: E402
import lora_yaklasma as ly  # noqa: E402

N = 0


def ok(kosul, ad):
    global N
    if not kosul:
        print(f"✘ {ad}")
        sys.exit(1)
    N += 1
    print(f"✔ {ad}")


def ne_to_latlon(n, e, lat0, lon0):
    R = 6371000.0
    return lat0 + math.degrees(n / R), lon0 + math.degrees(e / (R * math.cos(math.radians(lat0))))


# 1) otomatik yön seçimi: uygun desen var, açıklıklar ≥ 0, hedefin üstünden alçakta geçmiyor
adaylar = [float(a) for a in range(0, 360, 5)]
d, ozet = ki.inis_plani(adaylar, kacin=[(-60.0, -60.0, 60.0)])
ok(d is not None, "otomatik iniş yönü bulundu")
ok(d["disk_acik_m"] >= 0 and d["hat_acik_m"] >= 0, f"disk/hat açıklığı ≥ 0 ({d['disk_acik_m']}, {d['hat_acik_m']})")
ok(len(ozet) == 72, "72 aday değerlendirildi")
ok(abs(math.hypot(*d["Td"]) - 80.0) < 1.0, "Td kalkış noktasının 80 m gerisinde (Tulpar flare + kayma ≈ 76 m)")
ok(d["suzulme_deg"] < 8.0, f"süzülme {d['suzulme_deg']:.1f}° < FW_LND_ANG 8°")
hat = ly._parca(d["G"], d["Td"], d["giris_irtifa_m"], 0.0, "y")
ok(min(math.hypot(n + 60, e + 60) for n, e, _a, _t in hat) >= 60.0, "yaklaşma hattı marker'a ≥ 60 m")
# 2) seçilen desen en açık olan
uygun = [o for o in ozet if o["uygun"]]
ok(all(min(o["disk_acik_m"], o["hat_acik_m"]) <= d["aciklik_m"] + 1e-6 for o in uygun), "seçilen desen en açık")
# 3) direk_B'nin (0, −140) üstünden geçen 90° iniş (batıdan yaklaşma, alçakta) reddedilir
d90, o90 = ki.inis_plani([90.0])
ok(d90 is None and not o90[0]["uygun"], "90° iniş (direk_B üstünden alçak yaklaşma) reddedildi")
# 4) direk_G (−140, 0) bloklu 0° (güneyden yaklaşma) reddedilir
d0, _ = ki.inis_plani([0.0])
ok(d0 is None, "0° iniş (direk_G üstünden) reddedildi")
# 5) transit irtifası tüm engellerin tepe + dikey payının üstünde (transit bacağı engelsiz varsayımı)
tepe = max(yuk for _ad, _n, _e, yuk, _r in ly.ARENA_ENGELLER_UAV0)
ok(160.0 > tepe + 15.0, f"transit 160 m > en yüksek engel {tepe:.0f} + 15 m")
# 6) görev öğeleri: WAYPOINT(16) @ transit → LOITER_TO_ALT(31) → LAND(21), LAND irtifası 0 (ev = yerde fırlatma noktası)
og = ki.gorev_ogeleri(d, 160.0, ne_to_latlon, 47.397971, 8.546164)
ok([o["cmd"] for o in og] == [16, 31, 21], "öğe sırası WAYPOINT → LOITER_TO_ALT → LAND")
ok(og[0]["alt"] == 160.0 and og[1]["alt"] == 25.0 and og[2]["alt"] == 0.0, "öğe irtifaları 160 / 25 / 0")
ok(og[0]["lat"] == og[1]["lat"] and og[0]["lon"] == og[1]["lon"], "WAYPOINT alçalma orbiti merkezinde")
ok(og[1]["p4"] == 1.0, "LOITER_TO_ALT teğet çıkış (p4=1)")
# 7) alçalma diski engellerden ayrık (disk denetiminin kendisi)
for ad, n, e, yuk, r in ly.ARENA_ENGELLER_UAV0:
    if yuk + 15.0 > d["giris_irtifa_m"]:
        ok(math.hypot(d["Lc"][0] - n, d["Lc"][1] - e) >= d["yaricap"] + r + 30.0 - 1e-6, f"alçalma diski {ad}'dan ayrık")
# 8) Hold merkezi tarama sonucundan okunur; olay dosyası JSONL
with tempfile.TemporaryDirectory() as td:
    p = os.path.join(td, "t.jsonl")
    with open(p, "w") as f:
        f.write(json.dumps({"sonuc": "x"}) + "\n" + json.dumps({"cikis_hold": {"merkez": [199, -169]}}) + "\n")
    ok(ki._hold_merkezi(p) == (199, -169), "çıkış Hold merkezi tarama sonucundan")
    ok(ki._hold_merkezi(os.path.join(td, "yok")) is None, "sonuç yoksa None")
    o = os.path.join(td, "o.jsonl")
    ki.olay(o, "kesif_donus", "deneme", x=1)
    satir = json.loads(open(o).read())
    ok(satir["faz"] == "kesif_donus" and satir["kaynak"] == "kesif_inis" and satir["x"] == 1, "olay satırı JSON")
# 9) --kuru çıkış kodu 0, yasak yönle 3
ok(ki.main(["--kuru"]) == 0, "--kuru: plan var → 0")
ok(ki.main(["--kuru", "--inis-yonu", "90"]) == 3, "--kuru --inis-yonu 90 → NO-GO 3")
# 10) lora_yaklasma: paket modunda zaman aşımı duty aralığını kapsar, kalkış izni bayrağı
a = ly.build_parser().parse_args(["--girdi", "paket"])
ok(ly.zaman_asimi(a) == 10.0 and 2 * ly.zaman_asimi(a) > 6.7, "paket modu zaman aşımı 10 s (2× > duty aralığı 6,7 s)")
ok(ly.zaman_asimi(ly.build_parser().parse_args([])) == 3.0, "json modu zaman aşımı 3 s (değişmedi)")
a = ly.build_parser().parse_args(["--baslat-dosya", "/tmp/x"])
ok(a.baslat_dosya == "/tmp/x" and a.baslat_asimi == 3600.0, "--baslat-dosya / --baslat-asimi")
ok(ly.build_parser().parse_args([]).baslat_dosya is None, "--baslat-dosya varsayılan yok (eski akış aynı)")
# 11) Uzak görev çemberi (2026-12-14): marker KESTİRİMİ tarama sonucundan, seyir halinde tırmanış, kısa yön tercihi
T_EST, KAMI = (451.0, -300.8), (200.0, -950.0)          # T_EST: geolocator kestirimi (gerçek DEĞİL; keşif gerçeği bilmez)
with tempfile.TemporaryDirectory() as td:
    ts = os.path.join(td, "t.jsonl")
    with open(ts, "w") as f:
        f.write(json.dumps({"tespit": {"x_kuzey": T_EST[0], "y_dogu": T_EST[1], "icerik": "ARUCO-0"},
                            "cikis_hold": {"merkez": [79, -309]}}) + "\n")
    ok(ki._tespit_kestirimi(ts) == T_EST and ki._tespit_kestirimi(os.path.join(td, "yok")) is None,
       "marker kestirimi tarama sonucundan (tespit x_kuzey/y_dogu); yoksa None")
    sj = os.path.join(td, "s.json")
    ok(ki.main(["--kuru", "--tarama-sonuc", ts, "--sonuc", sj, "--tirmanis", "seyir", "--yon-tercihi", "kisa",
                "--kamikaze-us", "200", "-950"]) == 0, "--kuru (tarama sonucu + seyir + kısa + kamikaze üssü) → 0")
    r = json.load(open(sj))
    ok(tuple(r["hedef_kestirimi"]) == T_EST and r["arg"]["hedef"] is None,
       "kaçınılan nokta = tarama sonucundaki kestirim (eski sabit −60 −60 gerçek değeri artık varsayılan değil)")
    pd = r["plan"]
    ok(pd["seyir"] is not None and pd["marker_m"] >= 250 and pd["kamikaze_m"] >= 150 and pd["aciklik_m"] >= 30,
       f"kısa tercih: iniş yönü {pd['inis_yonu_deg']:.0f}°, (79, −309) → Lc seyir {pd['seyir']['uzunluk']:.0f} m; desen + "
       f"rota marker'a ≥ {pd['marker_m']:.0f} m, kamikaze hattına ≥ {pd['kamikaze_m']:.0f} m, açıklık {pd['aciklik_m']:.0f} m")
    with open(ts, "w") as f:                                   # tespit yok → kaçınma yok, yine plan var
        f.write(json.dumps({"cikis_hold": {"merkez": [79, -309]}}) + "\n")
    ok(ki.main(["--kuru", "--tarama-sonuc", ts, "--sonuc", sj]) == 0 and json.load(open(sj))["hedef_kestirimi"] is None,
       "tespit kaydı yoksa kaçınma noktası yok, plan yine var")
# seyir rotası: açık bacak doğrudan, direk K'yi kesen bacak tek ara noktayla; bacaklar 100 m'de direklerden ≥ 65 m
r1 = ki.seyir_rotasi((79.0, -309.0), (-316.0, -124.0), 100.0)
ok(r1 is not None and len(r1["noktalar"]) == 1 and r1["aciklik_m"] >= 0, f"açık bacak: ara noktasız ({r1['uzunluk']:.0f} m)")
r2 = ki.seyir_rotasi((200.0, -133.0), (-96.0, 326.0), 100.0)
eng = ki._engeller(65.0)
yol = [(200.0, -133.0)] + list(r2["noktalar"])
ok(r2 is not None and len(r2["noktalar"]) == 2 and all(ki._bacak_acikligi(a, b, 100.0, eng) >= 0 for a, b in zip(yol, yol[1:]))
   and ki._bacak_acikligi((200.0, -133.0), (-96.0, 326.0), 100.0, eng) < 0,
   f"direk K'yi kesen bacak → ara nokta ({r2['noktalar'][0][0]:.0f}, {r2['noktalar'][0][1]:.0f}), {r2['uzunluk']:.0f} m, "
   f"her bacak engellere ≥ 65 m")
ok(min(math.hypot(r2["noktalar"][0][0] - n, r2["noktalar"][0][1] - e) - rr for _a, n, e, y, rr in ly.ARENA_ENGELLER_UAV0
       if y + 15 > 100) >= 65 + 80, "ara nokta engellerden ≥ 65 + 80 m (köşe kesmesi payı)")
ok(ki.seyir_rotasi((200.0, -133.0), (-96.0, 326.0), 200.0)["noktalar"] == [(-96.0, 326.0)],
   "transit irtifasında (200 m > direk 140 + 15) bacak dikeyde ayrık → ara noktasız")
# görev öğeleri: ara nokta WAYPOINT'leri transit irtifasında, sonra Lc
og2 = ki.gorev_ogeleri(d, 160.0, ne_to_latlon, 47.397971, 8.546164, ara=[(300.0, 0.0)])
ok([o["cmd"] for o in og2] == [16, 16, 31, 21] and og2[0]["alt"] == og2[1]["alt"] == 160.0
   and og2[1]["lat"] == og[0]["lat"], "ara noktalı görev: WAYPOINT ara → WAYPOINT Lc → LOITER_TO_ALT → LAND")
# eski varsayılanlar: tercih aciklik → eski seçim birebir (bas verilse de)
d_eski, _ = ki.inis_plani(adaylar, kacin=[(-60.0, -60.0, 60.0)], bas=(79.0, -309.0))
ok(d_eski["inis_yonu_deg"] == d["inis_yonu_deg"] and "seyir" not in d_eski, "tercih 'aciklik' (varsayılan): eski seçim değişmedi")


# 12) Uçuş akışı sahte MAVLink aracıyla (mavlink_takeoff.Vehicle yerine; PX4'ün davranışını TEMSİL ETMEZ — yalnız dal
#     mantığı): seyir dalı (görev önce yüklenir, AUTO_MISSION rota kapısında), geri dönüş dalı (Hold'da tırmanış),
#     kesif_cember_disi yedek fazı.
import threading  # noqa: E402
import time  # noqa: E402
import types  # noqa: E402


class SahteArac:
    HIZ = 4.0                                                  # zaman ölçeği (test kısa sürsün)

    def __init__(self, M, alt=100.0):
        self.M, self.alt0, self.t0 = M, alt, time.time()
        self.mode, self.armed = "LOITER", True
        self.heartbeat_seen = threading.Event()
        self.heartbeat_seen.set()
        self.komutlar, self.yuklenen, self.gecis = [], [], None
        self.hedef_alt, self.t_alt = alt, None
        self.t_gorev = None
        arac = self

        class Mesajlar:
            def get(self, tip):
                return arac.mesaj(tip)
        self.m = types.SimpleNamespace(messages=Mesajlar())

    def durum(self):
        t = time.time()
        if self.t_gorev is not None and t - self.t_gorev > 0.5:            # görevde: (sıçrayarak) Td'ye iniş
            return (-66.0, -46.0, 0.0, 0.0, 0.0, 0.0)
        w = 15.0 / 80.0 * self.HIZ
        f = (t - self.t0) * w
        alt = self.alt0
        if self.t_alt is not None:
            alt = self.hedef_alt if t - self.t_alt > 0.5 else self.alt0
        return (self.M[0] + 80 * math.cos(f), self.M[1] + 80 * math.sin(f), -alt,
                -15 * math.sin(f), 15 * math.cos(f), 0.0)

    def mesaj(self, tip):
        x, y, z, vx, vy, vz = self.durum()
        ts = time.time()
        if tip == "LOCAL_POSITION_NED":
            return types.SimpleNamespace(x=x, y=y, z=z, vx=vx, vy=vy, vz=vz, _timestamp=ts)
        if tip == "GPS_GLOBAL_ORIGIN":
            return types.SimpleNamespace(latitude=473979710, longitude=85461640, altitude=0, _timestamp=ts)
        if tip == "EXTENDED_SYS_STATE":
            yerde = self.t_gorev is not None and ts - self.t_gorev > 0.5
            if yerde and ts - self.t_gorev > 1.0:
                self.armed = False
            return types.SimpleNamespace(landed_state=1 if yerde else 2, _timestamp=ts)
        return None

    def ensure_param(self, ad, deger):
        return True

    def command(self, cmd, *p, timeout=5.0):
        self.komutlar.append((cmd, p))
        if cmd == ki.MAV_CMD_DO_SET_MODE and p[:3] == (1.0, 4.0, 4.0) and self.mode != "MISSION":
            x, y, _z, vx, vy, _ = self.durum()
            ilk = self.yuklenen[-1][0]
            iln, ile = ne_from_latlon(ilk["lat"], ilk["lon"])
            self.gecis = math.degrees(math.remainder(math.atan2(vy, vx) - math.atan2(ile - y, iln - x), 2 * math.pi))
            self.mode, self.t_gorev = "MISSION", time.time()
        if cmd == ki.MAV_CMD_DO_REPOSITION:
            self.hedef_alt, self.t_alt = p[6], time.time()
        return 0


def ne_from_latlon(la, lo):
    R = 6371000.0
    return math.radians(la - 47.397971) * R, math.radians(lo - 8.546164) * R * math.cos(math.radians(47.397971))


def ucus_kos(arglar, M):
    sahte = SahteArac(M)
    eski_mt = sys.modules.get("mavlink_takeoff")
    sys.modules["mavlink_takeoff"] = types.SimpleNamespace(Vehicle=lambda uav: sahte)
    eski_yukle = ki.yg.gorev_yukle
    ki.yg.gorev_yukle = lambda arac, ogeler: (arac.yuklenen.append(ogeler), (True, "sahte ✔"))[1]
    try:
        kod = ki.main(arglar)
    finally:
        ki.yg.gorev_yukle = eski_yukle
        if eski_mt is not None:
            sys.modules["mavlink_takeoff"] = eski_mt
        else:
            del sys.modules["mavlink_takeoff"]
    return kod, sahte


with tempfile.TemporaryDirectory() as td:
    ts = os.path.join(td, "t.jsonl")
    with open(ts, "w") as f:
        f.write(json.dumps({"tespit": {"x_kuzey": T_EST[0], "y_dogu": T_EST[1]}, "cikis_hold": {"merkez": [79, -309]},
                            "gorev": {"merkez_ned": [450.0, -300.0], "yaricap_m": 100.0}}) + "\n")
    olay_d, sonuc_d = os.path.join(td, "o.jsonl"), os.path.join(td, "s.json")
    ortak = ["--tarama-sonuc", ts, "--olay-dosya", olay_d, "--sonuc", sonuc_d, "--abort-file", os.path.join(td, "abort"),
             "--yon-tercihi", "kisa", "--kamikaze-us", "200", "-950"]
    kod, sahte = ucus_kos(ortak + ["--tirmanis", "seyir"], (79.0, -309.0))
    r = json.load(open(sonuc_d))
    fazlar = [json.loads(x)["faz"] for x in open(olay_d)]
    ok(kod == 0 and r["tirmanis"] == "seyir" and r["sonuc"] == "indi", f"sahte uçuş, seyir dalı: kod {kod}, sonuç {r.get('sonuc')}")
    ok(len(sahte.yuklenen) == 1 and sahte.yuklenen[0][0]["cmd"] == 16 and sahte.yuklenen[0][0]["alt"] == 160.0
       and not any(c == ki.MAV_CMD_DO_REPOSITION for c, _ in sahte.komutlar),
       "seyir: görev bir kez yüklendi (WAYPOINT @160 ilk öğe), Hold'da tırmanış komutu (DO_REPOSITION) YOK")
    ok(sahte.gecis is not None and abs(sahte.gecis) <= 50.0,                # 45° + döngü gecikmesindeki dönüş payı
       f"AUTO_MISSION rota kapısında verildi (rota–ilk nokta kerterizi farkı {sahte.gecis:+.0f}°, kapı ±45°)")
    ok(fazlar[:2] == ["kesif_cember_disi", "kesif_donus"] and "kesif_disarm" in fazlar,
       f"olaylar: {fazlar} — alan_tarama yazmadığı için kesif_cember_disi yedekte kesif_inis'ten")
    kod, sahte = ucus_kos(ortak + ["--tirmanis", "seyir", "--seyir-pay", "3000"], (79.0, -309.0))
    r = json.load(open(sonuc_d))
    ok(kod == 0 and r["tirmanis"] == "hold" and any(c == ki.MAV_CMD_DO_REPOSITION for c, _ in sahte.komutlar)
       and len(sahte.yuklenen) == 1, "seyir rotası yoksa (pay 3000 m) eski dal: Hold'da tırmanış → görev")
    kod, sahte = ucus_kos(ortak, (79.0, -309.0))
    r = json.load(open(sonuc_d))
    ok(kod == 0 and r["tirmanis"] == "hold", "varsayılan --tirmanis hold: eski davranış (Hold merkezinde tırmanış)")
print(f"TAMAM: {N} doğrulama geçti")
