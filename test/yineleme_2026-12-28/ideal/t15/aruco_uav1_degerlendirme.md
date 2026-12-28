# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t15/aruco_log_uav1

- Gerçek hedef: ENU (-354.21, 453.0179) → (47.4020456, 8.5414712); geolocator NED (253.15, 594.01, 0.11); EKF origin 47.3997693, 8.5335787, 0.16 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t15/senaryo.json (yaw -95.0°); gz→NED dönüşümü wgs84
- Kare: 3526 işlenen, 548 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 37 | 505 | 0 | 0.0 % |
| 25–30 | 24 | 9 | 0 | 0.0 % |
| 30–35 | 22 | 6 | 1 | 16.7 % |
| 35–40 | 21 | 5 | 2 | 40.0 % |
| 40–50 | 20 | 6 | 5 | 83.3 % |
| 50–80 | 18 | 11 | 11 | 100.0 % |
| 80–1e+09 | 17 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.58, %95 1.05, en çok 1.31 (n=25)
- PnP: medyan 0.92, %95 3.24, en çok 3.89 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.20, %95 0.29, en çok 0.30 (n=25)
- PnP GERÇEK pozla: medyan 1.03, %95 3.42, en çok 4.57 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.40, %95 2.77, en çok 4.29 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.10, en çok 0.10 (n=25) m
- düşey (D): medyan 0.01, %95 0.03, en çok 0.03 (n=25) m
- |roll|: medyan 0.09, %95 0.10, en çok 0.10 (n=25)°
- |pitch|: medyan 0.39, %95 0.39, en çok 0.39 (n=25)°
- |yaw|: medyan 0.21, %95 0.22, en çok 0.22 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.08 | 4.55 | 0.24 |
| 59 | 25 | 0.50 | 1.95 | 0.26 |
| 118 | 25 | 0.50 | 1.95 | 0.26 |
| 177 | 25 | 0.50 | 1.95 | 0.26 |
| 235 | 25 | 0.50 | 1.95 | 0.26 |

- Son rapor hatası: **0.50 m** (σ95 1.95 m, 25 gözlem); raporların %100'inde hata ≤ σ95
