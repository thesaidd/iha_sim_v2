# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t4/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (396.97, -332.41, 1.71); EKF origin 47.3979694, 8.5461675, 1.76 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 3395 işlenen, 34 beklenen (marker tam görüntüde), 24 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.02 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 34 | 24 | 70.6 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.79, %95 3.76, en çok 3.79 (n=24)
- PnP: medyan 1.92, %95 3.96, en çok 4.20 (n=24)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.18, %95 1.69, en çok 1.79 (n=24)
- PnP GERÇEK pozla: medyan 1.88, %95 2.85, en çok 3.10 (n=24)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.37, %95 26.37, en çok 26.42 (n=24)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.02, %95 0.12, en çok 0.15 (n=24) m
- düşey (D): medyan 1.86, %95 1.95, en çok 1.95 (n=24) m
- |roll|: medyan 0.25, %95 0.55, en çok 0.55 (n=24)°
- |pitch|: medyan 0.12, %95 0.55, en çok 0.71 (n=24)°
- |yaw|: medyan 1.19, %95 1.46, en çok 1.48 (n=24)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 3.37 | 6.61 | 0.51 |
| 93 | 24 | 0.88 | 4.83 | 0.18 |
| 186 | 24 | 0.88 | 4.83 | 0.18 |
| 279 | 24 | 0.88 | 4.83 | 0.18 |
| 371 | 24 | 0.88 | 4.83 | 0.18 |

- Son rapor hatası: **0.88 m** (σ95 4.83 m, 24 gözlem); raporların %100'inde hata ≤ σ95
