# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t3/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (314.44, -374.01, 2.06); EKF origin 47.3979800, 8.5461809, 2.11 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 2555 işlenen, 14 beklenen (marker tam görüntüde), 13 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -40 ms (medyan fark 1.41 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 14 | 13 | 92.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.42, %95 1.75, en çok 1.80 (n=13)
- PnP: medyan 1.65, %95 1.96, en çok 1.99 (n=12)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.89, %95 2.16, en çok 2.20 (n=13)
- PnP GERÇEK pozla: medyan 0.71, %95 2.22, en çok 4.19 (n=13)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.90, %95 23.89, en çok 24.03 (n=13)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.51, %95 1.52, en çok 1.52 (n=13) m
- düşey (D): medyan 2.62, %95 2.68, en çok 2.68 (n=13) m
- |roll|: medyan 0.53, %95 0.67, en çok 0.69 (n=13)°
- |pitch|: medyan 0.81, %95 0.83, en çok 0.84 (n=13)°
- |yaw|: medyan 0.33, %95 0.38, en çok 0.39 (n=13)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.20 | 5.18 | 0.23 |
| 74 | 13 | 1.45 | 4.74 | 0.31 |
| 148 | 13 | 1.45 | 4.74 | 0.31 |
| 221 | 13 | 1.45 | 4.74 | 0.31 |
| 294 | 13 | 1.45 | 4.74 | 0.31 |

- Son rapor hatası: **1.45 m** (σ95 4.74 m, 13 gözlem); raporların %100'inde hata ≤ σ95
