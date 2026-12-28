#!/usr/bin/env python3
"""
gnss_gezinme.py — gerçekçi modelin GNSS gezinmesi (Gauss-Markov) FİİLEN uygulanıyor mu?

Makale Tablo III: "GNSS gezinme, Gauss-Markov, σ = 0,7 m, τ = 300 s". gercekci_model.py bunu
SDF'e `dynamic_bias_stddev` / `dynamic_bias_correlation_time` olarak yazıyor. Kod incelemesi
(docs/makale_dogrulama_A.md A1) bu dalın hiç çalışmadığını söylüyor: gz-sensors'ta NavSatSensor
`Apply`'ı TEK argümanla çağırıyor → `_dt = 0` → `GaussianNoiseModel`'in dinamik bias dalı
`_dt > 0` koşuluna takılıyor. Bu betik iddiayı ÖLÇÜMLE sınar.

Yöntem: PX4 .ulg'den `vehicle_gps_position` (NavSat'ın PX4'e verdiği ham konum) ile
`vehicle_global_position_groundtruth` (Gazebo gerçeği) okunur, ikisi de yerel metreye çevrilir,
gerçek konum GPS zaman damgalarına enterpolasyonlanır ve fark zaman serisi çıkarılır.

AYIRT EDİCİ SINAMA: hata serisinden ortalama (sabit bias) çıkarılır ve kalan seri bir hareketli
ortalamayla (varsayılan 20 s) yumuşatılır.
  * Gezinme VARSA   : yumuşatılmış serinin std'si durağan gezinme değerine yakın olmalı (σ·√(τ/2)
                      mertebesinde, en azından 0,1 m'nin çok üstünde) ve otokorelasyon uzun kuyruklu.
  * Gezinme YOKSA   : yumuşatılmış std ≈ beyaz gürültünün N kat azalmışı (0,3 m, 20 s × ~10 Hz
                      → ~0,02 m), otokorelasyon bir örnekte düşer.
Ayrıca EKF (`vehicle_local_position`) − gerçek (`vehicle_local_position_groundtruth`) serisi de
raporlanır; bu, GNSS hatasının süzgeçten sonra araca ne kadar geçtiğini gösterir.

Kullanım: python3 analiz/gnss_gezinme.py --etiket gercekci --out docs/sonuclar/gnss <ulg> [<ulg> ...]
"""
import argparse
import json
import math
import os

import numpy as np
import pyulog

R_EARTH = 6371000.0


def seri(u, ad):
    for d in u.data_list:
        if d.name == ad:
            return d.data
    return None


def latlon_m(lat, lon, lat0, lon0):
    """Yerel teğet düzlem (kuzey, doğu) metre."""
    n = np.radians(lat - lat0) * R_EARTH
    e = np.radians(lon - lon0) * R_EARTH * math.cos(math.radians(lat0))
    return n, e


def coz(path, pencere_s):
    u = pyulog.ULog(path)
    gps, gt = seri(u, "vehicle_gps_position"), seri(u, "vehicle_global_position_groundtruth")
    if gps is None or gt is None:
        return None
    t_g = np.asarray(gps["timestamp"], float) * 1e-6
    lat_g = np.asarray(gps["latitude_deg" if "latitude_deg" in gps else "lat"], float)
    lon_g = np.asarray(gps["longitude_deg" if "longitude_deg" in gps else "lon"], float)
    alt_g = np.asarray(gps["altitude_msl_m" if "altitude_msl_m" in gps else "alt"], float)
    if lat_g.max() > 1000:                                    # tamsayı 1e-7 derece biçimi
        lat_g, lon_g, alt_g = lat_g * 1e-7, lon_g * 1e-7, alt_g * 1e-3
    t_t = np.asarray(gt["timestamp"], float) * 1e-6
    lat_t = np.asarray(gt["lat"], float)
    lon_t = np.asarray(gt["lon"], float)
    alt_t = np.asarray(gt["alt"], float)
    if lat_t.max() > 1000:
        lat_t, lon_t, alt_t = lat_t * 1e-7, lon_t * 1e-7, alt_t * 1e-3

    ok = (t_g >= t_t[0]) & (t_g <= t_t[-1]) & np.isfinite(lat_g)
    t_g, lat_g, lon_g, alt_g = t_g[ok], lat_g[ok], lon_g[ok], alt_g[ok]
    if len(t_g) < 50:
        return None
    lat_i = np.interp(t_g, t_t, lat_t)
    lon_i = np.interp(t_g, t_t, lon_t)
    alt_i = np.interp(t_g, t_t, alt_t)
    lat0, lon0 = float(lat_t[0]), float(lon_t[0])
    n_g, e_g = latlon_m(lat_g, lon_g, lat0, lon0)
    n_i, e_i = latlon_m(lat_i, lon_i, lat0, lon0)
    dn, de, dd = n_g - n_i, e_g - e_i, -(alt_g - alt_i)

    hz = len(t_g) / max(t_g[-1] - t_g[0], 1e-9)
    k = max(int(round(pencere_s * hz)), 1)
    ker = np.ones(k) / k

    def yumusat(x):
        return np.convolve(x - x.mean(), ker, mode="valid")

    def ac1(x):                                               # bir örnek gecikmeli otokorelasyon
        y = x - x.mean()
        return float(np.dot(y[:-1], y[1:]) / max(np.dot(y, y), 1e-12))

    out = {"dosya": os.path.basename(path), "sure_s": float(t_g[-1] - t_g[0]), "n": int(len(t_g)),
           "gps_hz": float(hz), "pencere_s": pencere_s, "pencere_ornek": k}
    for ad, x in (("kuzey", dn), ("dogu", de), ("dusey", dd)):
        s = yumusat(x)
        out[ad] = {"ortalama_m": float(x.mean()), "std_m": float(x.std()),
                   "yumusatilmis_std_m": float(s.std()) if s.size else float("nan"),
                   "yumusatilmis_tepe_m": float(np.abs(s).max()) if s.size else float("nan"),
                   "ac1": ac1(x)}
    out["yatay_bias_m"] = float(math.hypot(dn.mean(), de.mean()))
    out["yatay_yumusatilmis_std_m"] = float(np.hypot(yumusat(dn), yumusat(de)).std())

    lp, lt = seri(u, "vehicle_local_position"), seri(u, "vehicle_local_position_groundtruth")
    if lp is not None and lt is not None:
        tp = np.asarray(lp["timestamp"], float) * 1e-6
        tt = np.asarray(lt["timestamp"], float) * 1e-6
        m = (tp >= tt[0]) & (tp <= tt[-1])
        ex = np.asarray(lp["x"], float)[m] - np.interp(tp[m], tt, np.asarray(lt["x"], float))
        ey = np.asarray(lp["y"], float)[m] - np.interp(tp[m], tt, np.asarray(lt["y"], float))
        h = np.hypot(ex, ey)
        out["ekf"] = {"yatay_medyan_m": float(np.median(h)), "yatay_ortalama_m": float(h.mean()),
                      "kuzey_ortalama_m": float(ex.mean()), "dogu_ortalama_m": float(ey.mean()), "n": int(h.size)}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ulg", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--etiket", default="")
    ap.add_argument("--pencere-s", type=float, default=20.0)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    R = []
    for p in a.ulg:
        try:
            r = coz(p, a.pencere_s)
        except Exception as exc:                              # noqa: BLE001
            print(f"  {p}: ATLANDI ({type(exc).__name__}: {exc})")
            continue
        if r is None:
            print(f"  {p}: yeterli GPS/gerçek veri yok")
            continue
        R.append(r)
        print(f"  {p}: {r['n']} örnek, {r['sure_s']:.0f} s, {r['gps_hz']:.1f} Hz")
    if not R:
        raise SystemExit("okunabilir kayıt yok")
    json.dump({"etiket": a.etiket, "kayitlar": R}, open(os.path.join(a.out, f"gnss_{a.etiket or 'x'}.json"), "w"),
              indent=1, ensure_ascii=False)

    L = [f"# GNSS hata serisi — {a.etiket}", "",
         f"Üreten: `analiz/gnss_gezinme.py` (pencere {a.pencere_s:.0f} s). Ölçülen büyüklük:",
         "`vehicle_gps_position` (NavSat'ın PX4'e verdiği konum) − `vehicle_global_position_groundtruth`.", "",
         "| Kayıt | süre [s] | yatay sabit bias [m] | kuzey σ [m] | doğu σ [m] | **yumuşatılmış yatay σ [m]** | yumuşatılmış tepe K/D [m] | EKF yatay medyan [m] |",
         "|---|---|---|---|---|---|---|---|"]
    for r in R:
        ekf = f"{r['ekf']['yatay_medyan_m']:.2f}" if "ekf" in r else "—"
        L.append(f"| {r['dosya']} | {r['sure_s']:.0f} | {r['yatay_bias_m']:.2f} | {r['kuzey']['std_m']:.2f} | "
                 f"{r['dogu']['std_m']:.2f} | **{r['yatay_yumusatilmis_std_m']:.3f}** | "
                 f"{r['kuzey']['yumusatilmis_tepe_m']:.3f} / {r['dogu']['yumusatilmis_tepe_m']:.3f} | {ekf} |")
    L += ["", "**Okuma kılavuzu.** Yumuşatılmış σ sütunu ayırt edicidir: ortalama (sabit bias) çıkarıldıktan",
          f"sonra kalan serinin {a.pencere_s:.0f} s'lik hareketli ortalamasının standart sapması.",
          "σ = 0,7 m, τ = 300 s'lik bir Gauss-Markov gezinmesi çalışıyor olsaydı bu sütun 0,1 m'nin çok",
          "üstünde (durağan değer σ·√(τ/2) mertebesinde) olurdu. Yalnız beyaz gürültü varsa, σ_beyaz'ın",
          "pencere örnek sayısının kareköküne bölümü kadar (0,1 m'nin çok altında) kalır."]
    open(os.path.join(a.out, f"gnss_{a.etiket or 'x'}.md"), "w").write("\n".join(L) + "\n")
    print()
    print("\n".join(L))


if __name__ == "__main__":
    main()
