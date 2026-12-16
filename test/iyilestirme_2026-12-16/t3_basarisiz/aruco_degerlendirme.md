# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t3/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (315.75, -372.85, -0.10); EKF origin 47.3979682, 8.5461655, -0.05 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 2585 işlenen, 19 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 15 | 15 | 100.0 % |
| 35–40 | 101 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.27, %95 3.51, en çok 3.59 (n=19)
- PnP: medyan 3.51, %95 3.65, en çok 3.98 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.31, %95 1.48, en çok 1.48 (n=19)
- PnP GERÇEK pozla: medyan 0.91, %95 1.40, en çok 1.48 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.40, %95 24.41, en çok 24.56 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.06, en çok 0.06 (n=19) m
- düşey (D): medyan 0.52, %95 0.54, en çok 0.55 (n=19) m
- |roll|: medyan 0.86, %95 1.04, en çok 1.04 (n=19)°
- |pitch|: medyan 1.34, %95 1.45, en çok 1.45 (n=19)°
- |yaw|: medyan 0.33, %95 0.50, en çok 0.53 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 3.31 | 4.25 | 0.78 |
| 72 | 19 | 3.29 | 3.50 | 0.94 |
| 144 | 19 | 3.29 | 3.50 | 0.94 |
| 215 | 19 | 3.29 | 3.50 | 0.94 |
| 286 | 19 | 3.29 | 3.50 | 0.94 |

- Son rapor hatası: **3.29 m** (σ95 3.50 m, 19 gözlem); raporların %100'inde hata ≤ σ95
