# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t3/aruco_log_uav1

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (116.91, 575.13, 1.37); EKF origin 47.3997566, 8.5335702, 1.42 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3403 işlenen, 2383 beklenen (marker tam görüntüde), 17 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -100 ms (medyan fark 1.21 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2339 | 0 | 0.0 % |
| 25–30 | 22 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 5 | 0 | 0.0 % |
| 35–40 | 18 | 5 | 0 | 0.0 % |
| 40–50 | 17 | 7 | 2 | 28.6 % |
| 50–80 | 15 | 9 | 8 | 88.9 % |
| 80–1e+09 | 13 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.13, %95 1.23, en çok 1.26 (n=17)
- PnP: medyan 0.80, %95 1.37, en çok 1.46 (n=17)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.90, %95 5.36, en çok 5.42 (n=17)
- PnP GERÇEK pozla: medyan 0.80, %95 1.79, en çok 1.84 (n=17)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.32, %95 20.85, en çok 20.92 (n=17)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.75, %95 1.76, en çok 1.77 (n=17) m
- düşey (D): medyan 1.69, %95 1.70, en çok 1.71 (n=17) m
- |roll|: medyan 0.22, %95 0.23, en çok 0.23 (n=17)°
- |pitch|: medyan 0.24, %95 0.24, en çok 0.24 (n=17)°
- |yaw|: medyan 0.70, %95 0.71, en çok 0.71 (n=17)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.14 | 8.63 | 0.13 |
| 55 | 17 | 1.12 | 6.37 | 0.18 |
| 110 | 17 | 1.12 | 6.37 | 0.18 |
| 165 | 17 | 1.12 | 6.37 | 0.18 |
| 219 | 17 | 1.12 | 6.37 | 0.18 |

- Son rapor hatası: **1.12 m** (σ95 6.37 m, 17 gözlem); raporların %100'inde hata ≤ σ95
