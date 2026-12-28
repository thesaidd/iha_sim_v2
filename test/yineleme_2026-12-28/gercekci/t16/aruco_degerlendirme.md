# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t16/aruco_log

- Gerçek hedef: ENU (-354.0503, 303.2642) → (47.4006987, 8.5414734); geolocator NED (303.45, -353.55, -0.18); EKF origin 47.3979697, 8.5461709, -0.13 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t16/senaryo.json (yaw 150.1°); gz→NED dönüşümü wgs84
- Kare: 3298 işlenen, 20 beklenen (marker tam görüntüde), 20 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 5 | 5 | 100.0 % |
| 35–40 | 99 | 15 | 15 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.03, %95 2.62, en çok 2.72 (n=20)
- PnP: medyan 2.07, %95 2.75, en çok 2.93 (n=20)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.32, %95 1.38, en çok 1.38 (n=20)
- PnP GERÇEK pozla: medyan 1.18, %95 1.58, en çok 1.66 (n=20)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.77, %95 23.90, en çok 23.93 (n=20)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.07, en çok 0.08 (n=20) m
- düşey (D): medyan 0.62, %95 0.65, en çok 0.65 (n=20) m
- |roll|: medyan 0.11, %95 0.31, en çok 0.32 (n=20)°
- |pitch|: medyan 0.87, %95 0.88, en çok 0.88 (n=20)°
- |yaw|: medyan 0.38, %95 0.49, en çok 0.51 (n=20)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 2.58 | 3.88 | 0.67 |
| 71 | 20 | 2.12 | 3.33 | 0.64 |
| 141 | 20 | 2.12 | 3.33 | 0.64 |
| 211 | 20 | 2.12 | 3.33 | 0.64 |
| 280 | 20 | 2.12 | 3.33 | 0.64 |

- Son rapor hatası: **2.12 m** (σ95 3.33 m, 20 gözlem); raporların %100'inde hata ≤ σ95
