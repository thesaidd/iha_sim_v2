# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t7/aruco_log_uav1

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (191.62, 631.12, 0.13); EKF origin 47.3997693, 8.5335783, 0.18 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 2887 işlenen, 1958 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1916 | 0 | 0.0 % |
| 25–30 | 24 | 11 | 0 | 0.0 % |
| 30–35 | 22 | 7 | 0 | 0.0 % |
| 35–40 | 21 | 4 | 3 | 75.0 % |
| 40–50 | 19 | 6 | 5 | 83.3 % |
| 50–80 | 18 | 9 | 9 | 100.0 % |
| 80–1e+09 | 16 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.56, %95 0.72, en çok 0.77 (n=22)
- PnP: medyan 0.94, %95 2.52, en çok 2.76 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.25, %95 0.33, en çok 0.40 (n=22)
- PnP GERÇEK pozla: medyan 1.09, %95 3.16, en çok 3.38 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.10, %95 2.33, en çok 2.41 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.09, en çok 0.09 (n=22) m
- düşey (D): medyan 0.04, %95 0.05, en çok 0.05 (n=22) m
- |roll|: medyan 0.01, %95 0.01, en çok 0.02 (n=22)°
- |pitch|: medyan 0.10, %95 0.12, en çok 0.13 (n=22)°
- |yaw|: medyan 0.48, %95 0.51, en çok 0.51 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.77 | 8.12 | 0.10 |
| 60 | 22 | 0.50 | 1.93 | 0.26 |
| 120 | 22 | 0.50 | 1.93 | 0.26 |
| 179 | 22 | 0.50 | 1.93 | 0.26 |
| 238 | 22 | 0.50 | 1.93 | 0.26 |

- Son rapor hatası: **0.50 m** (σ95 1.93 m, 22 gözlem); raporların %100'inde hata ≤ σ95
