# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t3/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (315.42, -372.73, -0.05); EKF origin 47.3979712, 8.5461640, 0.00 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3639 işlenen, 22 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 7 | 7 | 100.0 % |
| 35–40 | 100 | 15 | 15 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.22, %95 0.46, en çok 0.47 (n=22)
- PnP: medyan 0.27, %95 0.53, en çok 0.54 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.07, %95 0.09, en çok 0.11 (n=22)
- PnP GERÇEK pozla: medyan 0.60, %95 1.01, en çok 1.14 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.14, %95 1.46, en çok 1.76 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.04, en çok 0.04 (n=22) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.03 (n=22) m
- |roll|: medyan 0.14, %95 0.14, en çok 0.14 (n=22)°
- |pitch|: medyan 0.04, %95 0.05, en çok 0.05 (n=22)°
- |yaw|: medyan 0.44, %95 0.52, en çok 0.52 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.17 | 3.95 | 0.04 |
| 93 | 22 | 0.25 | 1.73 | 0.14 |
| 185 | 22 | 0.25 | 1.73 | 0.14 |
| 277 | 22 | 0.25 | 1.73 | 0.14 |
| 368 | 22 | 0.25 | 1.73 | 0.14 |

- Son rapor hatası: **0.25 m** (σ95 1.73 m, 22 gözlem); raporların %100'inde hata ≤ σ95
