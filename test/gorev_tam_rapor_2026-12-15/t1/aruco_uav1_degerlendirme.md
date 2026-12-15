# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t1_gorsel/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (180.09, 558.71, 0.15); EKF origin 47.3997691, 8.5335785, 0.20 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t1_gorsel/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 1952 işlenen, 1361 beklenen (marker tam görüntüde), 14 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1339 | 0 | 0.0 % |
| 25–30 | 25 | 3 | 0 | 0.0 % |
| 30–35 | 23 | 3 | 0 | 0.0 % |
| 35–40 | 22 | 3 | 1 | 33.3 % |
| 40–50 | 21 | 4 | 4 | 100.0 % |
| 50–80 | 19 | 6 | 6 | 100.0 % |
| 80–1e+09 | 17 | 3 | 3 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.15, %95 1.66, en çok 1.68 (n=14)
- PnP: medyan 1.01, %95 1.91, en çok 2.39 (n=14)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.28, %95 0.35, en çok 0.35 (n=14)
- PnP GERÇEK pozla: medyan 1.04, %95 2.32, en çok 2.86 (n=14)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.24, %95 2.50, en çok 2.73 (n=14)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.07, en çok 0.07 (n=14) m
- düşey (D): medyan 0.03, %95 0.05, en çok 0.05 (n=14) m
- |roll|: medyan 0.02, %95 0.02, en çok 0.03 (n=14)°
- |pitch|: medyan 0.32, %95 0.33, en çok 0.33 (n=14)°
- |yaw|: medyan 0.78, %95 0.80, en çok 0.80 (n=14)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.65 | 4.60 | 0.36 |
| 57 | 14 | 1.00 | 2.10 | 0.48 |
| 113 | 14 | 1.00 | 2.10 | 0.48 |
| 169 | 14 | 1.00 | 2.10 | 0.48 |
| 225 | 14 | 1.00 | 2.10 | 0.48 |

- Son rapor hatası: **1.00 m** (σ95 2.10 m, 14 gözlem); raporların %100'inde hata ≤ σ95
