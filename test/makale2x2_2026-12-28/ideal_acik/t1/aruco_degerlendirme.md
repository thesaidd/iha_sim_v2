# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t1/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.01, -388.51, -0.04); EKF origin 47.3979711, 8.5461639, 0.01 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2758 işlenen, 32 beklenen (marker tam görüntüde), 31 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 17 | 16 | 94.1 % |
| 35–40 | 100 | 15 | 15 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.17, %95 1.34, en çok 1.38 (n=31)
- PnP: medyan 1.21, %95 1.42, en çok 1.51 (n=31)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.14, en çok 0.14 (n=31)
- PnP GERÇEK pozla: medyan 0.47, %95 0.85, en çok 0.87 (n=31)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.18, %95 2.33, en çok 2.38 (n=31)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.06, en çok 0.06 (n=31) m
- düşey (D): medyan 0.00, %95 0.01, en çok 0.01 (n=31) m
- |roll|: medyan 0.14, %95 0.19, en çok 0.19 (n=31)°
- |pitch|: medyan 0.52, %95 0.54, en çok 0.55 (n=31)°
- |yaw|: medyan 1.16, %95 1.27, en çok 1.28 (n=31)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 1.20 | 3.69 | 0.32 |
| 70 | 31 | 1.16 | 3.34 | 0.35 |
| 140 | 31 | 1.16 | 3.34 | 0.35 |
| 209 | 31 | 1.16 | 3.34 | 0.35 |
| 278 | 31 | 1.16 | 3.34 | 0.35 |

- Son rapor hatası: **1.16 m** (σ95 3.34 m, 31 gözlem); raporların %100'inde hata ≤ σ95
