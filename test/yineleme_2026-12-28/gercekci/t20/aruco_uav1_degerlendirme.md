# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t20/aruco_log_uav1

- Gerçek hedef: ENU (-444.5552, 324.7025) → (47.4008915, 8.5402744); geolocator NED (124.06, 503.83, 0.47); EKF origin 47.3997760, 8.5335803, 0.52 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t20/senaryo.json (yaw -84.1°); gz→NED dönüşümü wgs84
- Kare: 4134 işlenen, 2799 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +50 ms (medyan fark 0.45 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2745 | 0 | 0.0 % |
| 25–30 | 22 | 12 | 0 | 0.0 % |
| 30–35 | 21 | 9 | 0 | 0.0 % |
| 35–40 | 19 | 4 | 0 | 0.0 % |
| 40–50 | 18 | 8 | 2 | 25.0 % |
| 50–80 | 16 | 14 | 14 | 100.0 % |
| 80–1e+09 | 14 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.11, %95 1.81, en çok 2.03 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.75, %95 2.57, en çok 2.67 (n=23)
- PnP GERÇEK pozla: medyan 0.83, %95 1.70, en çok 1.90 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.61, %95 20.35, en çok 20.66 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.75, %95 0.76, en çok 0.76 (n=23) m
- düşey (D): medyan 0.16, %95 0.17, en çok 0.17 (n=23) m
- |roll|: medyan 0.26, %95 0.28, en çok 0.28 (n=23)°
- |pitch|: medyan 0.30, %95 0.34, en çok 0.34 (n=23)°
- |yaw|: medyan 1.60, %95 1.66, en çok 1.66 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 1.68 | 4.91 | 0.34 |
| 55 | 23 | 1.11 | 4.37 | 0.25 |
| 109 | 23 | 1.11 | 4.37 | 0.25 |
| 163 | 23 | 1.11 | 4.37 | 0.25 |
| 216 | 23 | 1.11 | 4.37 | 0.25 |

- Son rapor hatası: **1.11 m** (σ95 4.37 m, 23 gözlem); raporların %100'inde hata ≤ σ95
