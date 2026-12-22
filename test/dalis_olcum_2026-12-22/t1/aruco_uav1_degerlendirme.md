# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/dalis_olcum_2026-12-22/t1/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (181.17, 559.13, 1.58); EKF origin 47.3997594, 8.5335729, 1.63 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/dalis_olcum_2026-12-22/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2764 işlenen, 1783 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -50 ms (medyan fark 0.47 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1742 | 0 | 0.0 % |
| 25–30 | 22 | 9 | 0 | 0.0 % |
| 30–35 | 20 | 5 | 0 | 0.0 % |
| 35–40 | 19 | 2 | 0 | 0.0 % |
| 40–50 | 17 | 8 | 2 | 25.0 % |
| 50–80 | 15 | 9 | 9 | 100.0 % |
| 80–1e+09 | 13 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.59, %95 0.92, en çok 0.99 (n=19)
- PnP: medyan 0.46, %95 0.73, en çok 1.04 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 4.35, %95 5.97, en çok 6.32 (n=19)
- PnP GERÇEK pozla: medyan 0.73, %95 1.74, en çok 2.06 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.44, %95 21.08, en çok 21.09 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.84, %95 0.85, en çok 0.85 (n=19) m
- düşey (D): medyan 1.91, %95 1.92, en çok 1.92 (n=19) m
- |roll|: medyan 0.01, %95 0.01, en çok 0.01 (n=19)°
- |pitch|: medyan 0.07, %95 0.09, en çok 0.09 (n=19)°
- |yaw|: medyan 0.44, %95 0.44, en çok 0.44 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 0.91 | 8.25 | 0.11 |
| 56 | 19 | 0.61 | 6.29 | 0.10 |
| 112 | 19 | 0.61 | 6.29 | 0.10 |
| 168 | 19 | 0.61 | 6.29 | 0.10 |
| 223 | 19 | 0.61 | 6.29 | 0.10 |

- Son rapor hatası: **0.61 m** (σ95 6.29 m, 19 gözlem); raporların %100'inde hata ≤ σ95
