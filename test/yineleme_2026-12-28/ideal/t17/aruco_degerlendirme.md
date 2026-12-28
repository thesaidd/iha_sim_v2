# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t17/aruco_log

- Gerçek hedef: ENU (-425.5756, 383.8781) → (47.4014237, 8.5405258); geolocator NED (383.93, -424.34, -0.06); EKF origin 47.3979711, 8.5461639, -0.01 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t17/senaryo.json (yaw -14.2°); gz→NED dönüşümü wgs84
- Kare: 3151 işlenen, 37 beklenen (marker tam görüntüde), 36 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 30 | 29 | 96.7 % |
| 35–40 | 100 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.03, %95 1.88, en çok 2.01 (n=36)
- PnP: medyan 1.01, %95 1.95, en çok 2.11 (n=36)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.12, en çok 0.13 (n=36)
- PnP GERÇEK pozla: medyan 0.34, %95 0.75, en çok 0.84 (n=36)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.03, %95 1.99, en çok 2.16 (n=36)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.05, en çok 0.06 (n=36) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.02 (n=36) m
- |roll|: medyan 0.49, %95 0.50, en çok 0.50 (n=36)°
- |pitch|: medyan 0.60, %95 0.63, en çok 0.64 (n=36)°
- |yaw|: medyan 2.09, %95 2.12, en çok 2.13 (n=36)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 0.88 | 2.13 | 0.41 |
| 80 | 36 | 1.07 | 1.62 | 0.66 |
| 160 | 36 | 1.07 | 1.62 | 0.66 |
| 240 | 36 | 1.07 | 1.62 | 0.66 |
| 319 | 36 | 1.07 | 1.62 | 0.66 |

- Son rapor hatası: **1.07 m** (σ95 1.62 m, 36 gözlem); raporların %100'inde hata ≤ σ95
