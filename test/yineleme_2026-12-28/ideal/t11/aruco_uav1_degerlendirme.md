# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t11/aruco_log_uav1

- Gerçek hedef: ENU (-384.5644, 300.5132) → (47.4006739, 8.5410692); geolocator NED (100.64, 563.77, 0.18); EKF origin 47.3997691, 8.5335787, 0.23 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t11/senaryo.json (yaw -27.3°); gz→NED dönüşümü wgs84
- Kare: 4188 işlenen, 2780 beklenen (marker tam görüntüde), 24 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2739 | 0 | 0.0 % |
| 25–30 | 24 | 10 | 0 | 0.0 % |
| 30–35 | 23 | 7 | 3 | 42.9 % |
| 35–40 | 21 | 5 | 2 | 40.0 % |
| 40–50 | 20 | 5 | 5 | 100.0 % |
| 50–80 | 18 | 9 | 9 | 100.0 % |
| 80–1e+09 | 17 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.94, %95 1.65, en çok 1.68 (n=24)
- PnP: medyan 0.88, %95 3.27, en çok 4.78 (n=24)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.34, %95 0.49, en çok 0.50 (n=24)
- PnP GERÇEK pozla: medyan 1.03, %95 4.65, en çok 5.78 (n=24)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.94, %95 2.37, en çok 2.43 (n=24)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.03, en çok 0.04 (n=24) m
- düşey (D): medyan 0.02, %95 0.05, en çok 0.05 (n=24) m
- |roll|: medyan 0.47, %95 0.48, en çok 0.48 (n=24)°
- |pitch|: medyan 0.28, %95 0.29, en çok 0.29 (n=24)°
- |yaw|: medyan 0.81, %95 0.83, en çok 0.84 (n=24)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.64 | 5.35 | 0.31 |
| 60 | 24 | 0.84 | 1.99 | 0.42 |
| 119 | 24 | 0.84 | 1.99 | 0.42 |
| 178 | 24 | 0.84 | 1.99 | 0.42 |
| 237 | 24 | 0.84 | 1.99 | 0.42 |

- Son rapor hatası: **0.84 m** (σ95 1.99 m, 24 gözlem); raporların %100'inde hata ≤ σ95
