# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t12/aruco_log

- Gerçek hedef: ENU (-415.9125, 324.0125) → (47.4008853, 8.5406539); geolocator NED (323.74, -414.65, 2.63); EKF origin 47.3979739, 8.5461632, 2.68 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t12/senaryo.json (yaw -120.1°); gz→NED dönüşümü wgs84
- Kare: 3691 işlenen, 30 beklenen (marker tam görüntüde), 30 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 19 | 19 | 100.0 % |
| 35–40 | 101 | 11 | 11 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.75, %95 2.32, en çok 2.36 (n=30)
- PnP: medyan 1.75, %95 2.69, en çok 3.26 (n=30)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.64, %95 2.44, en çok 2.52 (n=30)
- PnP GERÇEK pozla: medyan 0.70, %95 1.39, en çok 1.50 (n=30)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.63, %95 23.20, en çok 23.58 (n=30)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.07, en çok 0.07 (n=30) m
- düşey (D): medyan 1.93, %95 1.97, en çok 1.98 (n=30) m
- |roll|: medyan 0.31, %95 0.42, en çok 0.44 (n=30)°
- |pitch|: medyan 0.11, %95 0.21, en çok 0.21 (n=30)°
- |yaw|: medyan 1.83, %95 1.97, en çok 1.97 (n=30)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 2.34 | 4.66 | 0.50 |
| 78 | 30 | 1.70 | 3.47 | 0.49 |
| 155 | 30 | 1.70 | 3.47 | 0.49 |
| 232 | 30 | 1.70 | 3.47 | 0.49 |
| 308 | 30 | 1.70 | 3.47 | 0.49 |

- Son rapor hatası: **1.70 m** (σ95 3.47 m, 30 gözlem); raporların %100'inde hata ≤ σ95
