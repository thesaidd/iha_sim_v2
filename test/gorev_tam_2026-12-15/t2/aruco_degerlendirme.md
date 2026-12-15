# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t2/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (447.93, -389.91, -0.14); EKF origin 47.3979711, 8.5461638, -0.09 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 2943 işlenen, 24 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -10 ms (medyan fark 0.09 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 7 | 7 | 100.0 % |
| 35–40 | 100 | 17 | 16 | 94.1 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.09, %95 1.33, en çok 1.35 (n=23)
- PnP: medyan 1.16, %95 1.34, en çok 1.38 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.11, en çok 0.12 (n=23)
- PnP GERÇEK pozla: medyan 0.35, %95 0.68, en çok 0.72 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.09, %95 1.66, en çok 1.74 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.10, %95 0.16, en çok 0.17 (n=23) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.02 (n=23) m
- |roll|: medyan 0.60, %95 0.69, en çok 0.69 (n=23)°
- |pitch|: medyan 0.20, %95 0.29, en çok 0.29 (n=23)°
- |yaw|: medyan 0.82, %95 0.93, en çok 0.95 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.99 | 3.79 | 0.26 |
| 86 | 23 | 1.13 | 1.66 | 0.68 |
| 171 | 23 | 1.13 | 1.66 | 0.68 |
| 256 | 23 | 1.13 | 1.66 | 0.68 |
| 341 | 23 | 1.13 | 1.66 | 0.68 |

- Son rapor hatası: **1.13 m** (σ95 1.66 m, 23 gözlem); raporların %100'inde hata ≤ σ95
