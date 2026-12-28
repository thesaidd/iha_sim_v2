# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t10/aruco_log

- Gerçek hedef: ENU (-329.9388, 295.1947) → (47.4006261, 8.5417929); geolocator NED (295.28, -328.95, -0.02); EKF origin 47.3979707, 8.5461635, 0.03 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t10/senaryo.json (yaw -151.9°); gz→NED dönüşümü wgs84
- Kare: 3965 işlenen, 34 beklenen (marker tam görüntüde), 34 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 29 | 29 | 100.0 % |
| 35–40 | 99 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.87, %95 1.02, en çok 1.06 (n=34)
- PnP: medyan 0.87, %95 1.18, en çok 1.26 (n=34)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.11, en çok 0.12 (n=34)
- PnP GERÇEK pozla: medyan 0.41, %95 0.76, en çok 0.87 (n=34)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.07, %95 1.90, en çok 2.22 (n=34)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.06, en çok 0.06 (n=34) m
- düşey (D): medyan 0.01, %95 0.03, en çok 0.03 (n=34) m
- |roll|: medyan 0.33, %95 0.37, en çok 0.38 (n=34)°
- |pitch|: medyan 0.35, %95 0.39, en çok 0.40 (n=34)°
- |yaw|: medyan 0.15, %95 0.17, en çok 0.18 (n=34)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 1.06 | 5.08 | 0.21 |
| 74 | 34 | 0.89 | 3.32 | 0.27 |
| 147 | 34 | 0.89 | 3.32 | 0.27 |
| 220 | 34 | 0.89 | 3.32 | 0.27 |
| 293 | 34 | 0.89 | 3.32 | 0.27 |

- Son rapor hatası: **0.89 m** (σ95 3.32 m, 34 gözlem); raporların %100'inde hata ≤ σ95
