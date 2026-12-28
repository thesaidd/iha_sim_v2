# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t14/aruco_log_uav1

- Gerçek hedef: ENU (-390.8287, 350.8345) → (47.4011265, 8.5409862); geolocator NED (150.48, 557.34, 2.03); EKF origin 47.3997735, 8.5335809, 2.08 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t14/senaryo.json (yaw -125.3°); gz→NED dönüşümü wgs84
- Kare: 2901 işlenen, 1649 beklenen (marker tam görüntüde), 16 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +60 ms (medyan fark 0.46 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1603 | 0 | 0.0 % |
| 25–30 | 22 | 10 | 0 | 0.0 % |
| 30–35 | 20 | 8 | 0 | 0.0 % |
| 35–40 | 19 | 5 | 0 | 0.0 % |
| 40–50 | 18 | 7 | 1 | 14.3 % |
| 50–80 | 16 | 9 | 8 | 88.9 % |
| 80–1e+09 | 14 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.29, %95 1.94, en çok 2.21 (n=16)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 5.00, %95 6.55, en çok 7.08 (n=16)
- PnP GERÇEK pozla: medyan 0.67, %95 1.48, en çok 1.69 (n=16)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.27, %95 20.07, en çok 20.30 (n=16)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.88, %95 0.91, en çok 0.92 (n=16) m
- düşey (D): medyan 2.03, %95 2.05, en çok 2.05 (n=16) m
- |roll|: medyan 0.36, %95 0.37, en çok 0.38 (n=16)°
- |pitch|: medyan 0.34, %95 0.34, en çok 0.34 (n=16)°
- |yaw|: medyan 0.87, %95 0.89, en çok 0.89 (n=16)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.94 | 5.04 | 0.38 |
| 56 | 16 | 1.33 | 4.31 | 0.31 |
| 111 | 16 | 1.33 | 4.31 | 0.31 |
| 166 | 16 | 1.33 | 4.31 | 0.31 |
| 220 | 16 | 1.33 | 4.31 | 0.31 |

- Son rapor hatası: **1.33 m** (σ95 4.31 m, 16 gözlem); raporların %100'inde hata ≤ σ95
