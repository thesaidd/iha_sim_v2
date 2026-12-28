# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t10/aruco_log

- Gerçek hedef: ENU (-329.9388, 295.1947) → (47.4006261, 8.5417929); geolocator NED (295.04, -328.70, -1.90); EKF origin 47.3979728, 8.5461601, -1.85 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t10/senaryo.json (yaw -151.9°); gz→NED dönüşümü wgs84
- Kare: 3391 işlenen, 19 beklenen (marker tam görüntüde), 12 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 7 | 5 | 71.4 % |
| 35–40 | 100 | 12 | 7 | 58.3 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.77, %95 1.89, en çok 1.90 (n=12)
- PnP: medyan 1.84, %95 2.13, en çok 2.16 (n=12)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.11, %95 1.52, en çok 1.60 (n=12)
- PnP GERÇEK pozla: medyan 1.04, %95 1.69, en çok 1.84 (n=12)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.18, %95 23.97, en çok 24.33 (n=12)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.08, en çok 0.08 (n=12) m
- düşey (D): medyan 1.95, %95 1.97, en çok 1.97 (n=12) m
- |roll|: medyan 0.35, %95 0.51, en çok 0.57 (n=12)°
- |pitch|: medyan 1.35, %95 1.37, en çok 1.37 (n=12)°
- |yaw|: medyan 1.48, %95 1.50, en çok 1.50 (n=12)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.89 | 4.84 | 0.39 |
| 72 | 12 | 1.70 | 4.46 | 0.38 |
| 144 | 12 | 1.70 | 4.46 | 0.38 |
| 216 | 12 | 1.70 | 4.46 | 0.38 |
| 287 | 12 | 1.70 | 4.46 | 0.38 |

- Son rapor hatası: **1.70 m** (σ95 4.46 m, 12 gözlem); raporların %100'inde hata ≤ σ95
