#!/usr/bin/env python3
"""ortam_test.py — gerçek uçuş kipi kuru testi (PX4 / gz gerekmez; yalnız geçici dizine yazar).

1) Benzetim kipi (varsayılan) DEĞİŞMEDİ: engel listeleri ve argüman varsayılanları eski değerlerinde.
2) Parametre yazım koruması: benzetimde otopilot SITL değilse yazım reddedilir; gerçekte yalnız izinli parametre.
3) Arm öncesi ön kontrol: gerçekte benzetim değerleri arm'ı engeller, güvenli değerler geçer; benzetimde ön kontrol yok.
4) Bağlantı ve engel dosyası: ortam değişkenleri, hatalı dosya reddi.
5) Betik düzeyi (alt süreç, BAP_ORTAM=gercek): lora_yaklasma / qr_pass / kesif_inis varsayılanları ve redleri,
   mavlink_takeoff benzetim seçeneklerinin reddi, launch_all.sh'nin reddi, el fırlatma darbesinin reddi.
Çıkış kodu 0 = hepsi geçti.
"""
import json
import os
import subprocess
import sys
import tempfile
import threading
import types

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
for _d in ("BAP_ORTAM", "BAP_MAVLINK", "BAP_SYSID", "BAP_BAUD", "BAP_ENGEL_DOSYASI"):
    os.environ.pop(_d, None)
import ortam  # noqa: E402

n = 0


def ok(kosul, mesaj):
    global n
    if not kosul:
        print(f"✘ {mesaj}")
        sys.exit(1)
    n += 1
    print(f"✔ {mesaj}")


def hata_mi(f, *a, icerik=""):
    try:
        f(*a)
    except ortam.OrtamHatasi as e:
        return icerik in str(e)
    return False


class _ortam:
    """with _ortam(BAP_ORTAM="gercek", ...): ortam değişkenlerini geçici olarak ayarlar."""

    def __init__(self, **kw):
        self.kw, self.eski = kw, {}

    def __enter__(self):
        for k, v in self.kw.items():
            self.eski[k] = os.environ.get(k)
            os.environ[k] = v

    def __exit__(self, *a):
        for k, v in self.eski.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


# ------------------------------------------------------------------ 1) benzetim kipi değişmedi
ok(ortam.ortam() == "sim" and not ortam.gercek(), "varsayılan ortam benzetim")
with _ortam(BAP_ORTAM="ucak"):
    ok(hata_mi(ortam.ortam, icerik="geçersiz"), "geçersiz BAP_ORTAM reddedilir")
import lora_yaklasma as ly  # noqa: E402
ok(ly.ARENA_ENGELLER_UAV0 == ly._SIM_ARENA_ENGELLER and len(ly.ARENA_ENGELLER_UAV0) == 10,
   "benzetimde arena engelleri eski 10 öğe")
a = ly.build_parser().parse_args([])
ok((a.girdi, a.uav0_kaynak, a.yaw_denetimi) == ("json", "canli", 1),
   "benzetimde lora_yaklasma varsayılanları eski (json, canli, yaw denetimi 1)")
ok(ly.gercek_kip_denetimi(a) is None, "benzetimde gerçek kip denetimi devre dışı")
ok(ortam.mavlink_baglantisi(1, "udpin:0.0.0.0:14541") == ("udpin:0.0.0.0:14541", 2, None),
   "benzetimde MAVLink bağlantısı eski (SITL adresi, sysid uav+1)")

# ------------------------------------------------------------------ 2–3) Vehicle korumaları (sahte bağlantı)
import mavlink_takeoff as mt  # noqa: E402


class SahteMav:
    def __init__(self):
        self.giden = []

    def param_set_send(self, *a):
        self.giden.append(("param_set", a[2]))

    def param_request_read_send(self, *a):
        self.giden.append(("param_read", a[2]))

    def command_long_send(self, *a):
        self.giden.append(("komut", a[2]))


def sahte_arac(paramlar):
    v = mt.Vehicle.__new__(mt.Vehicle)
    v.uav_id, v.name, v.sysid, v.url = 0, "uav0", 1, "sahte"
    v.m = types.SimpleNamespace(mav=SahteMav())
    v.send_lock, v.params, v.acks = threading.Lock(), {}, {}
    v._sitl, v._on_kontrol_gecti = None, False
    v.log = lambda m: None
    v.get_param = lambda ad, timeout=5.0: paramlar.get(ad)
    return v


def yazildi(v):
    return [x for x in v.m.mav.giden if x[0] == "param_set"]


GUVENLI = {"NAV_DLL_ACT": (2, 6), "ASPD_DO_CHECKS": (7, 6), "EKF2_IMU_CTRL": (7, 6)}
SIMDEGERI = {"NAV_DLL_ACT": (0, 6), "ASPD_DO_CHECKS": (0, 6), "EKF2_IMU_CTRL": (5, 6)}
SITL = {ortam.SITL_PARAMETRESI: (1, 6)}
ARM = mt.mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM

v = sahte_arac(dict(GUVENLI))                                   # gerçek donanım gibi: SIM_GZ_EN yok
ok(hata_mi(v.set_param, "NAV_DLL_ACT", 0, 6, 0.01, icerik="SITL değil") and not yazildi(v),
   "benzetim kipinde SITL olmayan otopilota parametre YAZILMAZ")
v = sahte_arac({**GUVENLI, **SITL})
v.set_param("NAV_DLL_ACT", 0, 6, timeout=0.01)
ok(yazildi(v) == [("param_set", b"NAV_DLL_ACT")], "benzetim kipinde SITL'e parametre yazılır (eski davranış)")
v = sahte_arac(dict(SIMDEGERI))
v.command(ARM, 1, timeout=0.01)
ok(("komut", ARM) in v.m.mav.giden, "benzetim kipinde arm'da ön kontrol yok (eski davranış)")

with _ortam(BAP_ORTAM="gercek"):
    v = sahte_arac({**GUVENLI, **SITL})
    ok(hata_mi(v.set_param, "NAV_DLL_ACT", 0, 6, 0.01, icerik="gerçek kipte") and not yazildi(v),
       "gerçek kipte benzetim parametresi YAZILMAZ")
    ok(hata_mi(v.set_param, "FW_RR_P", 0.08, 9, 0.01) and hata_mi(v.set_param, "FW_T_SINK_MAX", 5.0, 9, 0.01),
       "gerçek kipte benzetim modeline göre ayarlı uçuş kazançları YAZILMAZ")
    v.set_param("MIS_TAKEOFF_ALT", 100.0, 9, timeout=0.01)
    ok(yazildi(v) == [("param_set", b"MIS_TAKEOFF_ALT")], "gerçek kipte görev parametresi (MIS_TAKEOFF_ALT) yazılır")
    v = sahte_arac(dict(SIMDEGERI))
    ok(hata_mi(v.command, ARM, 1, icerik="ön kontrol") and ("komut", ARM) not in v.m.mav.giden,
       "gerçek kipte benzetim değerleri varken arm GÖNDERİLMEZ")
    v = sahte_arac({"NAV_DLL_ACT": (2, 6), "ASPD_DO_CHECKS": (7, 6)})
    ok(hata_mi(v.command, ARM, 1, icerik="EKF2_IMU_CTRL okunamadı"), "gerçek kipte okunamayan parametre arm'ı engeller")
    v = sahte_arac(dict(GUVENLI))
    v.command(ARM, 1, timeout=0.01)
    ok(("komut", ARM) in v.m.mav.giden and v._on_kontrol_gecti, "gerçek kipte güvenli değerlerle arm gönderilir")
    v = sahte_arac(dict(SIMDEGERI))
    v.command(ARM, 0, timeout=0.01)
    ok(("komut", ARM) in v.m.mav.giden, "gerçek kipte disarm ön kontrole takılmaz")
ok(ortam.on_kontrol(lambda ad: {"NAV_DLL_ACT": 2, "ASPD_DO_CHECKS": 3, "EKF2_IMU_CTRL": 3}[ad]) == [],
   "ön kontrol: bit 1 açık EKF2_IMU_CTRL (3) ve ASPD_DO_CHECKS 3 güvenli sayılır")

# ------------------------------------------------------------------ 4) bağlantı ve engel dosyası
with _ortam(BAP_ORTAM="gercek"):
    ok(hata_mi(ortam.mavlink_baglantisi, 0, "x", icerik="BAP_MAVLINK"), "gerçek kipte BAP_MAVLINK zorunlu")
    with _ortam(BAP_MAVLINK="/dev/ttyAMA0", BAP_SYSID="3", BAP_BAUD="57600"):
        ok(ortam.mavlink_baglantisi(0, "x") == ("/dev/ttyAMA0", 3, 57600), "gerçek kipte bağlantı ortam değişkenlerinden")
    ok(hata_mi(ortam.engeller, ly._SIM_ARENA_ENGELLER, icerik="BAP_ENGEL_DOSYASI"), "gerçek kipte engel dosyası zorunlu")

tmp = tempfile.mkdtemp(prefix="ortam_test_")
engel = os.path.join(tmp, "engel.json")
with open(engel, "w", encoding="utf-8") as f:
    json.dump([{"ad": "direk_kuzey", "kuzey_m": 140, "dogu_m": 0, "yukseklik_m": 30, "yaricap_m": 2},
               {"ad": "ev", "kuzey_m": 60, "dogu_m": -200, "yukseklik_m": 8, "yaricap_m": 9}], f)
bos = os.path.join(tmp, "bos.json")
with open(bos, "w", encoding="utf-8") as f:
    f.write("[]")
bozuk = os.path.join(tmp, "bozuk.json")
with open(bozuk, "w", encoding="utf-8") as f:
    json.dump([{"ad": "eksik", "kuzey_m": 1}], f)
ok(ortam.engel_dosyasi_oku(engel) == (("direk_kuzey", 140.0, 0.0, 30.0, 2.0), ("ev", 60.0, -200.0, 8.0, 9.0)),
   "engel dosyası okunur")
ok(ortam.engel_dosyasi_oku(bos) == (), "boş engel dosyası = sahada engel yok")
ok(hata_mi(ortam.engel_dosyasi_oku, bozuk, icerik="eksik/hatalı"), "eksik alanlı engel dosyası reddedilir")
ok(hata_mi(ortam.engel_dosyasi_oku, os.path.join(tmp, "yok.json"), icerik="okunamadı"), "olmayan engel dosyası reddedilir")


# ------------------------------------------------------------------ 5) betik düzeyi (alt süreç, gerçek kip)
def kos(kod_veya_arg, ek_ortam, betik=False, girdi=None):
    env = {**os.environ, "BAP_ORTAM": "gercek", **ek_ortam}
    komut = [sys.executable] + (kod_veya_arg if betik else ["-c", kod_veya_arg])
    return subprocess.run(komut, cwd=HERE, env=env, capture_output=True, text=True, timeout=120, input=girdi)


r = kos("import lora_yaklasma as ly; a = ly.build_parser().parse_args([]); "
        "print(a.girdi, a.uav0_kaynak, a.yaw_denetimi, len(ly.ARENA_ENGELLER_UAV0), ly.gercek_kip_denetimi(a)); "
        "a.uav0_kaynak = 'aninda'; print(ly.gercek_kip_denetimi(a) is not None); "
        "a.uav0_kaynak = 'sabit'; a.girdi = 'json'; print(ly.gercek_kip_denetimi(a) is not None)",
        {"BAP_ENGEL_DOSYASI": engel})
ok(r.returncode == 0 and r.stdout.split() == ["paket", "sabit", "0", "2", "None", "True", "True"],
   f"gerçek kipte lora_yaklasma: varsayılanlar paket/sabit/0, engeller dosyadan, canlı uav0 ve json reddedilir ({r.stdout.strip()!r})")
r = kos("import lora_yaklasma", {})
ok(r.returncode != 0 and "BAP_ENGEL_DOSYASI" in r.stderr, "gerçek kipte engel dosyası olmadan lora_yaklasma başlamaz")
r = kos("import qr_pass as q; print(sorted(q.PYLONS.items()))", {"BAP_ENGEL_DOSYASI": engel})
ok(r.returncode == 0 and "('direk_kuzey', (140.0, 0.0))" in r.stdout and "'K'" not in r.stdout,
   "gerçek kipte tarama kaçınma noktaları saha engel dosyasından (arena direkleri yok)")
r = kos("import qr_pass as q; print(sorted(q.PYLONS))", {})
ok(r.returncode != 0, "gerçek kipte engel dosyası olmadan tarama planı başlamaz")
r = kos(["mavlink_takeoff.py", "--params-only"], {"BAP_MAVLINK": "udpin:127.0.0.1:1"}, betik=True)
ok(r.returncode == 2 and "gerçek kipte" in r.stderr, "gerçek kipte mavlink_takeoff --params-only reddedilir")
r = kos("import el_firlatma as e; e.Darbe().hazirla()", {})
ok(r.returncode != 0 and "yalnız benzetimde" in r.stderr, "gerçek kipte Gazebo el fırlatma darbesi reddedilir")
r = kos(["kesif_inis.py", "--hedef", "250", "150", "--hold-merkez", "0", "300", "--kuru"],
        {"BAP_ENGEL_DOSYASI": engel}, betik=True)
ok("rüzgâra duyarlı iniş seçimi kapalı" in r.stdout, "gerçek kipte keşif inişinde rüzgâra göre yön seçimi kapalı")
r = subprocess.run(["bash", "-c", "set -e; source <(sed -n '1,8p' launch_all.sh)"], cwd=HERE,
                   env={**os.environ, "BAP_ORTAM": "gercek"}, capture_output=True, text=True, timeout=30)
ok(r.returncode == 1 and "yalnız benzetim" in r.stderr, "gerçek kipte launch_all.sh çalışmaz")

for f in (engel, bos, bozuk):
    os.remove(f)
os.rmdir(tmp)
print(f"TAMAM: {n} doğrulama geçti")
