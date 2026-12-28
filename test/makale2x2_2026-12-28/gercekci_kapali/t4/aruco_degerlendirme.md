# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t4/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (398.18, -331.59, 0.40); EKF origin 47.3979586, 8.5461565, 0.45 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2826 işlenen, 24 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +30 ms (medyan fark 1.42 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 24 | 21 | 87.5 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.36, %95 1.64, en çok 1.65 (n=21)
- PnP: medyan 1.46, %95 2.18, en çok 2.65 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.45, %95 1.78, en çok 1.79 (n=21)
- PnP GERÇEK pozla: medyan 0.84, %95 4.15, en çok 6.21 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.87, %95 23.95, en çok 24.18 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.51, %95 1.53, en çok 1.53 (n=21) m
- düşey (D): medyan 0.12, %95 0.16, en çok 0.16 (n=21) m
- |roll|: medyan 1.08, %95 1.11, en çok 1.12 (n=21)°
- |pitch|: medyan 0.19, %95 0.23, en çok 0.24 (n=21)°
- |yaw|: medyan 1.82, %95 1.89, en çok 1.89 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 1.29 | 6.28 | 0.21 |
| 72 | 21 | 1.35 | 5.30 | 0.25 |
| 143 | 21 | 1.35 | 5.30 | 0.25 |
| 214 | 21 | 1.35 | 5.30 | 0.25 |
| 285 | 21 | 1.35 | 5.30 | 0.25 |

- Son rapor hatası: **1.35 m** (σ95 5.30 m, 21 gözlem); raporların %100'inde hata ≤ σ95
