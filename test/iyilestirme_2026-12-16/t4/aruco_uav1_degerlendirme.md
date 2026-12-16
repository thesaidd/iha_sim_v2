# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t4/aruco_log_uav1

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (197.92, 615.82, 1.15); EKF origin 47.3997598, 8.5335685, 1.20 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2820 işlenen, 1435 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -60 ms (medyan fark 0.52 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1392 | 0 | 0.0 % |
| 25–30 | 22 | 9 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 19 | 5 | 0 | 0.0 % |
| 40–50 | 18 | 4 | 2 | 50.0 % |
| 50–80 | 16 | 10 | 9 | 90.0 % |
| 80–1e+09 | 14 | 8 | 7 | 87.5 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.04, %95 2.59, en çok 2.65 (n=18)
- PnP: medyan 0.50, %95 0.67, en çok 0.97 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.32, %95 4.35, en çok 4.45 (n=18)
- PnP GERÇEK pozla: medyan 0.80, %95 1.67, en çok 2.06 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.34, %95 21.07, en çok 21.08 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.91, %95 0.92, en çok 0.92 (n=18) m
- düşey (D): medyan 0.93, %95 0.96, en çok 0.96 (n=18) m
- |roll|: medyan 0.15, %95 0.19, en çok 0.19 (n=18)°
- |pitch|: medyan 0.05, %95 0.07, en çok 0.07 (n=18)°
- |yaw|: medyan 0.62, %95 0.66, en çok 0.67 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.65 | 9.82 | 0.27 |
| 57 | 18 | 1.83 | 6.01 | 0.30 |
| 114 | 18 | 1.83 | 6.01 | 0.30 |
| 171 | 18 | 1.83 | 6.01 | 0.30 |
| 227 | 18 | 1.83 | 6.01 | 0.30 |

- Son rapor hatası: **1.83 m** (σ95 6.01 m, 18 gözlem); raporların %100'inde hata ≤ σ95
