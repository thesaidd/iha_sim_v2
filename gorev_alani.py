#!/usr/bin/env python3
"""
gorev_alani.py — keşif görev tanımı (arama çemberi) okuma ve enlem/boylam ↔ yerel NED (2026-12-14, dal gorev-cember).

Keşife YALNIZCA arama çemberinin merkezi (enlem/boylam) ve yarıçapı verilir. Merkezin yerel NED karşılığı uçağın
KENDİ EKF referansıyla (vehicle_local_position ref_lat/ref_lon — PX4 map_projection, azimutal eşuzaklık, küresel
Dünya R = 6 371 000 m) hesaplanır: gerçek uçuşta da böyle olacak. bapp `bap_geo/geodesy.py` MapProjection ile birebir
(kuru testte karşılaştırılır).

Senaryo dosyası (senaryo.py üretir) iki bölümlüdür:
  "gorev":  {"lat", "lon", "yaricap_m", "merkez_ned", "ned_referansi"} → keşife verilen görev (merkez_ned ve
            ned_referansi {"lat", "lon"} yalnız kuru plan/karşılaştırma; uçuşta uçağın kendi EKF referansı kullanılır)
  "gercek": {...}                                         → marker GERÇEĞİ (değerlendirme için). KEŞİF ONU ASLA OKUMAZ.
`senaryo_gorev_oku` yalnız "gorev" bölümünü döndürür: öteki üst düzey anahtarlar ayrıştırma sırasında atılır (değerine
bakılmaz); dosyanın başka bir yeri sözdizimsel olarak bozuksa bile "gorev" nesnesi tek başına çözülür.

Saf Python (ROS'suz). Kuru test: alan_tarama_test.py (bölüm 9).
"""
import json
import math

EARTH_RADIUS_M = 6371000.0          # PX4 CONSTANTS_RADIUS_OF_EARTH
GOREV_ALANLARI = ("lat", "lon", "yaricap_m", "merkez_ned", "ned_referansi")


# ── PX4 map_projection (lib/geo) ────────────────────────────────────────────────────────────────────
def latlon_to_ne(lat, lon, ref_lat, ref_lon):
    """Enlem/boylam [°] → yerel (N, E) [m], referans (ref_lat, ref_lon) [°]. PX4 MapProjection::project."""
    rl, rlo = math.radians(ref_lat), math.radians(ref_lon)
    la, lo = math.radians(lat), math.radians(lon)
    rs, rc = math.sin(rl), math.cos(rl)
    sl, cl = math.sin(la), math.cos(la)
    cdl = math.cos(lo - rlo)
    c = math.acos(max(-1.0, min(1.0, rs * sl + rc * cl * cdl)))
    k = 1.0 if abs(c) < 1e-15 else c / math.sin(c)
    return k * (rc * sl - rs * cl * cdl) * EARTH_RADIUS_M, k * cl * math.sin(lo - rlo) * EARTH_RADIUS_M


def ne_to_latlon(n, e, ref_lat, ref_lon):
    """Yerel (N, E) [m] → enlem/boylam [°]. PX4 MapProjection::reproject."""
    rl, rlo = math.radians(ref_lat), math.radians(ref_lon)
    rs, rc = math.sin(rl), math.cos(rl)
    xr, yr = n / EARTH_RADIUS_M, e / EARTH_RADIUS_M
    c = math.hypot(xr, yr)
    if c == 0.0:
        return ref_lat, ref_lon
    sc, cc = math.sin(c), math.cos(c)
    lat = math.asin(cc * rs + xr * sc * rc / c)
    lon = rlo + math.atan2(yr * sc, c * rc * cc - xr * rs * sc)
    return math.degrees(lat), math.degrees(lon)


# ── Senaryo: yalnız "gorev" bölümü ──────────────────────────────────────────────────────────────────
class SenaryoHatasi(ValueError):
    pass


def _gorev_dogrula(g):
    if not isinstance(g, dict):
        raise SenaryoHatasi("'gorev' bölümü nesne değil")
    out = {}
    try:
        out["lat"], out["lon"] = float(g["lat"]), float(g["lon"])
    except (KeyError, TypeError, ValueError):
        raise SenaryoHatasi("'gorev' bölümünde geçerli lat/lon yok") from None
    if not (-90.0 <= out["lat"] <= 90.0 and -180.0 <= out["lon"] <= 180.0) or not all(map(math.isfinite, out.values())):
        raise SenaryoHatasi(f"'gorev' lat/lon aralık dışı ({out['lat']}, {out['lon']})")
    if g.get("yaricap_m") is not None:
        try:
            out["yaricap_m"] = float(g["yaricap_m"])
        except (TypeError, ValueError):
            raise SenaryoHatasi("'gorev' yaricap_m sayı değil") from None
        if not (out["yaricap_m"] > 0 and math.isfinite(out["yaricap_m"])):
            raise SenaryoHatasi(f"'gorev' yaricap_m geçersiz ({out['yaricap_m']})")
    m = g.get("merkez_ned")
    if m is not None:
        try:
            out["merkez_ned"] = (float(m[0]), float(m[1]))
        except (TypeError, ValueError, IndexError, KeyError):
            out["merkez_ned"] = None                         # yalnız karşılaştırma alanı: bozuksa yok sayılır
    r = g.get("ned_referansi")
    if r is not None:
        try:
            out["ned_referansi"] = (float(r["lat"]), float(r["lon"]))
        except (TypeError, ValueError, KeyError, IndexError):
            out["ned_referansi"] = None                      # yalnız kuru plan alanı: bozuksa yok sayılır
    return out


def senaryo_gorev_oku(yol):
    """Senaryo JSON'undan YALNIZ "gorev" bölümünü okur → {"lat", "lon", ["yaricap_m"], ["merkez_ned"]}.
    Üst düzeydeki öteki anahtarlar ("gercek" dahil) ayrıştırılırken atılır; dosya başka bir yerde bozuksa "gorev"
    nesnesi metinden tek başına çözülür. "gorev" yoksa / geçersizse SenaryoHatasi."""
    with open(yol, encoding="utf-8") as f:
        metin = f.read()
    gorev = _yok = object()

    def kanca(ciftler):                                      # her JSON nesnesi için; en son üst düzey nesne gelir
        return {k: v for k, v in ciftler}

    try:
        kok = json.loads(metin, object_pairs_hook=kanca)
        if isinstance(kok, dict) and "gorev" in kok:
            gorev = kok["gorev"]
        del kok                                              # "gercek" ve ötekiler hiçbir yere aktarılmaz
    except json.JSONDecodeError:
        dec = json.JSONDecoder()
        i = metin.find('"gorev"')
        while i >= 0 and gorev is _yok:
            j = metin.find(":", i + 7)
            if j >= 0 and not metin[i + 7:j].strip():
                k = j + 1
                while k < len(metin) and metin[k] in " \t\r\n":
                    k += 1
                try:
                    gorev, _ = dec.raw_decode(metin, k)
                except json.JSONDecodeError:
                    pass
            i = metin.find('"gorev"', i + 7)
    if gorev is _yok:
        raise SenaryoHatasi(f"{yol}: 'gorev' bölümü yok")
    return _gorev_dogrula(gorev)


def merkez_ned(gorev, ref_lat, ref_lon):
    """Görev çemberi merkezinin uçağın yerel NED'indeki karşılığı (PX4 map_projection, uçağın EKF referansı)."""
    return latlon_to_ne(gorev["lat"], gorev["lon"], ref_lat, ref_lon)


# ── Küçük geometri ──────────────────────────────────────────────────────────────────────────────────
def parca_uzakligi(q, a, b):
    """q noktasının a→b doğru parçasına yatay uzaklığı [m]."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / L2))
    return math.hypot(a[0] + t * dx - q[0], a[1] + t * dy - q[1])
