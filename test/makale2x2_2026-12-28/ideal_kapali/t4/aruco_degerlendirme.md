# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t4/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (396.80, -332.11, -0.06); EKF origin 47.3979710, 8.5461635, -0.01 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2896 işlenen, 9 beklenen (marker tam görüntüde), 8 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 9 | 8 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.95, %95 2.01, en çok 2.02 (n=8)
- PnP: medyan 2.13, %95 2.29, en çok 2.34 (n=8)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.02, %95 0.04, en çok 0.05 (n=8)
- PnP GERÇEK pozla: medyan 1.24, %95 1.46, en çok 1.53 (n=8)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.83, %95 0.96, en çok 0.97 (n=8)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.05, en çok 0.05 (n=8) m
- düşey (D): medyan 0.00, %95 0.01, en çok 0.01 (n=8) m
- |roll|: medyan 0.07, %95 0.11, en çok 0.11 (n=8)°
- |pitch|: medyan 0.61, %95 0.62, en çok 0.62 (n=8)°
- |yaw|: medyan 1.02, %95 1.05, en çok 1.05 (n=8)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 1.95 | 2.36 | 0.83 |
| 74 | 8 | 1.93 | 2.29 | 0.84 |
| 148 | 8 | 1.93 | 2.29 | 0.84 |
| 221 | 8 | 1.93 | 2.29 | 0.84 |
| 294 | 8 | 1.93 | 2.29 | 0.84 |

- Son rapor hatası: **1.93 m** (σ95 2.29 m, 8 gözlem); raporların %100'inde hata ≤ σ95
