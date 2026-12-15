# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t3/aruco_log_uav1

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (115.49, 574.64, 1.36); EKF origin 47.3997694, 8.5335767, 1.41 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3190 işlenen, 2135 beklenen (marker tam görüntüde), 20 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +20 ms (medyan fark 0.25 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2089 | 0 | 0.0 % |
| 25–30 | 22 | 8 | 0 | 0.0 % |
| 30–35 | 20 | 5 | 0 | 0.0 % |
| 35–40 | 18 | 6 | 0 | 0.0 % |
| 40–50 | 17 | 6 | 1 | 16.7 % |
| 50–80 | 15 | 12 | 11 | 91.7 % |
| 80–1e+09 | 13 | 9 | 8 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.70, %95 2.84, en çok 3.44 (n=20)
- PnP: medyan 0.77, %95 1.41, en çok 1.56 (n=20)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.86, %95 5.02, en çok 5.57 (n=20)
- PnP GERÇEK pozla: medyan 0.81, %95 1.77, en çok 1.79 (n=20)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.33, %95 20.79, en çok 21.13 (n=20)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.39, %95 0.40, en çok 0.40 (n=20) m
- düşey (D): medyan 1.16, %95 1.18, en çok 1.19 (n=20) m
- |roll|: medyan 0.70, %95 0.71, en çok 0.71 (n=20)°
- |pitch|: medyan 0.50, %95 0.50, en çok 0.50 (n=20)°
- |yaw|: medyan 0.58, %95 0.59, en çok 0.59 (n=20)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 3.44 | 10.40 | 0.33 |
| 59 | 20 | 1.51 | 6.05 | 0.25 |
| 118 | 20 | 1.51 | 6.05 | 0.25 |
| 177 | 20 | 1.51 | 6.05 | 0.25 |
| 235 | 20 | 1.51 | 6.05 | 0.25 |

- Son rapor hatası: **1.51 m** (σ95 6.05 m, 20 gözlem); raporların %100'inde hata ≤ σ95
