# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t5/aruco_log_uav1

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (157.22, 512.97, 1.87); EKF origin 47.3997600, 8.5335700, 1.92 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3450 işlenen, 1821 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -70 ms (medyan fark 0.57 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1769 | 0 | 0.0 % |
| 25–30 | 22 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 9 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 17 | 8 | 2 | 25.0 % |
| 50–80 | 15 | 9 | 9 | 100.0 % |
| 80–1e+09 | 13 | 9 | 8 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.80, %95 0.86, en çok 0.87 (n=19)
- PnP: medyan 0.66, %95 0.97, en çok 1.16 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 5.01, %95 6.77, en çok 6.99 (n=19)
- PnP GERÇEK pozla: medyan 0.85, %95 1.96, en çok 2.36 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.13, %95 20.77, en çok 21.03 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.02, %95 1.03, en çok 1.04 (n=19) m
- düşey (D): medyan 2.21, %95 2.26, en çok 2.26 (n=19) m
- |roll|: medyan 0.85, %95 0.85, en çok 0.86 (n=19)°
- |pitch|: medyan 0.26, %95 0.27, en çok 0.27 (n=19)°
- |yaw|: medyan 0.05, %95 0.06, en çok 0.06 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 0.78 | 8.00 | 0.10 |
| 53 | 19 | 0.79 | 6.32 | 0.12 |
| 105 | 19 | 0.79 | 6.32 | 0.12 |
| 157 | 19 | 0.79 | 6.32 | 0.12 |
| 209 | 19 | 0.79 | 6.32 | 0.12 |

- Son rapor hatası: **0.79 m** (σ95 6.32 m, 19 gözlem); raporların %100'inde hata ≤ σ95
