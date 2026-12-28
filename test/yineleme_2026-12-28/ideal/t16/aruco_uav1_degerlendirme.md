# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t16/aruco_log_uav1

- Gerçek hedef: ENU (-354.0503, 303.2642) → (47.4006987, 8.5414734); geolocator NED (103.39, 594.16, 0.14); EKF origin 47.3997692, 8.5335791, 0.19 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t16/senaryo.json (yaw 150.1°); gz→NED dönüşümü wgs84
- Kare: 3351 işlenen, 2371 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2332 | 0 | 0.0 % |
| 25–30 | 24 | 9 | 0 | 0.0 % |
| 30–35 | 22 | 4 | 1 | 25.0 % |
| 35–40 | 21 | 3 | 2 | 66.7 % |
| 40–50 | 20 | 7 | 6 | 85.7 % |
| 50–80 | 18 | 12 | 12 | 100.0 % |
| 80–1e+09 | 17 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.80, %95 1.44, en çok 1.69 (n=25)
- PnP: medyan 1.05, %95 3.14, en çok 6.42 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.24, %95 0.35, en çok 0.37 (n=25)
- PnP GERÇEK pozla: medyan 1.09, %95 3.62, en çok 7.13 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.92, %95 2.41, en çok 2.93 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.04, en çok 0.04 (n=25) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.02 (n=25) m
- |roll|: medyan 0.06, %95 0.08, en çok 0.08 (n=25)°
- |pitch|: medyan 0.51, %95 0.51, en çok 0.51 (n=25)°
- |yaw|: medyan 0.25, %95 0.26, en çok 0.26 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 1.69 | 8.80 | 0.19 |
| 60 | 25 | 0.68 | 1.99 | 0.34 |
| 119 | 25 | 0.68 | 1.99 | 0.34 |
| 178 | 25 | 0.68 | 1.99 | 0.34 |
| 236 | 25 | 0.68 | 1.99 | 0.34 |

- Son rapor hatası: **0.68 m** (σ95 1.99 m, 25 gözlem); raporların %100'inde hata ≤ σ95
