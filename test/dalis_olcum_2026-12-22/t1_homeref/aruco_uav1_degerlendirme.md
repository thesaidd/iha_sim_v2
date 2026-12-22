# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/dalis_olcum_2026-12-22/t1_homeref/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (180.05, 558.97, 2.44); EKF origin 47.3997694, 8.5335750, 2.49 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/dalis_olcum_2026-12-22/t1_homeref/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3015 işlenen, 1985 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1937 | 0 | 0.0 % |
| 25–30 | 23 | 11 | 0 | 0.0 % |
| 30–35 | 21 | 6 | 0 | 0.0 % |
| 35–40 | 19 | 7 | 0 | 0.0 % |
| 40–50 | 18 | 6 | 2 | 33.3 % |
| 50–80 | 16 | 11 | 10 | 90.9 % |
| 80–1e+09 | 14 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.12, %95 3.20, en çok 3.36 (n=19)
- PnP: medyan 0.68, %95 1.55, en çok 1.86 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 5.79, %95 8.18, en çok 8.46 (n=19)
- PnP GERÇEK pozla: medyan 0.71, %95 1.76, en çok 2.14 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.97, %95 21.09, en çok 21.12 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.08, en çok 0.09 (n=19) m
- düşey (D): medyan 1.69, %95 1.71, en çok 1.71 (n=19) m
- |roll|: medyan 0.17, %95 0.18, en çok 0.18 (n=19)°
- |pitch|: medyan 0.18, %95 0.18, en çok 0.18 (n=19)°
- |yaw|: medyan 0.47, %95 0.47, en çok 0.47 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 3.16 | 8.25 | 0.38 |
| 57 | 19 | 1.99 | 6.03 | 0.33 |
| 114 | 19 | 1.99 | 6.03 | 0.33 |
| 170 | 19 | 1.99 | 6.03 | 0.33 |
| 226 | 19 | 1.99 | 6.03 | 0.33 |

- Son rapor hatası: **1.99 m** (σ95 6.03 m, 19 gözlem); raporların %100'inde hata ≤ σ95
