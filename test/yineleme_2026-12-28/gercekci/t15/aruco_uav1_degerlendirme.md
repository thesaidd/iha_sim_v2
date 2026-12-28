# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t15/aruco_log_uav1

- Gerçek hedef: ENU (-354.21, 453.0179) → (47.4020456, 8.5414712); geolocator NED (251.95, 594.12, -1.13); EKF origin 47.3997800, 8.5335772, -1.08 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t15/senaryo.json (yaw -95.0°); gz→NED dönüşümü wgs84
- Kare: 2843 işlenen, 552 beklenen (marker tam görüntüde), 20 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +60 ms (medyan fark 0.36 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 33 | 507 | 0 | 0.0 % |
| 25–30 | 23 | 10 | 0 | 0.0 % |
| 30–35 | 21 | 6 | 0 | 0.0 % |
| 35–40 | 20 | 3 | 0 | 0.0 % |
| 40–50 | 18 | 7 | 2 | 28.6 % |
| 50–80 | 16 | 12 | 12 | 100.0 % |
| 80–1e+09 | 14 | 7 | 6 | 85.7 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.52, %95 2.27, en çok 4.83 (n=20)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.68, %95 1.81, en çok 1.82 (n=20)
- PnP GERÇEK pozla: medyan 0.84, %95 1.82, en çok 4.62 (n=20)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.12, %95 20.74, en çok 21.09 (n=20)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.83, %95 0.85, en çok 0.85 (n=20) m
- düşey (D): medyan 1.82, %95 1.85, en çok 1.86 (n=20) m
- |roll|: medyan 0.78, %95 0.79, en çok 0.79 (n=20)°
- |pitch|: medyan 0.32, %95 0.34, en çok 0.34 (n=20)°
- |yaw|: medyan 0.03, %95 0.03, en çok 0.03 (n=20)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 4.83 | 6.36 | 0.76 |
| 58 | 20 | 1.62 | 4.44 | 0.36 |
| 116 | 20 | 1.62 | 4.44 | 0.36 |
| 173 | 20 | 1.62 | 4.44 | 0.36 |
| 230 | 20 | 1.62 | 4.44 | 0.36 |

- Son rapor hatası: **1.62 m** (σ95 4.44 m, 20 gözlem); raporların %100'inde hata ≤ σ95
