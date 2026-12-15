# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t3/aruco_log_uav1

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (115.49, 574.48, 0.18); EKF origin 47.3997693, 8.5335788, 0.23 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3908 işlenen, 2450 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.02 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2411 | 0 | 0.0 % |
| 25–30 | 25 | 10 | 0 | 0.0 % |
| 30–35 | 23 | 5 | 0 | 0.0 % |
| 35–40 | 22 | 5 | 2 | 40.0 % |
| 40–50 | 21 | 4 | 4 | 100.0 % |
| 50–80 | 19 | 10 | 10 | 100.0 % |
| 80–1e+09 | 17 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.68, %95 1.03, en çok 1.05 (n=21)
- PnP: medyan 0.80, %95 1.82, en çok 3.55 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.31, %95 0.41, en çok 0.42 (n=21)
- PnP GERÇEK pozla: medyan 1.00, %95 2.50, en çok 4.25 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.90, %95 2.07, en çok 2.76 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.02, %95 0.05, en çok 0.05 (n=21) m
- düşey (D): medyan 0.00, %95 0.02, en çok 0.03 (n=21) m
- |roll|: medyan 0.16, %95 0.16, en çok 0.16 (n=21)°
- |pitch|: medyan 0.16, %95 0.16, en çok 0.16 (n=21)°
- |yaw|: medyan 0.37, %95 0.38, en çok 0.38 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.01 | 4.37 | 0.23 |
| 54 | 21 | 0.62 | 1.95 | 0.32 |
| 107 | 21 | 0.62 | 1.95 | 0.32 |
| 160 | 21 | 0.62 | 1.95 | 0.32 |
| 213 | 21 | 0.62 | 1.95 | 0.32 |

- Son rapor hatası: **0.62 m** (σ95 1.95 m, 21 gözlem); raporların %100'inde hata ≤ σ95
