# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t16/aruco_log_uav1

- Gerçek hedef: ENU (-354.0503, 303.2642) → (47.4006987, 8.5414734); geolocator NED (103.65, 594.31, -1.32); EKF origin 47.3997668, 8.5335771, -1.27 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t16/senaryo.json (yaw 150.1°); gz→NED dönüşümü wgs84
- Kare: 3447 işlenen, 2467 beklenen (marker tam görüntüde), 15 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -10 ms (medyan fark 0.15 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2426 | 0 | 0.0 % |
| 25–30 | 21 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 5 | 0 | 0.0 % |
| 35–40 | 19 | 4 | 0 | 0.0 % |
| 40–50 | 17 | 6 | 1 | 16.7 % |
| 50–80 | 16 | 10 | 9 | 90.0 % |
| 80–1e+09 | 13 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.31, %95 0.79, en çok 1.10 (n=15)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 2.26, %95 2.44, en çok 2.47 (n=15)
- PnP GERÇEK pozla: medyan 0.79, %95 1.42, en çok 1.85 (n=15)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.94, %95 20.55, en çok 20.64 (n=15)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.22, %95 0.23, en çok 0.23 (n=15) m
- düşey (D): medyan 1.77, %95 1.80, en çok 1.80 (n=15) m
- |roll|: medyan 0.24, %95 0.25, en çok 0.25 (n=15)°
- |pitch|: medyan 0.60, %95 0.60, en çok 0.60 (n=15)°
- |yaw|: medyan 0.18, %95 0.19, en çok 0.19 (n=15)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 1.10 | 5.73 | 0.19 |
| 57 | 15 | 0.30 | 4.35 | 0.07 |
| 114 | 15 | 0.30 | 4.35 | 0.07 |
| 170 | 15 | 0.30 | 4.35 | 0.07 |
| 226 | 15 | 0.30 | 4.35 | 0.07 |

- Son rapor hatası: **0.30 m** (σ95 4.35 m, 15 gözlem); raporların %100'inde hata ≤ σ95
