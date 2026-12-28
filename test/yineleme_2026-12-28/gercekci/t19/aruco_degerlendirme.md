# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t19/aruco_log

- Gerçek hedef: ENU (-437.5832, 376.9553) → (47.4013614, 8.5403668); geolocator NED (377.01, -436.39, -0.06); EKF origin 47.3979710, 8.5461649, -0.01 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t19/senaryo.json (yaw -172.6°); gz→NED dönüşümü wgs84
- Kare: 2773 işlenen, 29 beklenen (marker tam görüntüde), 28 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 22 | 22 | 100.0 % |
| 35–40 | 100 | 7 | 6 | 85.7 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.55, %95 2.94, en çok 3.15 (n=28)
- PnP: medyan 1.62, %95 3.21, en çok 3.30 (n=28)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.31, %95 1.43, en çok 1.45 (n=28)
- PnP GERÇEK pozla: medyan 1.27, %95 1.54, en çok 1.61 (n=28)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.51, %95 23.84, en çok 24.01 (n=28)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.06 (n=28) m
- düşey (D): medyan 0.10, %95 0.12, en çok 0.12 (n=28) m
- |roll|: medyan 0.65, %95 0.66, en çok 0.66 (n=28)°
- |pitch|: medyan 0.07, %95 0.10, en çok 0.11 (n=28)°
- |yaw|: medyan 5.56, %95 5.69, en çok 5.70 (n=28)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 3.08 | 4.56 | 0.68 |
| 77 | 28 | 0.65 | 3.40 | 0.19 |
| 154 | 28 | 0.65 | 3.40 | 0.19 |
| 230 | 28 | 0.65 | 3.40 | 0.19 |
| 306 | 28 | 0.65 | 3.40 | 0.19 |

- Son rapor hatası: **0.65 m** (σ95 3.40 m, 28 gözlem); raporların %100'inde hata ≤ σ95
