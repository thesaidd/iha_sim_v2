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
print(f"TAMAM: {N} doğrulama geçti")
