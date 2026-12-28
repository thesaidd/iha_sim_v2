# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t17/aruco_log

- Gerçek hedef: ENU (-425.5756, 383.8781) → (47.4014237, 8.5405258); geolocator NED (383.78, -424.24, 2.15); EKF origin 47.3979724, 8.5461626, 2.20 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t17/senaryo.json (yaw -14.2°); gz→NED dönüşümü wgs84
- Kare: 2620 işlenen, 19 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.09 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 12 | 12 | 100.0 % |
| 35–40 | 100 | 7 | 6 | 85.7 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.28, %95 1.57, en çok 1.60 (n=18)
- PnP: medyan 1.43, %95 1.91, en çok 1.92 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.48, %95 2.16, en çok 2.18 (n=18)
- PnP GERÇEK pozla: medyan 1.05, %95 1.49, en çok 1.49 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.50, %95 23.69, en çok 23.83 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.09, %95 0.10, en çok 0.11 (n=18) m
- düşey (D): medyan 2.11, %95 2.13, en çok 2.13 (n=18) m
- |roll|: medyan 0.81, %95 0.85, en çok 0.85 (n=18)°
- |pitch|: medyan 0.13, %95 0.15, en çok 0.15 (n=18)°
- |yaw|: medyan 0.53, %95 0.60, en çok 0.61 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 1.58 | 4.62 | 0.34 |
| 78 | 18 | 1.29 | 3.45 | 0.37 |
| 155 | 18 | 1.29 | 3.45 | 0.37 |
| 232 | 18 | 1.29 | 3.45 | 0.37 |
| 308 | 18 | 1.29 | 3.45 | 0.37 |

- Son rapor hatası: **1.29 m** (σ95 3.45 m, 18 gözlem); raporların %100'inde hata ≤ σ95
