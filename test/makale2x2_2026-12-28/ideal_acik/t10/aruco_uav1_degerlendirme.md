# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t10/aruco_log_uav1

- Gerçek hedef: ENU (-329.9388, 295.1947) → (47.4006261, 8.5417929); geolocator NED (95.34, 618.21, 0.09); EKF origin 47.3997689, 8.5335790, 0.14 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t10/senaryo.json (yaw -151.9°); gz→NED dönüşümü wgs84
- Kare: 3265 işlenen, 2355 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2314 | 0 | 0.0 % |
| 25–30 | 25 | 11 | 0 | 0.0 % |
| 30–35 | 23 | 7 | 0 | 0.0 % |
| 35–40 | 21 | 4 | 3 | 75.0 % |
| 40–50 | 20 | 5 | 5 | 100.0 % |
| 50–80 | 18 | 8 | 8 | 100.0 % |
| 80–1e+09 | 16 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.14, %95 2.77, en çok 2.90 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.13, %95 0.21, en çok 0.21 (n=22)
- PnP GERÇEK pozla: medyan 1.09, %95 3.06, en çok 3.15 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.83, %95 2.10, en çok 2.44 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.05, en çok 0.05 (n=22) m
- düşey (D): medyan 0.03, %95 0.04, en çok 0.05 (n=22) m
- |roll|: medyan 0.07, %95 0.08, en çok 0.08 (n=22)°
- |pitch|: medyan 0.64, %95 0.66, en çok 0.66 (n=22)°
- |yaw|: medyan 0.32, %95 0.37, en çok 0.37 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 2.38 | 2.13 | 1.12 |
| 60 | 22 | 1.23 | 1.23 | 1.00 |
| 120 | 22 | 1.23 | 1.23 | 1.00 |
| 180 | 22 | 1.23 | 1.23 | 1.00 |
| 239 | 22 | 1.23 | 1.23 | 1.00 |

- Son rapor hatası: **1.23 m** (σ95 1.23 m, 22 gözlem); raporların %98'inde hata ≤ σ95
