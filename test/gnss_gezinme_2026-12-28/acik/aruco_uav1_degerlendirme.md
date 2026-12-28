# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gnss_gezinme_2026-12-28/acik/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (179.05, 558.36, -1.90); EKF origin 47.3997785, 8.5335831, -1.85 m; senaryo /home/bap/sim/iha_sim_v2/test/gnss_gezinme_2026-12-28/acik/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2873 işlenen, 1771 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +10 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1723 | 0 | 0.0 % |
| 25–30 | 21 | 10 | 0 | 0.0 % |
| 30–35 | 19 | 6 | 0 | 0.0 % |
| 35–40 | 18 | 6 | 0 | 0.0 % |
| 40–50 | 17 | 5 | 0 | 0.0 % |
| 50–80 | 15 | 11 | 10 | 90.9 % |
| 80–1e+09 | 12 | 10 | 9 | 90.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.68, %95 1.40, en çok 1.44 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.62, %95 4.09, en çok 4.14 (n=19)
- PnP GERÇEK pozla: medyan 0.69, %95 1.50, en çok 1.55 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.87, %95 20.50, en çok 20.63 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.17, %95 0.19, en çok 0.19 (n=19) m
- düşey (D): medyan 1.13, %95 1.15, en çok 1.16 (n=19) m
- |roll|: medyan 0.05, %95 0.06, en çok 0.06 (n=19)°
- |pitch|: medyan 0.05, %95 0.06, en çok 0.06 (n=19)°
- |yaw|: medyan 0.07, %95 0.07, en çok 0.07 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.28 | 4.88 | 0.26 |
| 60 | 19 | 0.66 | 4.23 | 0.16 |
| 119 | 19 | 0.66 | 4.23 | 0.16 |
| 178 | 19 | 0.66 | 4.23 | 0.16 |
| 237 | 19 | 0.66 | 4.23 | 0.16 |

- Son rapor hatası: **0.66 m** (σ95 4.23 m, 19 gözlem); raporların %100'inde hata ≤ σ95
