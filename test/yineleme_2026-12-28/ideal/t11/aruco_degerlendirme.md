# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t11/aruco_log

- Gerçek hedef: ENU (-384.5644, 300.5132) → (47.4006739, 8.5410692); geolocator NED (300.57, -383.45, -0.06); EKF origin 47.3979709, 8.5461639, -0.01 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t11/senaryo.json (yaw -27.3°); gz→NED dönüşümü wgs84
- Kare: 3551 işlenen, 33 beklenen (marker tam görüntüde), 33 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 16 | 16 | 100.0 % |
| 35–40 | 100 | 17 | 17 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.99, %95 1.10, en çok 1.11 (n=33)
- PnP: medyan 1.00, %95 1.26, en çok 1.34 (n=33)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.12, en çok 0.13 (n=33)
- PnP GERÇEK pozla: medyan 0.39, %95 0.76, en çok 0.93 (n=33)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.10, %95 2.05, en çok 2.15 (n=33)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.06, en çok 0.06 (n=33) m
- düşey (D): medyan 0.07, %95 0.08, en çok 0.08 (n=33) m
- |roll|: medyan 0.50, %95 0.52, en çok 0.52 (n=33)°
- |pitch|: medyan 0.22, %95 0.23, en çok 0.24 (n=33)°
- |yaw|: medyan 0.04, %95 0.08, en çok 0.09 (n=33)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.10 | 2.62 | 0.42 |
| 82 | 33 | 1.01 | 1.63 | 0.62 |
| 164 | 33 | 1.01 | 1.63 | 0.62 |
| 245 | 33 | 1.01 | 1.63 | 0.62 |
| 326 | 33 | 1.01 | 1.63 | 0.62 |

- Son rapor hatası: **1.01 m** (σ95 1.63 m, 33 gözlem); raporların %100'inde hata ≤ σ95
