# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t2/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (448.45, -389.58, -1.59); EKF origin 47.3979665, 8.5461594, -1.54 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 2701 işlenen, 40 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -10 ms (medyan fark 0.35 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 155 | 13 | 0 | 0.0 % |
| 30–35 | 100 | 12 | 9 | 75.0 % |
| 35–40 | 99 | 15 | 10 | 66.7 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.93, %95 2.11, en çok 2.12 (n=19)
- PnP: medyan 1.74, %95 2.25, en çok 2.29 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.45, %95 1.62, en çok 1.64 (n=19)
- PnP GERÇEK pozla: medyan 1.61, %95 1.87, en çok 1.92 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.51, %95 23.91, en çok 24.02 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.35, %95 0.39, en çok 0.39 (n=19) m
- düşey (D): medyan 1.57, %95 1.62, en çok 1.64 (n=19) m
- |roll|: medyan 0.68, %95 0.71, en çok 0.71 (n=19)°
- |pitch|: medyan 0.36, %95 0.38, en çok 0.38 (n=19)°
- |yaw|: medyan 0.64, %95 0.75, en çok 0.75 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 1.90 | 4.82 | 0.39 |
| 71 | 19 | 1.95 | 4.53 | 0.43 |
| 142 | 19 | 1.95 | 4.53 | 0.43 |
| 212 | 19 | 1.95 | 4.53 | 0.43 |
| 282 | 19 | 1.95 | 4.53 | 0.43 |

- Son rapor hatası: **1.95 m** (σ95 4.53 m, 19 gözlem); raporların %100'inde hata ≤ σ95
