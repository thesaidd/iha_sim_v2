# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t1/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (180.07, 558.69, 0.16); EKF origin 47.3997693, 8.5335787, 0.21 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3410 işlenen, 2402 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2368 | 0 | 0.0 % |
| 25–30 | 25 | 7 | 0 | 0.0 % |
| 30–35 | 23 | 7 | 2 | 28.6 % |
| 35–40 | 22 | 2 | 0 | 0.0 % |
| 40–50 | 20 | 5 | 4 | 80.0 % |
| 50–80 | 18 | 8 | 8 | 100.0 % |
| 80–1e+09 | 17 | 5 | 4 | 80.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.45, %95 0.81, en çok 0.88 (n=18)
- PnP: medyan 1.07, %95 2.46, en çok 5.29 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.30, %95 0.44, en çok 0.45 (n=18)
- PnP GERÇEK pozla: medyan 1.12, %95 2.87, en çok 6.03 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.25, %95 2.37, en çok 2.43 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.08, en çok 0.08 (n=18) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.03 (n=18) m
- |roll|: medyan 0.11, %95 0.13, en çok 0.13 (n=18)°
- |pitch|: medyan 0.25, %95 0.26, en çok 0.26 (n=18)°
- |yaw|: medyan 0.36, %95 0.38, en çok 0.38 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.84 | 6.71 | 0.13 |
| 61 | 18 | 0.43 | 2.14 | 0.20 |
| 122 | 18 | 0.43 | 2.14 | 0.20 |
| 183 | 18 | 0.43 | 2.14 | 0.20 |
| 243 | 18 | 0.43 | 2.14 | 0.20 |

- Son rapor hatası: **0.43 m** (σ95 2.14 m, 18 gözlem); raporların %100'inde hata ≤ σ95
