# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t3/aruco_log_uav1

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (115.49, 574.48, 0.18); EKF origin 47.3997693, 8.5335788, 0.23 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3572 işlenen, 2158 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2120 | 0 | 0.0 % |
| 25–30 | 25 | 6 | 0 | 0.0 % |
| 30–35 | 23 | 7 | 1 | 14.3 % |
| 35–40 | 23 | 3 | 0 | 0.0 % |
| 40–50 | 21 | 8 | 8 | 100.0 % |
| 50–80 | 19 | 10 | 10 | 100.0 % |
| 80–1e+09 | 17 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.09, %95 1.53, en çok 2.05 (n=23)
- PnP: medyan 1.34, %95 2.03, en çok 2.27 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.33, %95 0.43, en çok 0.47 (n=23)
- PnP GERÇEK pozla: medyan 1.24, %95 2.38, en çok 2.48 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.90, %95 2.23, en çok 2.45 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.07 (n=23) m
- düşey (D): medyan 0.01, %95 0.01, en çok 0.02 (n=23) m
- |roll|: medyan 0.19, %95 0.19, en çok 0.20 (n=23)°
- |pitch|: medyan 0.17, %95 0.19, en çok 0.19 (n=23)°
- |yaw|: medyan 1.02, %95 1.02, en çok 1.02 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.05 | 9.22 | 0.22 |
| 59 | 23 | 1.01 | 1.98 | 0.51 |
| 117 | 23 | 1.01 | 1.98 | 0.51 |
| 175 | 23 | 1.01 | 1.98 | 0.51 |
| 233 | 23 | 1.01 | 1.98 | 0.51 |

- Son rapor hatası: **1.01 m** (σ95 1.98 m, 23 gözlem); raporların %100'inde hata ≤ σ95
