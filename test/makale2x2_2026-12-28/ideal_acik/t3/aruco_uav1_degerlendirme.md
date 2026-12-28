# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t3/aruco_log_uav1

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (115.50, 574.47, 0.13); EKF origin 47.3997693, 8.5335789, 0.18 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3585 işlenen, 2526 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2485 | 0 | 0.0 % |
| 25–30 | 24 | 8 | 0 | 0.0 % |
| 30–35 | 23 | 7 | 0 | 0.0 % |
| 35–40 | 22 | 5 | 0 | 0.0 % |
| 40–50 | 20 | 8 | 6 | 75.0 % |
| 50–80 | 18 | 9 | 9 | 100.0 % |
| 80–1e+09 | 16 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.00, %95 1.68, en çok 1.86 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.25, %95 0.30, en çok 0.33 (n=19)
- PnP GERÇEK pozla: medyan 1.06, %95 2.01, en çok 2.25 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.91, %95 2.30, en çok 2.53 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.06 (n=19) m
- düşey (D): medyan 0.05, %95 0.07, en çok 0.07 (n=19) m
- |roll|: medyan 0.06, %95 0.06, en çok 0.06 (n=19)°
- |pitch|: medyan 0.38, %95 0.41, en çok 0.41 (n=19)°
- |yaw|: medyan 0.87, %95 0.91, en çok 0.91 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 8 | 1.36 | 1.57 | 0.86 |
| 60 | 19 | 0.95 | 1.22 | 0.77 |
| 120 | 19 | 0.95 | 1.22 | 0.77 |
| 179 | 19 | 0.95 | 1.22 | 0.77 |
| 238 | 19 | 0.95 | 1.22 | 0.77 |

- Son rapor hatası: **0.95 m** (σ95 1.22 m, 19 gözlem); raporların %100'inde hata ≤ σ95
