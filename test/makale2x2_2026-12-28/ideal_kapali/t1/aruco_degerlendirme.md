# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t1/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.00, -388.52, -0.07); EKF origin 47.3979712, 8.5461640, -0.02 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3120 işlenen, 36 beklenen (marker tam görüntüde), 35 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 22 | 21 | 95.5 % |
| 35–40 | 100 | 14 | 14 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.96, %95 1.61, en çok 1.70 (n=35)
- PnP: medyan 0.82, %95 1.77, en çok 1.84 (n=35)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.14, en çok 0.14 (n=35)
- PnP GERÇEK pozla: medyan 0.45, %95 0.78, en çok 1.03 (n=35)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.11, %95 2.24, en çok 2.28 (n=35)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.09, en çok 0.10 (n=35) m
- düşey (D): medyan 0.02, %95 0.05, en çok 0.05 (n=35) m
- |roll|: medyan 0.29, %95 0.33, en çok 0.33 (n=35)°
- |pitch|: medyan 0.61, %95 0.64, en çok 0.64 (n=35)°
- |yaw|: medyan 2.28, %95 2.31, en çok 2.34 (n=35)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 8 | 0.94 | 1.99 | 0.47 |
| 72 | 35 | 0.75 | 1.64 | 0.46 |
| 144 | 35 | 0.75 | 1.64 | 0.46 |
| 216 | 35 | 0.75 | 1.64 | 0.46 |
| 287 | 35 | 0.75 | 1.64 | 0.46 |

- Son rapor hatası: **0.75 m** (σ95 1.64 m, 35 gözlem); raporların %100'inde hata ≤ σ95
