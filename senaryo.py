#!/usr/bin/env python3
"""
senaryo.py — tohumlu görev senaryosu: arama çemberi (keşife verilen) + çember içinde rastgele ArUco (yalnız değerlendirme).

Görev (2026-12, dal gorev-cember): keşif (uav0, Tulpar) kalkar, ~500 m ötedeki R = 100 m arama çemberine gider; ona
YALNIZ çemberin merkezi (enlem/boylam) ve yarıçapı verilir. Marker çember içinde tohumlu rastgele konum + yaw.

Çıktı JSON bölümleri:
  "gorev"  — keşife verilen bilgi: {"lat", "lon"} (çember merkezi), "yaricap_m" (+ kolaylık: merkez_ned,
             ned_referansi). Okuyucu: gorev_alani.senaryo_gorev_oku (yalnız bu bölüm).
             Tohumdan BAĞIMSIZDIR (aynı çember parametreleriyle her tohumda bayt bayt aynı) → gerçek konum sızamaz.
  "gercek" — YALNIZ değerlendirme/görselleştirme: marker NED/ENU, enlem/boylam, yaw, köşeler, id, boyut, tohum.
             Keşif/kamikaze (uçuş/karar) kodu bu bölümü OKUMAZ.
  "dunya"  — dünya üreticisi (gz_worlds/make_iha_arena.py --senaryo) için: dünya orijini, çember merkezinin gz ENU'su.
  "duzen"  — sabit görev düzeni (keşif kalkış, kamikaze üssü/pist) ve "denetim" — engel/rota mesafeleri.

Çerçeveler (üçü de tutarlı; testi senaryo_test.py):
  - NED [m]: PX4 yerel çerçevesi, referans = uav0 home = dünya orijini (uav0 ENU (0, 0)'da doğar; PX4 EKF origin'i
    oradaki NavSat okuması). enlem/boylam ↔ NED = PX4 map_projection (bap_geo.geodesy, küre R = 6 371 000 m).
    Örnekleme bu çerçevede yapılır (merkez_ned tam verilen değer).
  - enlem/boylam: NED'den PX4 map_projection ile (keşif aynı dönüşümle aynı NED'i bulur; gidiş-dönüş < 1 mm).
  - gz ENU [m] (x Doğu, y Kuzey): Gazebo dünyası. gz NavSat enlem/boylamı WGS84 teğet düzlemden üretir
    (gz-math SphericalCoordinates LOCAL2; 2026-12-14'te gerçek NavSat sensörüyle doğrulandı). PX4 küresi ile WGS84
    arasındaki ölçek farkı doğuda %0,29 → ENU metresi ≠ NED metresi: (N 360, E −360) noktası gz'de ≈ (x −361,06,
    y 359,95). Marker ve halka bu yüzden enlem/boylamdan WGS84 ile ENU'ya çevrilerek yerleştirilir: uçaktaki
    NavSat/PX4 zinciri marker'ı tam "gercek.ned"de görür. Eski değerlendiricilerin "ENU metre = NED metre" varsayımı
    bu mesafede ~1 m hata verir (bkz. gz_enu_ned).

Kullanım:
  python3 senaryo.py --tohum 7 --out senaryo.json
  python3 senaryo.py --tohum 7 --cember-n 360 --cember-e -360 --yaricap 100 --kenar-payi 5 --out s.json
  python3 senaryo.py --goster senaryo.json             # özet + denetim
Ardından: python3 gz_worlds/make_iha_arena.py --senaryo senaryo.json --out <dünya.sdf>  (ya da SENARYO=… launch_all.sh)
"""
import argparse
import json
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "gz_worlds"))
sys.path.insert(0, os.path.expanduser(os.environ.get("BAPP", "~/bapp")))
from bap_geo.geodesy import MapProjection  # noqa: E402

SEMA = "bap-senaryo/1"
DUNYA_VARSAYILAN = os.path.join(HERE, "gz_worlds/iha_arena_aruco.sdf")   # tüm arena dünyaları aynı orijini paylaşır

# Varsayılan arama çemberi (uav0 home'a göre PX4 NED). Gerekçe (ayrıntı denetim(): sayılar --goster ile):
#   - orijinden 509 m, kerteriz 315° = K (0°) ve B (270°) direklerinin tam açıortayı → keşif rotası iki 140 m'lik
#     direğe de 99 m yanal (öneri (450, −300)'de K'ya 78 m), en yakın engel kule 318 m (çember kenarından 218 m);
#   - kamikaze üssü (200, −950)'e 611 m; iki rota yalnız merkezde buluşur (aralarında 120°), çember dışında kesişmez;
#     orijin (keşif dönüş/iniş) kamikaze rotasından 509 m uzakta (rota orijine en yakın noktası = merkez);
#   - kalkış koridorları (keşif: doğu, 0<E<300 |N|<40; kamikaze: üsten 90° doğu, 400 m) ve keşif Hold'u (r 80 m)
#     çemberle çakışmaz.
CEMBER_NED = (360.0, -360.0)
YARICAP = 100.0
KENAR_PAYI = 5.0                 # marker merkezi çember kenarından en az bu kadar içeride [m]
MARKER_ID = 0
MARKER_BOYUT = 2.0               # ArUco siyah dış kenar [m] (bapp marker_length)
KENAR_MODUL = 1                  # beyaz boşluk [modül] (make_aruco_hedef.py varsayılanı; doku aruco_hedef.png)
MARKER_Z = 0.05                  # gz ENU z [m]: ızgara (≤ 0,022) ve halka (≤ 0,045) üstünde, z-fighting yok
KESIF_KALKIS_NED = (0.0, 0.0)
KAMIKAZE_US_NED = (200.0, -950.0)  # gorev.sh UAV1_POSE "-950,200" (gz ENU) — PX4 NED ≈ (200,03, −947,21), bkz. gz_enu_ned
KAMIKAZE_PIST_DEG = 90.0
KESIF_HOLD_R = 80.0
KORIDOR_BOY, KORIDOR_YARI = 300.0, 40.0     # keşif kalkış koridoru (lora_tarama_zincir_test: 0<E<300, |N|<40)
US_KORIDOR_BOY = 400.0

# --- WGS84 teğet düzlem (gz-math SphericalCoordinates LOCAL2 ile aynı; gz NavSat bununla enlem/boylam üretir) ---
WGS84_A = 6378137.0
WGS84_F = 1.0 / 298.257223563
WGS84_E2 = WGS84_F * (2.0 - WGS84_F)


def _ecef(lat_deg, lon_deg, h):
    la, lo = math.radians(lat_deg), math.radians(lon_deg)
    n = WGS84_A / math.sqrt(1.0 - WGS84_E2 * math.sin(la) ** 2)
    return ((n + h) * math.cos(la) * math.cos(lo), (n + h) * math.cos(la) * math.sin(lo),
            (n * (1.0 - WGS84_E2) + h) * math.sin(la))


def _geodetic(x, y, z):
    lo = math.atan2(y, x)
    p = math.hypot(x, y)
    la = math.atan2(z, p * (1.0 - WGS84_E2))
    h = 0.0
    for _ in range(8):
        n = WGS84_A / math.sqrt(1.0 - WGS84_E2 * math.sin(la) ** 2)
        h = p / math.cos(la) - n
        la = math.atan2(z, p * (1.0 - WGS84_E2 * n / (n + h)))
    return math.degrees(la), math.degrees(lo), h


def enu_latlon(x_e, y_n, z_u, orijin):
    """gz dünya ENU [m] → (enlem, boylam, yükseklik) — gz NavSat'ın o noktada vereceği değer."""
    lat0, lon0, h0 = orijin
    la, lo = math.radians(lat0), math.radians(lon0)
    x0, y0, z0 = _ecef(lat0, lon0, h0)
    sl, cl, sp, cp = math.sin(lo), math.cos(lo), math.sin(la), math.cos(la)
    dx = -sl * x_e - sp * cl * y_n + cp * cl * z_u
    dy = cl * x_e - sp * sl * y_n + cp * sl * z_u
    dz = cp * y_n + sp * z_u
    return _geodetic(x0 + dx, y0 + dy, z0 + dz)


def latlon_enu(lat, lon, h, orijin):
    """(enlem, boylam, yükseklik) → gz dünya ENU [m] (enu_latlon'un tersi)."""
    lat0, lon0, h0 = orijin
    la, lo = math.radians(lat0), math.radians(lon0)
    x0, y0, z0 = _ecef(lat0, lon0, h0)
    x, y, z = _ecef(lat, lon, h)
    dx, dy, dz = x - x0, y - y0, z - z0
    sl, cl, sp, cp = math.sin(lo), math.cos(lo), math.sin(la), math.cos(la)
    return (-sl * dx + cl * dy, -sp * cl * dx - sp * sl * dy + cp * dz, cp * cl * dx + cp * sl * dy + sp * dz)


def gz_enu_ned(x_e, y_n, orijin):
    """gz ENU noktasının PX4 NED'i (referans = dünya orijini): NavSat enlem/boylamı → PX4 map_projection."""
    lat, lon, _ = enu_latlon(x_e, y_n, 0.0, orijin)
    return MapProjection(orijin[0], orijin[1]).project(lat, lon)


def dunya_orijini(sdf):
    """(enlem, boylam, yükseklik) — SDF spherical_coordinates (aruco_degerlendir.dunya_orijini ile aynı)."""
    t = open(sdf, encoding="utf-8").read()
    m = re.search(r"<spherical_coordinates>(.*?)</spherical_coordinates>", t, re.S)
    lat = float(re.search(r"<latitude_deg>([^<]+)", m.group(1)).group(1))
    lon = float(re.search(r"<longitude_deg>([^<]+)", m.group(1)).group(1))
    el = re.search(r"<elevation>([^<]+)", m.group(1))
    return lat, lon, float(el.group(1)) if el else 0.0


def levha_kenari(boyut_m, kenar_modul=KENAR_MODUL):
    """Beyaz boşluk dahil levha kenarı [m] (make_aruco_hedef.levha_kenari ile aynı: 6 modül marker)."""
    return boyut_m * (6 + 2 * kenar_modul) / 6.0


def kose_ned(n, e, yaw_deg, boyut):
    """ArUco köşeleri (0 sol-üst, 1 sağ-üst, 2 sağ-alt, 3 sol-alt; siyah dış kenar) NED.
    yaw_deg: dokunun ÜST kenarının kerterizi (Kuzeyden saat yönü); 0 → köşe 0 kuzeybatı (make_aruco_hedef)."""
    h = boyut / 2.0
    c, s = math.cos(math.radians(yaw_deg)), math.sin(math.radians(yaw_deg))
    return [[round(n + dn * c - de * s, 4), round(e + dn * s + de * c, 4)]
            for dn, de in ((h, -h), (h, h), (-h, h), (-h, -h))]


def marker_ornekle(tohum, yaricap, kenar_payi):
    """(dn, de, yaw_deg, r, aci_deg): çember merkezine göre, r ≤ yaricap − kenar_payi diskinde düzgün alan dağılımı."""
    rng = random.Random(tohum)            # Mersenne Twister: random() dizisi Python sürümleri arasında kararlı
    u, v, w = rng.random(), rng.random(), rng.random()
    r = (yaricap - kenar_payi) * math.sqrt(u)
    a = 2.0 * math.pi * v
    return r * math.cos(a), r * math.sin(a), 360.0 * w, r, math.degrees(a)


# --- engel / rota denetimi -------------------------------------------------------------------------------------
def engeller():
    """(ad, N, E, yükseklik, yarıçap) — make_iha_arena.py'den (dünyanın kaynağı). lora_yaklasma.ARENA_ENGELLER_UAV0 ile aynı."""
    import make_iha_arena as mia
    out = []
    for ad, ang in mia.PYLONS.items():
        out.append((f"direk_{ad}", mia.PYLON_DIST * math.sin(math.radians(ang)),
                    mia.PYLON_DIST * math.cos(math.radians(ang)), mia.PYLON_HEIGHT, 2.2))
    for ad, x, y, sx, sy, h, _ in mia.BUILDINGS:
        out.append((ad, y, x, h, 0.5 * math.hypot(sx, sy)))
    return out


def _nokta_parca(p, a, b):
    ax, ay = b[0] - a[0], b[1] - a[1]
    L2 = ax * ax + ay * ay
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / L2))
    return math.hypot(p[0] - a[0] - t * ax, p[1] - a[1] - t * ay)


def _parca_kesisir(a, b, c, d):
    def cr(o, p, q):
        return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])
    return cr(a, b, c) * cr(a, b, d) < 0 and cr(c, d, a) * cr(c, d, b) < 0


def _kenara(dis, merkez, R):
    """dis → merkez doğrusunun çember kenarındaki noktası."""
    d = math.dist(dis, merkez)
    return (merkez[0] + (dis[0] - merkez[0]) * R / d, merkez[1] + (dis[1] - merkez[1]) * R / d)


def denetim(merkez, R, kesif=KESIF_KALKIS_NED, us=KAMIKAZE_US_NED, pist_deg=KAMIKAZE_PIST_DEG):
    """Çember/rota/engel mesafeleri (m) ve sert ihlaller. Rota = düz çizgi (gerçek yol planlayıcıya bağlı)."""
    E = engeller()
    out = {"merkez_orijin_m": round(math.dist(merkez, kesif), 1), "merkez_us_m": round(math.dist(merkez, us), 1)}
    en = min(E, key=lambda o: math.dist(merkez, o[1:3]) - o[4])
    out["en_yakin_engel"] = {"ad": en[0], "merkeze_m": round(math.dist(merkez, en[1:3]), 1),
                             "cember_kenarina_m": round(math.dist(merkez, en[1:3]) - en[4] - R, 1)}
    k1, k2 = _kenara(kesif, merkez, R), _kenara(us, merkez, R)
    direkler = [o for o in E if o[0].startswith("direk")]
    out["kesif_rotasi_direk_yanal_m"] = {o[0]: round(_nokta_parca(o[1:3], kesif, merkez), 1) for o in direkler}
    out["kamikaze_rotasi_engel_yanal_min_m"] = round(min(_nokta_parca(o[1:3], us, merkez) - o[4] for o in E), 1)
    v1 = (kesif[0] - merkez[0], kesif[1] - merkez[1])
    v2 = (us[0] - merkez[0], us[1] - merkez[1])
    out["rotalar_arasi_aci_deg"] = round(math.degrees(math.acos(
        (v1[0] * v2[0] + v1[1] * v2[1]) / (math.hypot(*v1) * math.hypot(*v2)))), 1)
    out["rotalar_cember_disinda_kesisir"] = _parca_kesisir(kesif, k1, us, k2)
    out["orijin_kamikaze_rotasina_m"] = round(_nokta_parca(kesif, us, merkez), 1)
    # kalkış koridorları (dikdörtgen; merkezden en yakın noktası)
    def koridor_mesafe(bas, yon_deg, boy):
        d = (math.cos(math.radians(yon_deg)), math.sin(math.radians(yon_deg)))
        son = (bas[0] + boy * d[0], bas[1] + boy * d[1])
        return round(_nokta_parca(merkez, bas, son) - KORIDOR_YARI - R, 1)
    out["kesif_koridoru_cembere_m"] = koridor_mesafe(kesif, 90.0, KORIDOR_BOY)
    out["kamikaze_koridoru_cembere_m"] = koridor_mesafe(us, pist_deg, US_KORIDOR_BOY)
    out["kesif_hold_cembere_m"] = round(math.dist(merkez, kesif) - KESIF_HOLD_R - R, 1)
    ihlal = []
    if out["en_yakin_engel"]["cember_kenarina_m"] <= 0:
        ihlal.append(f"engel {en[0]} çember içinde")
    if min(out["kesif_rotasi_direk_yanal_m"].values()) < 50:
        ihlal.append("keşif rotası bir direğe < 50 m")
    if out["kamikaze_rotasi_engel_yanal_min_m"] < 50:
        ihlal.append("kamikaze rotası bir engele < 50 m")
    if out["rotalar_cember_disinda_kesisir"]:
        ihlal.append("rotalar çember dışında kesişiyor")
    if out["orijin_kamikaze_rotasina_m"] < 150:
        ihlal.append("orijin (keşif iniş) kamikaze rotasına < 150 m")
    for k in ("kesif_koridoru_cembere_m", "kamikaze_koridoru_cembere_m", "kesif_hold_cembere_m"):
        if out[k] <= 0:
            ihlal.append(f"{k} ≤ 0")
    out["ihlaller"] = ihlal
    return out


# --- üretim ----------------------------------------------------------------------------------------------------
def uret(tohum, cember_n=CEMBER_NED[0], cember_e=CEMBER_NED[1], yaricap=YARICAP, kenar_payi=KENAR_PAYI,
         marker_id=MARKER_ID, marker_boyut=MARKER_BOYUT, dunya=DUNYA_VARSAYILAN):
    levha = levha_kenari(marker_boyut)
    yari_kosegen = levha / math.sqrt(2.0)
    if kenar_payi < yari_kosegen:
        raise ValueError(f"kenar payı {kenar_payi} m < levha yarı köşegeni {yari_kosegen:.3f} m (levha çember dışına taşabilir)")
    if not 0 < kenar_payi < yaricap:
        raise ValueError("0 < kenar payı < yarıçap olmalı")
    orijin = dunya_orijini(dunya)
    mp = MapProjection(orijin[0], orijin[1])
    c_lat, c_lon = mp.reproject(cember_n, cember_e)
    c_enu = latlon_enu(c_lat, c_lon, 0.0, orijin)
    dn, de, yaw, r, aci = marker_ornekle(tohum, yaricap, kenar_payi)
    m_n, m_e = cember_n + dn, cember_e + de
    m_lat, m_lon = mp.reproject(m_n, m_e)
    m_enu = latlon_enu(m_lat, m_lon, 0.0, orijin)
    yaw_wrap = (yaw + 180.0) % 360.0 - 180.0
    return {
        "sema": SEMA,
        "gorev": {
            "_not": "Keşife verilen TEK bilgi: arama çemberi (merkez enlem/boylam + yarıçap). Tohumdan bağımsızdır.",
            "lat": round(c_lat, 10), "lon": round(c_lon, 10),
            "yaricap_m": yaricap,
            "merkez_ned": [round(cember_n, 4), round(cember_e, 4)],
            "ned_referansi": {"lat": orijin[0], "lon": orijin[1], "alt_m": orijin[2],
                              "not": "uav0 home = dünya orijini (uav0 gz ENU (0, 0)'da doğar); enlem/boylam ↔ NED: "
                                     "PX4 map_projection (bap_geo.geodesy)"},
        },
        "gercek": {
            "_not": "YALNIZ değerlendirme/görselleştirme. Keşif/kamikaze (uçuş/karar) kodu bu bölümü OKUMAZ.",
            "tohum": tohum,
            "id": marker_id, "sozluk": "DICT_4X4_50",
            "boyut_m": marker_boyut, "levha_m": round(levha, 4), "kenar_modul": KENAR_MODUL,
            "lat": round(m_lat, 10), "lon": round(m_lon, 10),
            "ned": [round(m_n, 4), round(m_e, 4)],
            "enu_gz": [round(m_enu[0], 4), round(m_enu[1], 4), MARKER_Z],
            "yaw_ned_deg": round(yaw_wrap, 4),
            "yaw_gz_rad": round(math.radians(-yaw_wrap), 6),
            "kose_ned": kose_ned(m_n, m_e, yaw_wrap, marker_boyut),
            "merkeze_r_m": round(r, 4), "merkeze_aci_deg": round(aci, 4),
            "kenar_payi_m": kenar_payi,
            "yaw_not": "yaw_ned_deg = dokunun üst kenarının kerterizi (Kuzeyden saat yönü); gz pozu yaw = −yaw_ned "
                       "(ENU, saat tersi). Köşe 0 = sol-üst (yaw 0'da kuzeybatı).",
        },
        "dunya": {
            "orijin": {"lat": orijin[0], "lon": orijin[1], "alt_m": orijin[2]},
            "kaynak_sdf": os.path.relpath(dunya, HERE),
            "cember_enu_gz": [round(c_enu[0], 4), round(c_enu[1], 4)],
            "not": "gz ENU = enlem/boylamdan WGS84 teğet düzlem (gz NavSat ile aynı); PX4 NED ile ölçek farkı doğuda %0,29",
        },
        "duzen": {
            "kesif_kalkis_ned": list(KESIF_KALKIS_NED),
            "kamikaze_us_ned": list(KAMIKAZE_US_NED), "kamikaze_pist_deg": KAMIKAZE_PIST_DEG,
        },
        "denetim": denetim((cember_n, cember_e), yaricap),
    }


def oku(yol):
    """Senaryo JSON'unu oku ve şemayı denetle."""
    s = json.load(open(yol, encoding="utf-8"))
    if s.get("sema") != SEMA:
        raise SystemExit(f"{yol}: beklenmeyen şema {s.get('sema')!r} (beklenen {SEMA})")
    return s


def ozet(s):
    g, r, d = s["gorev"], s["gercek"], s["denetim"]
    return "\n".join([
        f"görev: merkez ({g['lat']:.8f}, {g['lon']:.8f}) = NED {tuple(g['merkez_ned'])}, "
        f"R {g['yaricap_m']:g} m; gz ENU merkez {tuple(s['dunya']['cember_enu_gz'])}",
        f"gerçek (tohum {r['tohum']}): NED {tuple(r['ned'])}, gz ENU {tuple(r['enu_gz'])}, yaw {r['yaw_ned_deg']:.1f}°, "
        f"merkeze {r['merkeze_r_m']:.1f} m, id {r['id']}, {r['boyut_m']:g} m",
        f"denetim: orijin {d['merkez_orijin_m']} m, üs {d['merkez_us_m']} m, en yakın engel {d['en_yakin_engel']['ad']} "
        f"(kenardan {d['en_yakin_engel']['cember_kenarina_m']} m), keşif rotası–direk {d['kesif_rotasi_direk_yanal_m']}, "
        f"kamikaze rotası–engel ≥ {d['kamikaze_rotasi_engel_yanal_min_m']} m, rotalar arası {d['rotalar_arasi_aci_deg']}°, "
        f"orijin–kamikaze rotası {d['orijin_kamikaze_rotasina_m']} m, koridorlar keşif {d['kesif_koridoru_cembere_m']} / "
        f"kamikaze {d['kamikaze_koridoru_cembere_m']} m, keşif Hold {d['kesif_hold_cembere_m']} m",
        "İHLAL: " + "; ".join(d["ihlaller"]) if d["ihlaller"] else "ihlal yok"])


def yaz(s, yol):
    with open(yol, "w", encoding="utf-8") as fh:
        json.dump(s, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tohum", type=int, help="rastgele tohum (marker konumu + yaw)")
    ap.add_argument("--cember-n", type=float, default=CEMBER_NED[0], help="çember merkezi, uav0 home NED kuzey [m]")
    ap.add_argument("--cember-e", type=float, default=CEMBER_NED[1], help="çember merkezi, uav0 home NED doğu [m]")
    ap.add_argument("--yaricap", type=float, default=YARICAP)
    ap.add_argument("--kenar-payi", type=float, default=KENAR_PAYI,
                    help=f"marker merkezi kenardan en az [m] (≥ levha yarı köşegeni {levha_kenari(MARKER_BOYUT) / math.sqrt(2):.3f})")
    ap.add_argument("--marker-id", type=int, default=MARKER_ID)
    ap.add_argument("--marker-boyut", type=float, default=MARKER_BOYUT)
    ap.add_argument("--dunya", default=DUNYA_VARSAYILAN, help="orijin (spherical_coordinates) okunacak SDF")
    ap.add_argument("--zorla", action="store_true", help="denetim ihlallerinde de yaz")
    ap.add_argument("--out", help="çıktı JSON")
    ap.add_argument("--goster", metavar="JSON", help="var olan senaryonun özetini yaz ve çık")
    a = ap.parse_args()
    if a.goster:
        print(ozet(oku(a.goster)))
        return
    if a.tohum is None or not a.out:
        ap.error("--tohum ve --out gerekli (ya da --goster)")
    try:
        s = uret(a.tohum, a.cember_n, a.cember_e, a.yaricap, a.kenar_payi, a.marker_id, a.marker_boyut, a.dunya)
    except ValueError as e:
        raise SystemExit(f"HATA: {e}")
    print(ozet(s))
    if s["denetim"]["ihlaller"] and not a.zorla:
        raise SystemExit("HATA: denetim ihlali (yazılmadı; --zorla ile yazılır)")
    yaz(s, a.out)
    print(f"yazıldı: {a.out}")


if __name__ == "__main__":
    main()
