# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t4/aruco_log_uav1

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (196.85, 615.05, 0.12); EKF origin 47.3997694, 8.5335787, 0.17 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2766 işlenen, 1687 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1650 | 0 | 0.0 % |
| 25–30 | 23 | 8 | 0 | 0.0 % |
| 30–35 | 22 | 4 | 0 | 0.0 % |
| 35–40 | 21 | 5 | 4 | 80.0 % |
| 40–50 | 20 | 6 | 5 | 83.3 % |
| 50–80 | 18 | 9 | 9 | 100.0 % |
| 80–1e+09 | 16 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.91, %95 1.73, en çok 1.89 (n=23)
- PnP: medyan 0.99, %95 2.76, en çok 3.23 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.20, %95 0.29, en çok 0.29 (n=23)
- PnP GERÇEK pozla: medyan 1.04, %95 3.23, en çok 3.77 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.20, %95 2.46, en çok 2.51 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.05, en çok 0.05 (n=23) m
- düşey (D): medyan 0.01, %95 0.03, en çok 0.03 (n=23) m
- |roll|: medyan 0.28, %95 0.29, en çok 0.29 (n=23)°
- |pitch|: medyan 0.59, %95 0.60, en çok 0.60 (n=23)°
- |yaw|: medyan 0.23, %95 0.25, en çok 0.25 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 1.60 | 3.90 | 0.41 |
| 60 | 23 | 0.81 | 2.04 | 0.40 |
| 120 | 23 | 0.81 | 2.04 | 0.40 |
| 179 | 23 | 0.81 | 2.04 | 0.40 |
| 238 | 23 | 0.81 | 2.04 | 0.40 |

- Son rapor hatası: **0.81 m** (σ95 2.04 m, 23 gözlem); raporların %100'inde hata ≤ σ95
