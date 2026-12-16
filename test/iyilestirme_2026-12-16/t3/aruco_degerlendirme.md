# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t3/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (315.55, -372.66, -3.15); EKF origin 47.3979701, 8.5461630, -3.10 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 2743 işlenen, 23 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 14 | 14 | 100.0 % |
| 35–40 | 101 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.75, %95 2.33, en çok 2.38 (n=23)
- PnP: medyan 1.48, %95 1.86, en çok 1.92 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.82, %95 1.23, en çok 1.27 (n=23)
- PnP GERÇEK pozla: medyan 0.92, %95 1.32, en çok 1.32 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.04, %95 24.11, en çok 24.56 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.06, en çok 0.06 (n=23) m
- düşey (D): medyan 2.92, %95 2.96, en çok 2.96 (n=23) m
- |roll|: medyan 0.61, %95 0.68, en çok 0.69 (n=23)°
- |pitch|: medyan 1.11, %95 1.17, en çok 1.17 (n=23)°
- |yaw|: medyan 0.93, %95 1.02, en çok 1.02 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 2.27 | 3.82 | 0.60 |
| 69 | 23 | 1.75 | 3.43 | 0.51 |
| 137 | 23 | 1.75 | 3.43 | 0.51 |
| 205 | 23 | 1.75 | 3.43 | 0.51 |
| 272 | 23 | 1.75 | 3.43 | 0.51 |

- Son rapor hatası: **1.75 m** (σ95 3.43 m, 23 gözlem); raporların %100'inde hata ≤ σ95
