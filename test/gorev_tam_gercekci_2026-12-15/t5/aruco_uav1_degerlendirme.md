# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t5/aruco_log_uav1

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (155.28, 511.86, 0.51); EKF origin 47.3997774, 8.5335848, 0.56 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3390 işlenen, 2026 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +60 ms (medyan fark 0.47 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1979 | 0 | 0.0 % |
| 25–30 | 22 | 10 | 0 | 0.0 % |
| 30–35 | 20 | 8 | 0 | 0.0 % |
| 35–40 | 18 | 6 | 0 | 0.0 % |
| 40–50 | 17 | 5 | 1 | 20.0 % |
| 50–80 | 15 | 9 | 9 | 100.0 % |
| 80–1e+09 | 13 | 9 | 8 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.69, %95 0.88, en çok 0.95 (n=18)
- PnP: medyan 1.57, %95 2.49, en çok 2.61 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.99, %95 2.85, en çok 3.04 (n=18)
- PnP GERÇEK pozla: medyan 0.77, %95 1.80, en çok 1.97 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.88, %95 20.74, en çok 20.89 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.94, %95 0.97, en çok 1.00 (n=18) m
- düşey (D): medyan 0.51, %95 0.53, en çok 0.53 (n=18) m
- |roll|: medyan 0.70, %95 0.70, en çok 0.70 (n=18)°
- |pitch|: medyan 0.10, %95 0.11, en çok 0.11 (n=18)°
- |yaw|: medyan 0.09, %95 0.12, en çok 0.12 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 0.80 | 7.58 | 0.11 |
| 59 | 18 | 0.67 | 6.39 | 0.11 |
| 118 | 18 | 0.67 | 6.39 | 0.11 |
| 177 | 18 | 0.67 | 6.39 | 0.11 |
| 235 | 18 | 0.67 | 6.39 | 0.11 |

- Son rapor hatası: **0.67 m** (σ95 6.39 m, 18 gözlem); raporların %100'inde hata ≤ σ95
