# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t2/aruco_log_uav1

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (248.04, 557.29, 0.14); EKF origin 47.3997690, 8.5335785, 0.19 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3230 işlenen, 653 beklenen (marker tam görüntüde), 15 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 30 | 620 | 0 | 0.0 % |
| 25–30 | 25 | 9 | 0 | 0.0 % |
| 30–35 | 23 | 6 | 0 | 0.0 % |
| 35–40 | 22 | 2 | 0 | 0.0 % |
| 40–50 | 20 | 7 | 7 | 100.0 % |
| 50–80 | 19 | 7 | 7 | 100.0 % |
| 80–1e+09 | 16 | 2 | 1 | 50.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.25, %95 1.70, en çok 1.80 (n=15)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.32, %95 0.38, en çok 0.40 (n=15)
- PnP GERÇEK pozla: medyan 1.42, %95 2.04, en çok 2.17 (n=15)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.42, %95 2.89, en çok 3.31 (n=15)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.10, en çok 0.10 (n=15) m
- düşey (D): medyan 0.05, %95 0.06, en çok 0.06 (n=15) m
- |roll|: medyan 0.61, %95 0.61, en çok 0.61 (n=15)°
- |pitch|: medyan 0.32, %95 0.35, en çok 0.35 (n=15)°
- |yaw|: medyan 0.13, %95 0.14, en çok 0.15 (n=15)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.64 | 2.01 | 0.82 |
| 60 | 15 | 1.20 | 1.34 | 0.90 |
| 120 | 15 | 1.20 | 1.34 | 0.90 |
| 179 | 15 | 1.20 | 1.34 | 0.90 |
| 238 | 15 | 1.20 | 1.34 | 0.90 |

- Son rapor hatası: **1.20 m** (σ95 1.34 m, 15 gözlem); raporların %100'inde hata ≤ σ95
