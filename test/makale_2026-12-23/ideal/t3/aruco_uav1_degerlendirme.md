# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t3/aruco_log_uav1

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (115.48, 574.49, 0.12); EKF origin 47.3997695, 8.5335786, 0.17 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3513 işlenen, 2507 beklenen (marker tam görüntüde), 15 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2473 | 0 | 0.0 % |
| 25–30 | 24 | 7 | 0 | 0.0 % |
| 30–35 | 23 | 7 | 0 | 0.0 % |
| 35–40 | 21 | 5 | 1 | 20.0 % |
| 40–50 | 20 | 5 | 4 | 80.0 % |
| 50–80 | 19 | 6 | 6 | 100.0 % |
| 80–1e+09 | 17 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.23, %95 0.27, en çok 0.28 (n=15)
- PnP: medyan 0.97, %95 1.90, en çok 2.25 (n=15)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.22, %95 0.29, en çok 0.32 (n=15)
- PnP GERÇEK pozla: medyan 1.11, %95 2.30, en çok 2.70 (n=15)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.95, %95 2.19, en çok 2.27 (n=15)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.03, en çok 0.03 (n=15) m
- düşey (D): medyan 0.05, %95 0.06, en çok 0.06 (n=15) m
- |roll|: medyan 0.05, %95 0.05, en çok 0.05 (n=15)°
- |pitch|: medyan 0.11, %95 0.13, en çok 0.13 (n=15)°
- |yaw|: medyan 0.21, %95 0.24, en çok 0.25 (n=15)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 0.26 | 4.31 | 0.06 |
| 56 | 15 | 0.22 | 2.17 | 0.10 |
| 112 | 15 | 0.22 | 2.17 | 0.10 |
| 168 | 15 | 0.22 | 2.17 | 0.10 |
| 223 | 15 | 0.22 | 2.17 | 0.10 |

- Son rapor hatası: **0.22 m** (σ95 2.17 m, 15 gözlem); raporların %100'inde hata ≤ σ95
