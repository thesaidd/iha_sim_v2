# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t6/aruco_log

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (396.94, -436.09, -0.05); EKF origin 47.3979713, 8.5461634, -0.00 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 2889 işlenen, 23 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 16 | 16 | 100.0 % |
| 35–40 | 99 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.47, %95 1.15, en çok 1.26 (n=23)
- PnP: medyan 0.58, %95 1.20, en çok 1.49 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.12, en çok 0.13 (n=23)
- PnP GERÇEK pozla: medyan 0.45, %95 0.75, en çok 0.84 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.91, %95 2.11, en çok 2.18 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.06 (n=23) m
- düşey (D): medyan 0.03, %95 0.05, en çok 0.05 (n=23) m
- |roll|: medyan 0.29, %95 0.33, en çok 0.33 (n=23)°
- |pitch|: medyan 0.16, %95 0.24, en çok 0.24 (n=23)°
- |yaw|: medyan 2.20, %95 2.30, en çok 2.32 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.69 | 4.32 | 0.16 |
| 78 | 23 | 0.31 | 3.40 | 0.09 |
| 156 | 23 | 0.31 | 3.40 | 0.09 |
| 234 | 23 | 0.31 | 3.40 | 0.09 |
| 311 | 23 | 0.31 | 3.40 | 0.09 |

- Son rapor hatası: **0.31 m** (σ95 3.40 m, 23 gözlem); raporların %100'inde hata ≤ σ95
