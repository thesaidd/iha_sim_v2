# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gnss_gezinme_2026-12-28/kapali/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (181.42, 559.63, 0.93); EKF origin 47.3997571, 8.5335662, 0.98 m; senaryo /home/bap/sim/iha_sim_v2/test/gnss_gezinme_2026-12-28/kapali/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2551 işlenen, 1638 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -90 ms (medyan fark 0.82 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1592 | 0 | 0.0 % |
| 25–30 | 21 | 12 | 0 | 0.0 % |
| 30–35 | 19 | 4 | 0 | 0.0 % |
| 35–40 | 18 | 5 | 0 | 0.0 % |
| 40–50 | 17 | 5 | 0 | 0.0 % |
| 50–80 | 15 | 11 | 10 | 90.9 % |
| 80–1e+09 | 13 | 9 | 8 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.17, %95 1.41, en çok 1.42 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 2.82, %95 3.85, en çok 4.01 (n=18)
- PnP GERÇEK pozla: medyan 0.73, %95 1.64, en çok 2.07 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.03, %95 20.59, en çok 20.66 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.36, %95 1.38, en çok 1.38 (n=18) m
- düşey (D): medyan 0.94, %95 0.97, en çok 0.98 (n=18) m
- |roll|: medyan 0.23, %95 0.25, en çok 0.25 (n=18)°
- |pitch|: medyan 0.22, %95 0.23, en çok 0.23 (n=18)°
- |yaw|: medyan 0.61, %95 0.66, en çok 0.67 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.01 | 4.89 | 0.21 |
| 60 | 18 | 1.12 | 4.30 | 0.26 |
| 120 | 18 | 1.12 | 4.30 | 0.26 |
| 179 | 18 | 1.12 | 4.30 | 0.26 |
| 238 | 18 | 1.12 | 4.30 | 0.26 |

- Son rapor hatası: **1.12 m** (σ95 4.30 m, 18 gözlem); raporların %100'inde hata ≤ σ95
