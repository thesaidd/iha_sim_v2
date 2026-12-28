# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t4/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (396.73, -332.01, -3.87); EKF origin 47.3979717, 8.5461620, -3.82 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2746 işlenen, 5 beklenen (marker tam görüntüde), 5 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +nan ms (medyan fark nan m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.32, %95 1.33, en çok 1.33 (n=5)
- PnP: medyan 0.80, %95 1.27, en çok 1.38 (n=5)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.49, %95 0.55, en çok 0.56 (n=5)
- PnP GERÇEK pozla: medyan 0.51, %95 1.86, en çok 2.16 (n=5)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.65, %95 24.17, en çok 24.19 (n=5)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.13, %95 0.13, en çok 0.13 (n=5) m
- düşey (D): medyan 3.06, %95 3.07, en çok 3.08 (n=5) m
- |roll|: medyan 0.56, %95 0.57, en çok 0.57 (n=5)°
- |pitch|: medyan 0.60, %95 0.61, en çok 0.61 (n=5)°
- |yaw|: medyan 1.57, %95 1.59, en çok 1.59 (n=5)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 1.32 | 4.47 | 0.30 |
| 72 | 5 | 1.32 | 4.47 | 0.30 |
| 143 | 5 | 1.32 | 4.47 | 0.30 |
| 214 | 5 | 1.32 | 4.47 | 0.30 |
| 284 | 5 | 1.32 | 4.47 | 0.30 |

- Son rapor hatası: **1.32 m** (σ95 4.47 m, 5 gözlem); raporların %100'inde hata ≤ σ95
