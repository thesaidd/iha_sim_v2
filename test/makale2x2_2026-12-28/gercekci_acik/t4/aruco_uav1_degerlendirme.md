# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t4/aruco_log_uav1

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (196.77, 614.39, 1.71); EKF origin 47.3997701, 8.5335875, 1.76 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2498 işlenen, 1436 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +40 ms (medyan fark 0.31 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1395 | 0 | 0.0 % |
| 25–30 | 22 | 8 | 0 | 0.0 % |
| 30–35 | 20 | 6 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 17 | 5 | 2 | 40.0 % |
| 50–80 | 16 | 10 | 10 | 100.0 % |
| 80–1e+09 | 14 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.49, %95 2.21, en çok 2.32 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 4.65, %95 5.90, en çok 6.01 (n=18)
- PnP GERÇEK pozla: medyan 0.75, %95 1.62, en çok 1.75 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.56, %95 20.81, en çok 20.95 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.55, %95 0.57, en çok 0.57 (n=18) m
- düşey (D): medyan 1.21, %95 1.22, en çok 1.22 (n=18) m
- |roll|: medyan 0.06, %95 0.09, en çok 0.09 (n=18)°
- |pitch|: medyan 0.50, %95 0.51, en çok 0.51 (n=18)°
- |yaw|: medyan 0.72, %95 0.73, en çok 0.73 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 2.23 | 5.07 | 0.44 |
| 57 | 18 | 1.50 | 4.36 | 0.34 |
| 113 | 18 | 1.50 | 4.36 | 0.34 |
| 169 | 18 | 1.50 | 4.36 | 0.34 |
| 225 | 18 | 1.50 | 4.36 | 0.34 |

- Son rapor hatası: **1.50 m** (σ95 4.36 m, 18 gözlem); raporların %100'inde hata ≤ σ95
