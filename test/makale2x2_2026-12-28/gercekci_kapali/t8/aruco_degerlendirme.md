# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t8/aruco_log

- Gerçek hedef: ENU (-371.706, 403.9104) → (47.4016039, 8.5412395); geolocator NED (403.13, -371.20, -0.81); EKF origin 47.3979786, 8.5461715, -0.76 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t8/senaryo.json (yaw 45.5°); gz→NED dönüşümü wgs84
- Kare: 2383 işlenen, 18 beklenen (marker tam görüntüde), 13 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -30 ms (medyan fark 1.14 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 18 | 13 | 72.2 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.87, %95 2.01, en çok 2.04 (n=13)
- PnP: medyan 2.93, %95 4.19, en çok 4.37 (n=13)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.01, %95 1.15, en çok 1.22 (n=13)
- PnP GERÇEK pozla: medyan 0.66, %95 1.61, en çok 1.71 (n=13)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.99, %95 23.25, en çok 24.10 (n=13)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.22, %95 1.22, en çok 1.23 (n=13) m
- düşey (D): medyan 2.11, %95 2.13, en çok 2.13 (n=13) m
- |roll|: medyan 0.91, %95 0.92, en çok 0.93 (n=13)°
- |pitch|: medyan 1.30, %95 1.32, en çok 1.32 (n=13)°
- |yaw|: medyan 0.57, %95 0.66, en çok 0.66 (n=13)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.04 | 7.07 | 0.29 |
| 73 | 13 | 1.84 | 5.31 | 0.35 |
| 146 | 13 | 1.84 | 5.31 | 0.35 |
| 218 | 13 | 1.84 | 5.31 | 0.35 |
| 290 | 13 | 1.84 | 5.31 | 0.35 |

- Son rapor hatası: **1.84 m** (σ95 5.31 m, 13 gözlem); raporların %100'inde hata ≤ σ95
