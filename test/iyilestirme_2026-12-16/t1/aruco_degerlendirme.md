# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t1/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.25, -388.39, 2.73); EKF origin 47.3979689, 8.5461623, 2.78 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2476 işlenen, 20 beklenen (marker tam görüntüde), 20 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 18 | 18 | 100.0 % |
| 35–40 | 100 | 2 | 2 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.78, %95 2.00, en çok 2.05 (n=20)
- PnP: medyan 2.14, %95 2.59, en çok 2.62 (n=20)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.70, %95 2.35, en çok 2.41 (n=20)
- PnP GERÇEK pozla: medyan 0.90, %95 1.37, en çok 1.55 (n=20)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.73, %95 23.35, en çok 23.77 (n=20)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.10, en çok 0.10 (n=20) m
- düşey (D): medyan 1.91, %95 1.94, en çok 1.94 (n=20) m
- |roll|: medyan 0.42, %95 0.43, en çok 0.43 (n=20)°
- |pitch|: medyan 0.62, %95 0.64, en çok 0.65 (n=20)°
- |yaw|: medyan 0.68, %95 0.75, en çok 0.75 (n=20)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.77 | 4.34 | 0.41 |
| 75 | 20 | 1.79 | 3.49 | 0.51 |
| 150 | 20 | 1.79 | 3.49 | 0.51 |
| 225 | 20 | 1.79 | 3.49 | 0.51 |
| 299 | 20 | 1.79 | 3.49 | 0.51 |

- Son rapor hatası: **1.79 m** (σ95 3.49 m, 20 gözlem); raporların %100'inde hata ≤ σ95
