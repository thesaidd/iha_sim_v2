#!/usr/bin/env python3
"""ortam.py — görev betiklerinin çalışma ortamı: benzetim (SITL) ya da gerçek uçak.

NEDEN. Görev betikleri SITL için yazıldı ve otopilota benzetime özgü parametreler yazıyor (hava hızı denetimleri
kapalı, veri bağı kaybında eylem yok, ivmeölçer bias kestirimi kapalı, benzetim modeline göre ayarlanmış uçuş
kazançları). Aynı betik gerçek uçağın otopilotuna bağlanırsa bu değerleri oraya da yazar. Bu modül betiklerin
hangi ortamda çalıştığını tek bir yerden belirler ve gerçek uçakta güvenliği bozacak her şeyi engeller.

SEÇİM. `BAP_ORTAM` ortam değişkeni: `sim` (varsayılan, bugünkü davranış birebir aynı) ya da `gercek`.

GERÇEK KİPTE (BAP_ORTAM=gercek):
  - Otopilota yalnız görev düzeyindeki parametreler yazılır (GERCEK_IZINLI_PARAMLAR). Benzetim parametreleri,
    benzetim modeline göre ayarlanmış uçuş/fırlatma/iniş değerleri yazılmaz; uçağın parametreleri QGroundControl
    ile uçağa özgü dosyadan yönetilir.
  - Arm komutundan önce ön kontrol: veri bağı kaybı eylemi, hava hızı denetimleri ve ivmeölçer bias kestirimi
    benzetim değerindeyse arm GÖNDERİLMEZ (GERCEK_ON_KONTROL).
  - MAVLink bağlantısı `BAP_MAVLINK` ile verilir (ör. `/dev/ttyAMA0` ya da `udpin:0.0.0.0:14550`); sysid
    `BAP_SYSID` (varsayılan 1), seri hız `BAP_BAUD` (varsayılan 921600).
  - Engeller benzetim arenasından değil, sahanın engel dosyasından (`BAP_ENGEL_DOSYASI`, JSON) okunur.
  - Gazebo'ya özgü işler (el fırlatma darbesi, gerçek zaman çarpanı izleme, launch_all.sh) çalışmaz.

KİP UNUTULURSA. `sim` kipinde bir parametre yazılmadan önce bağlanılan otopilotun SITL olduğu doğrulanır: yalnız
SITL derlemesinde bulunan `SIM_GZ_EN` parametresi (PX4 gz_bridge) okunamazsa yazım reddedilir. Yani gerçek bir
Pixhawk'a benzetim parametresi hiçbir kipte yazılamaz.

Engel dosyası biçimi (keşif aracının kalkış noktasına göre yerel NED, metre):
  [{"ad": "direk_kuzey", "kuzey_m": 140.0, "dogu_m": 0.0, "yukseklik_m": 30.0, "yaricap_m": 2.0}, ...]
"""
import json
import math
import os

ORTAMLAR = ("sim", "gercek")
SITL_PARAMETRESI = "SIM_GZ_EN"            # PX4 gz_bridge: yalnız SITL derlemesinde tanımlı
GERCEK_IZINLI_PARAMLAR = frozenset({"MIS_TAKEOFF_ALT"})

# Gerçek uçakta benzetim değerinde bulunursa arm'ı engelleyen parametreler: (ad, tehlikeli_mi(değer), açıklama)
GERCEK_ON_KONTROL = (
    ("NAV_DLL_ACT", lambda v: int(round(v)) == 0, "veri bağı koparsa hiçbir eylem yok (benzetim değeri 0)"),
    ("ASPD_DO_CHECKS", lambda v: int(round(v)) == 0, "hava hızı sensörü denetimleri kapalı (benzetim değeri 0)"),
    ("EKF2_IMU_CTRL", lambda v: not (int(round(v)) & 2), "ivmeölçer bias kestirimi kapalı (benzetim değeri 5)"),
)


class OrtamHatasi(RuntimeError):
    """Ortamla uyumsuz bir işlem istendi; betik durmalı."""


def ortam() -> str:
    o = os.environ.get("BAP_ORTAM", "sim").strip().lower()
    if o not in ORTAMLAR:
        raise OrtamHatasi(f"BAP_ORTAM={o!r} geçersiz; 'sim' ya da 'gercek' olmalı")
    return o


def gercek() -> bool:
    return ortam() == "gercek"


def kip_satiri() -> str:
    return "ortam: GERÇEK UÇAK (BAP_ORTAM=gercek)" if gercek() else "ortam: benzetim (SITL)"


def mavlink_baglantisi(uav_id: int, sitl_url: str):
    """(url, sysid, baud). Benzetimde SITL adresi ve uav_id+1 (bugünkü davranış); gerçekte ortam değişkenleri."""
    if not gercek():
        return sitl_url, uav_id + 1, None
    url = os.environ.get("BAP_MAVLINK", "").strip()
    if not url:
        raise OrtamHatasi("gerçek kipte BAP_MAVLINK gerekli (ör. /dev/ttyAMA0 ya da udpin:0.0.0.0:14550)")
    try:
        sysid = int(os.environ.get("BAP_SYSID", "1"))
        baud = int(os.environ.get("BAP_BAUD", "921600"))
    except ValueError as e:
        raise OrtamHatasi(f"BAP_SYSID / BAP_BAUD tamsayı olmalı: {e}") from None
    return url, sysid, baud


def param_yazimi_denetle(ad: str, sitl_mi) -> None:
    """Otopilota parametre yazmadan hemen önce çağrılır. `sitl_mi`: argümansız, bağlanılan otopilot SITL mi
    (bool) döndüren çağrılabilir; yalnız benzetim kipinde kullanılır. Yazım uygun değilse OrtamHatasi."""
    if gercek():
        if ad not in GERCEK_IZINLI_PARAMLAR:
            izinli = ", ".join(sorted(GERCEK_IZINLI_PARAMLAR))
            raise OrtamHatasi(f"gerçek kipte {ad} yazılmaz: uçağın parametreleri QGroundControl ile uçağa özgü "
                              f"dosyadan yönetilir (betiklerin yazabildikleri: {izinli})")
        return
    if not sitl_mi():
        raise OrtamHatasi(f"bağlanılan otopilot SITL değil ({SITL_PARAMETRESI} okunamadı); benzetim parametresi "
                          f"{ad} yazılmadı. Gerçek uçakta BAP_ORTAM=gercek kullanın.")


def on_kontrol(oku):
    """Gerçek uçakta arm öncesi denetim. `oku(ad)` → sayısal değer ya da None. Dönüş: sorun listesi (boşsa geçti)."""
    sorunlar = []
    for ad, tehlikeli, neden in GERCEK_ON_KONTROL:
        v = oku(ad)
        if v is None or (isinstance(v, float) and math.isnan(v)):
            sorunlar.append(f"{ad} okunamadı")
        elif tehlikeli(v):
            sorunlar.append(f"{ad} = {v:g}: {neden}")
    return sorunlar


def engel_dosyasi_oku(yol: str):
    """Saha engel dosyasını (JSON listesi) okur → ((ad, N, E, yükseklik, yarıçap), ...)."""
    try:
        with open(yol, encoding="utf-8") as f:
            veri = json.load(f)
    except (OSError, ValueError) as e:
        raise OrtamHatasi(f"engel dosyası okunamadı ({yol}): {e}") from None
    if not isinstance(veri, list):
        raise OrtamHatasi(f"engel dosyası bir JSON listesi olmalı ({yol})")
    out = []
    for i, g in enumerate(veri):
        try:
            e = (str(g["ad"]), float(g["kuzey_m"]), float(g["dogu_m"]), float(g["yukseklik_m"]), float(g["yaricap_m"]))
        except (KeyError, TypeError, ValueError):
            raise OrtamHatasi(f"engel dosyası {i}. öğe eksik/hatalı; alanlar: ad, kuzey_m, dogu_m, yukseklik_m, "
                              f"yaricap_m ({yol})") from None
        if not all(math.isfinite(x) for x in e[1:]) or e[3] < 0 or e[4] < 0:
            raise OrtamHatasi(f"engel dosyası {i}. öğe geçersiz sayı içeriyor ({yol})")
        out.append(e)
    return tuple(out)


def engeller(sim_engelleri):
    """Benzetimde verilen arena engelleri (dizi ya da onu döndüren çağrılabilir); gerçekte BAP_ENGEL_DOSYASI.
    Boş bir dosya ([]) "sahada engel yok" demektir ve bilerek yazılmalıdır."""
    if not gercek():
        return tuple(sim_engelleri() if callable(sim_engelleri) else sim_engelleri)
    yol = os.environ.get("BAP_ENGEL_DOSYASI", "").strip()
    if not yol:
        raise OrtamHatasi("gerçek kipte BAP_ENGEL_DOSYASI gerekli: sahadaki engellerin listesi (JSON). Benzetim "
                          "arenasının direk ve binaları gerçek sahada geçersizdir.")
    return engel_dosyasi_oku(yol)


def yalniz_sim(ne: str) -> None:
    """Yalnız benzetimde anlamı olan bir işlemden önce çağrılır; gerçek kipte OrtamHatasi."""
    if gercek():
        raise OrtamHatasi(f"{ne} yalnız benzetimde kullanılır (BAP_ORTAM=gercek)")


if __name__ == "__main__":
    print(kip_satiri())
