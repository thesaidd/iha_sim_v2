# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t12/aruco_log_uav1

- Gerçek hedef: ENU (-415.9125, 324.0125) → (47.4008853, 8.5406539); geolocator NED (125.36, 533.00, 1.14); EKF origin 47.3997581, 8.5335721, 1.19 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t12/senaryo.json (yaw -120.1°); gz→NED dönüşümü wgs84
- Kare: 4006 işlenen, 2740 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -70 ms (medyan fark 0.72 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2692 | 0 | 0.0 % |
| 25–30 | 21 | 10 | 0 | 0.0 % |
| 30–35 | 19 | 5 | 0 | 0.0 % |
| 35–40 | 18 | 5 | 0 | 0.0 % |
| 40–50 | 17 | 8 | 3 | 37.5 % |
| 50–80 | 15 | 11 | 11 | 100.0 % |
| 80–1e+09 | 13 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.87, %95 1.13, en çok 1.16 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.15, %95 4.41, en çok 4.51 (n=23)
- PnP GERÇEK pozla: medyan 0.61, %95 1.69, en çok 2.22 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.96, %95 20.82, en çok 20.93 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.13, %95 1.14, en çok 1.14 (n=23) m
- düşey (D): medyan 0.92, %95 0.95, en çok 0.95 (n=23) m
- |roll|: medyan 0.33, %95 0.34, en çok 0.34 (n=23)°
- |pitch|: medyan 0.50, %95 0.50, en çok 0.50 (n=23)°
- |yaw|: medyan 0.09, %95 0.11, en çok 0.12 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.65 | 5.25 | 0.12 |
| 55 | 23 | 0.71 | 4.30 | 0.16 |
| 109 | 23 | 0.71 | 4.30 | 0.16 |
| 163 | 23 | 0.71 | 4.30 | 0.16 |
| 217 | 23 | 0.71 | 4.30 | 0.16 |

- Son rapor hatası: **0.71 m** (σ95 4.30 m, 23 gözlem); raporların %100'inde hata ≤ σ95
