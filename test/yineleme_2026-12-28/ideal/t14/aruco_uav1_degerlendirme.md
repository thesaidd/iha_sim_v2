# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t14/aruco_log_uav1

- Gerçek hedef: ENU (-390.8287, 350.8345) → (47.4011265, 8.5409862); geolocator NED (150.94, 557.52, 0.20); EKF origin 47.3997693, 8.5335786, 0.25 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t14/senaryo.json (yaw -125.3°); gz→NED dönüşümü wgs84
- Kare: 3476 işlenen, 2098 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2058 | 0 | 0.0 % |
| 25–30 | 24 | 11 | 0 | 0.0 % |
| 30–35 | 22 | 5 | 0 | 0.0 % |
| 35–40 | 22 | 3 | 2 | 66.7 % |
| 40–50 | 20 | 8 | 8 | 100.0 % |
| 50–80 | 18 | 8 | 8 | 100.0 % |
| 80–1e+09 | 17 | 5 | 4 | 80.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.19, %95 0.42, en çok 0.47 (n=22)
- PnP: medyan 0.98, %95 2.55, en çok 2.87 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.40, %95 0.49, en çok 0.51 (n=22)
- PnP GERÇEK pozla: medyan 1.22, %95 3.09, en çok 3.50 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.13, %95 2.27, en çok 2.51 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.07, en çok 0.07 (n=22) m
- düşey (D): medyan 0.01, %95 0.04, en çok 0.04 (n=22) m
- |roll|: medyan 0.16, %95 0.16, en çok 0.17 (n=22)°
- |pitch|: medyan 0.26, %95 0.26, en çok 0.27 (n=22)°
- |yaw|: medyan 0.11, %95 0.11, en çok 0.11 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.47 | 8.29 | 0.06 |
| 59 | 22 | 0.14 | 2.01 | 0.07 |
| 117 | 22 | 0.14 | 2.01 | 0.07 |
| 175 | 22 | 0.14 | 2.01 | 0.07 |
| 232 | 22 | 0.14 | 2.01 | 0.07 |

- Son rapor hatası: **0.14 m** (σ95 2.01 m, 22 gözlem); raporların %100'inde hata ≤ σ95
