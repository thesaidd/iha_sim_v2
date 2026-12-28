# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gnss_gezinme_2026-12-28/kapali/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.11, -388.01, -2.59); EKF origin 47.3979702, 8.5461573, -2.54 m; senaryo /home/bap/sim/iha_sim_v2/test/gnss_gezinme_2026-12-28/kapali/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2617 işlenen, 33 beklenen (marker tam görüntüde), 29 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.14 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 22 | 20 | 90.9 % |
| 35–40 | 99 | 11 | 9 | 81.8 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.37, %95 4.13, en çok 4.28 (n=29)
- PnP: medyan 3.45, %95 4.27, en çok 4.32 (n=29)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.91, %95 1.28, en çok 1.32 (n=29)
- PnP GERÇEK pozla: medyan 0.88, %95 1.33, en çok 1.39 (n=29)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.45, %95 23.66, en çok 23.72 (n=29)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.14, %95 0.15, en çok 0.16 (n=29) m
- düşey (D): medyan 1.87, %95 1.89, en çok 1.89 (n=29) m
- |roll|: medyan 1.19, %95 1.20, en çok 1.20 (n=29)°
- |pitch|: medyan 0.51, %95 0.61, en çok 0.63 (n=29)°
- |yaw|: medyan 5.73, %95 5.78, en çok 5.79 (n=29)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 4.00 | 4.64 | 0.86 |
| 74 | 29 | 2.99 | 3.47 | 0.86 |
| 147 | 29 | 2.99 | 3.47 | 0.86 |
| 220 | 29 | 2.99 | 3.47 | 0.86 |
| 293 | 29 | 2.99 | 3.47 | 0.86 |

- Son rapor hatası: **2.99 m** (σ95 3.47 m, 29 gözlem); raporların %100'inde hata ≤ σ95
