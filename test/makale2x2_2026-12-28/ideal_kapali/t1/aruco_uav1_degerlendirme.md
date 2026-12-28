# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t1/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (180.07, 558.70, 0.19); EKF origin 47.3997693, 8.5335786, 0.24 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2691 işlenen, 1685 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1642 | 0 | 0.0 % |
| 25–30 | 25 | 8 | 0 | 0.0 % |
| 30–35 | 23 | 9 | 0 | 0.0 % |
| 35–40 | 22 | 5 | 2 | 40.0 % |
| 40–50 | 21 | 8 | 7 | 87.5 % |
| 50–80 | 19 | 9 | 9 | 100.0 % |
| 80–1e+09 | 17 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.84, %95 1.15, en çok 1.17 (n=22)
- PnP: medyan 0.87, %95 2.04, en çok 2.23 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.37, %95 0.47, en çok 0.48 (n=22)
- PnP GERÇEK pozla: medyan 1.10, %95 2.62, en çok 2.84 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.22, %95 2.37, en çok 2.66 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.08, en çok 0.08 (n=22) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.03 (n=22) m
- |roll|: medyan 0.16, %95 0.16, en çok 0.16 (n=22)°
- |pitch|: medyan 0.20, %95 0.21, en çok 0.21 (n=22)°
- |yaw|: medyan 0.25, %95 0.25, en çok 0.25 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 1.09 | 3.53 | 0.31 |
| 60 | 22 | 0.73 | 1.97 | 0.37 |
| 119 | 22 | 0.73 | 1.97 | 0.37 |
| 178 | 22 | 0.73 | 1.97 | 0.37 |
| 237 | 22 | 0.73 | 1.97 | 0.37 |

- Son rapor hatası: **0.73 m** (σ95 1.97 m, 22 gözlem); raporların %100'inde hata ≤ σ95
