# ArUco simülasyon değerlendirmesi — test/gorev_demo_2026-11-24/g3/aruco_log

- Gerçek hedef: ENU (-60.0, -60.0) → (47.3974315, 8.5453666); geolocator NED (-60.01, -60.01, -0.03); EKF origin 47.3979711, 8.5461639, -0.01 m
- Kare: 3974 işlenen, 18 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -10 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 13 | 13 | 100.0 % |
| 35–40 | 99 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.28, %95 1.57, en çok 1.60 (n=18)
- PnP: medyan 1.40, %95 1.68, en çok 1.96 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.06, en çok 0.06 (n=18)
- PnP GERÇEK pozla: medyan 0.67, %95 0.90, en çok 1.15 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.01, %95 1.10, en çok 1.12 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.11, %95 0.17, en çok 0.18 (n=18) m
- düşey (D): medyan 0.00, %95 0.01, en çok 0.01 (n=18) m
- |roll|: medyan 0.58, %95 0.61, en çok 0.62 (n=18)°
- |pitch|: medyan 0.41, %95 0.45, en çok 0.45 (n=18)°
- |yaw|: medyan 0.59, %95 0.63, en çok 0.63 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.56 | 2.75 | 0.57 |
| 150 | 18 | 1.23 | 1.82 | 0.68 |
| 299 | 18 | 1.23 | 1.82 | 0.68 |
| 448 | 18 | 1.23 | 1.82 | 0.68 |
| 596 | 18 | 1.23 | 1.82 | 0.68 |

- Son rapor hatası: **1.23 m** (σ95 1.82 m, 18 gözlem); raporların %100'inde hata ≤ σ95
