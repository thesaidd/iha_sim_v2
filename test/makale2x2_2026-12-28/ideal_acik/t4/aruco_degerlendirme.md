# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t4/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (396.80, -332.13, -0.03); EKF origin 47.3979710, 8.5461636, 0.02 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2984 işlenen, 6 beklenen (marker tam görüntüde), 6 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.36, %95 1.44, en çok 1.45 (n=6)
- PnP: medyan 1.41, %95 1.48, en çok 1.48 (n=6)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.03, %95 0.04, en çok 0.04 (n=6)
- PnP GERÇEK pozla: medyan 1.13, %95 1.21, en çok 1.21 (n=6)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.80, %95 1.01, en çok 1.04 (n=6)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.05, en çok 0.05 (n=6) m
- düşey (D): medyan 0.00, %95 0.01, en çok 0.01 (n=6) m
- |roll|: medyan 0.10, %95 0.10, en çok 0.10 (n=6)°
- |pitch|: medyan 0.08, %95 0.08, en çok 0.08 (n=6)°
- |yaw|: medyan 1.32, %95 1.33, en çok 1.34 (n=6)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.39 | 4.48 | 0.31 |
| 74 | 6 | 1.35 | 4.31 | 0.31 |
| 148 | 6 | 1.35 | 4.31 | 0.31 |
| 222 | 6 | 1.35 | 4.31 | 0.31 |
| 295 | 6 | 1.35 | 4.31 | 0.31 |

- Son rapor hatası: **1.35 m** (σ95 4.31 m, 6 gözlem); raporların %100'inde hata ≤ σ95
