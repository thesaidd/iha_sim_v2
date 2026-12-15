# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t1/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (179.03, 557.65, 0.43); EKF origin 47.3997787, 8.5335925, 0.48 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3485 işlenen, 1691 beklenen (marker tam görüntüde), 20 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +80 ms (medyan fark 0.62 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1639 | 0 | 0.0 % |
| 25–30 | 22 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 9 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 17 | 6 | 2 | 33.3 % |
| 50–80 | 15 | 11 | 10 | 90.9 % |
| 80–1e+09 | 13 | 9 | 8 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.65, %95 1.83, en çok 1.91 (n=20)
- PnP: medyan 2.02, %95 2.80, en çok 3.08 (n=20)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.70, %95 2.51, en çok 2.66 (n=20)
- PnP GERÇEK pozla: medyan 0.73, %95 1.71, en çok 2.04 (n=20)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.94, %95 20.58, en çok 21.18 (n=20)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.16, %95 1.19, en çok 1.19 (n=20) m
- düşey (D): medyan 0.97, %95 0.98, en çok 0.98 (n=20) m
- |roll|: medyan 0.08, %95 0.12, en çok 0.12 (n=20)°
- |pitch|: medyan 0.45, %95 0.48, en çok 0.49 (n=20)°
- |yaw|: medyan 1.00, %95 1.08, en çok 1.09 (n=20)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.81 | 7.82 | 0.23 |
| 54 | 20 | 1.66 | 6.06 | 0.27 |
| 108 | 20 | 1.66 | 6.06 | 0.27 |
| 161 | 20 | 1.66 | 6.06 | 0.27 |
| 214 | 20 | 1.66 | 6.06 | 0.27 |

- Son rapor hatası: **1.66 m** (σ95 6.06 m, 20 gözlem); raporların %100'inde hata ≤ σ95
