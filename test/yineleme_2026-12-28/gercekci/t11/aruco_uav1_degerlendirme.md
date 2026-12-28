# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t11/aruco_log_uav1

- Gerçek hedef: ENU (-384.5644, 300.5132) → (47.4006739, 8.5410692); geolocator NED (99.76, 562.92, -2.76); EKF origin 47.3997770, 8.5335899, -2.71 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t11/senaryo.json (yaw -27.3°); gz→NED dönüşümü wgs84
- Kare: 3446 işlenen, 2493 beklenen (marker tam görüntüde), 15 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +60 ms (medyan fark 0.77 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2461 | 0 | 0.0 % |
| 25–30 | 21 | 7 | 0 | 0.0 % |
| 30–35 | 19 | 3 | 0 | 0.0 % |
| 35–40 | 18 | 4 | 0 | 0.0 % |
| 40–50 | 17 | 3 | 0 | 0.0 % |
| 50–80 | 15 | 9 | 9 | 100.0 % |
| 80–1e+09 | 13 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.73, %95 2.20, en çok 2.24 (n=15)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 5.49, %95 6.55, en çok 6.63 (n=15)
- PnP GERÇEK pozla: medyan 0.65, %95 1.26, en çok 1.30 (n=15)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.36, %95 21.00, en çok 21.08 (n=15)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.13, %95 1.13, en çok 1.13 (n=15) m
- düşey (D): medyan 2.53, %95 2.55, en çok 2.55 (n=15) m
- |roll|: medyan 0.36, %95 0.37, en çok 0.37 (n=15)°
- |pitch|: medyan 0.47, %95 0.48, en çok 0.48 (n=15)°
- |yaw|: medyan 0.14, %95 0.16, en çok 0.16 (n=15)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 1.97 | 5.50 | 0.36 |
| 60 | 15 | 1.74 | 4.29 | 0.41 |
| 119 | 15 | 1.74 | 4.29 | 0.41 |
| 178 | 15 | 1.74 | 4.29 | 0.41 |
| 236 | 15 | 1.74 | 4.29 | 0.41 |

- Son rapor hatası: **1.74 m** (σ95 4.29 m, 15 gözlem); raporların %100'inde hata ≤ σ95
