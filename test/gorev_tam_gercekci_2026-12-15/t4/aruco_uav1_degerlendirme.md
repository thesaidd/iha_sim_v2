# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t4/aruco_log_uav1

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (195.50, 614.45, -0.04); EKF origin 47.3997816, 8.5335867, 0.01 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 3339 işlenen, 2309 beklenen (marker tam görüntüde), 15 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +120 ms (medyan fark 0.98 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2276 | 0 | 0.0 % |
| 25–30 | 21 | 9 | 0 | 0.0 % |
| 30–35 | 20 | 2 | 0 | 0.0 % |
| 35–40 | 18 | 3 | 0 | 0.0 % |
| 40–50 | 17 | 5 | 1 | 20.0 % |
| 50–80 | 15 | 9 | 9 | 100.0 % |
| 80–1e+09 | 13 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.27, %95 1.46, en çok 1.48 (n=15)
- PnP: medyan 2.25, %95 2.80, en çok 3.01 (n=15)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.65, %95 1.11, en çok 1.23 (n=15)
- PnP GERÇEK pozla: medyan 0.61, %95 1.41, en çok 1.55 (n=15)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.74, %95 20.54, en çok 20.71 (n=15)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.80, %95 1.82, en çok 1.82 (n=15) m
- düşey (D): medyan 0.34, %95 0.36, en çok 0.36 (n=15) m
- |roll|: medyan 0.19, %95 0.20, en çok 0.20 (n=15)°
- |pitch|: medyan 0.15, %95 0.15, en çok 0.15 (n=15)°
- |yaw|: medyan 0.15, %95 0.16, en çok 0.16 (n=15)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.27 | 7.59 | 0.17 |
| 78 | 15 | 1.31 | 6.04 | 0.22 |
| 156 | 15 | 1.31 | 6.04 | 0.22 |
| 234 | 15 | 1.31 | 6.04 | 0.22 |
| 311 | 15 | 1.31 | 6.04 | 0.22 |

- Son rapor hatası: **1.31 m** (σ95 6.04 m, 15 gözlem); raporların %100'inde hata ≤ σ95
