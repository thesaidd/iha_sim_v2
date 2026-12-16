# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t4/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (396.66, -332.19, -2.18); EKF origin 47.3979723, 8.5461646, -2.13 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2484 işlenen, 3 beklenen (marker tam görüntüde), 3 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +nan ms (medyan fark nan m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 3 | 3 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.04, %95 3.05, en çok 3.05 (n=3)
- PnP: medyan 3.12, %95 4.30, en çok 4.43 (n=3)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.53, %95 0.54, en çok 0.54 (n=3)
- PnP GERÇEK pozla: medyan 0.44, %95 1.60, en çok 1.73 (n=3)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 24.02, %95 24.49, en çok 24.54 (n=3)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.09, en çok 0.09 (n=3) m
- düşey (D): medyan 2.37, %95 2.38, en çok 2.38 (n=3) m
- |roll|: medyan 1.41, %95 1.42, en çok 1.42 (n=3)°
- |pitch|: medyan 0.25, %95 0.26, en çok 0.26 (n=3)°
- |yaw|: medyan 0.08, %95 0.08, en çok 0.09 (n=3)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 3.02 | 6.08 | 0.50 |
| 80 | 3 | 3.04 | 5.00 | 0.61 |
| 160 | 3 | 3.04 | 5.00 | 0.61 |
| 239 | 3 | 3.04 | 5.00 | 0.61 |
| 318 | 3 | 3.04 | 5.00 | 0.61 |

- Son rapor hatası: **3.04 m** (σ95 5.00 m, 3 gözlem); raporların %100'inde hata ≤ σ95
