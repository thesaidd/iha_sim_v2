# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t6/aruco_log_uav1

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (195.48, 510.24, -0.95); EKF origin 47.3997831, 8.5335897, -0.90 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 3587 işlenen, 2528 beklenen (marker tam görüntüde), 17 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +100 ms (medyan fark 0.68 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2482 | 0 | 0.0 % |
| 25–30 | 21 | 11 | 0 | 0.0 % |
| 30–35 | 19 | 8 | 0 | 0.0 % |
| 35–40 | 18 | 2 | 0 | 0.0 % |
| 40–50 | 16 | 6 | 0 | 0.0 % |
| 50–80 | 14 | 9 | 8 | 88.9 % |
| 80–1e+09 | 12 | 10 | 9 | 90.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.90, %95 1.97, en çok 2.00 (n=17)
- PnP: medyan 2.10, %95 2.99, en çok 3.00 (n=17)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.44, %95 1.54, en çok 1.55 (n=17)
- PnP GERÇEK pozla: medyan 0.51, %95 1.49, en çok 1.49 (n=17)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.29, %95 20.76, en çok 20.79 (n=17)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.40, %95 1.41, en çok 1.41 (n=17) m
- düşey (D): medyan 0.69, %95 0.72, en çok 0.72 (n=17) m
- |roll|: medyan 0.02, %95 0.02, en çok 0.02 (n=17)°
- |pitch|: medyan 0.13, %95 0.13, en çok 0.13 (n=17)°
- |yaw|: medyan 0.89, %95 0.91, en çok 0.91 (n=17)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 1.95 | 7.54 | 0.26 |
| 55 | 17 | 1.88 | 6.06 | 0.31 |
| 109 | 17 | 1.88 | 6.06 | 0.31 |
| 163 | 17 | 1.88 | 6.06 | 0.31 |
| 216 | 17 | 1.88 | 6.06 | 0.31 |

- Son rapor hatası: **1.88 m** (σ95 6.06 m, 17 gözlem); raporların %100'inde hata ≤ σ95
