# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t2/aruco_log_uav1

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (249.45, 558.64, -0.94); EKF origin 47.3997563, 8.5335605, -0.89 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3452 işlenen, 834 beklenen (marker tam görüntüde), 26 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -130 ms (medyan fark 0.84 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 23 | 779 | 0 | 0.0 % |
| 25–30 | 23 | 10 | 0 | 0.0 % |
| 30–35 | 21 | 9 | 0 | 0.0 % |
| 35–40 | 20 | 5 | 1 | 20.0 % |
| 40–50 | 18 | 9 | 3 | 33.3 % |
| 50–80 | 16 | 13 | 13 | 100.0 % |
| 80–1e+09 | 14 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.98, %95 5.55, en çok 6.58 (n=26)
- PnP: medyan 1.56, %95 1.94, en çok 4.13 (n=26)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.35, %95 1.38, en çok 1.39 (n=26)
- PnP GERÇEK pozla: medyan 0.84, %95 3.56, en çok 6.24 (n=26)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.15, %95 21.28, en çok 21.64 (n=26)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.82, %95 1.84, en çok 1.85 (n=26) m
- düşey (D): medyan 1.16, %95 1.20, en çok 1.20 (n=26) m
- |roll|: medyan 0.21, %95 0.21, en çok 0.22 (n=26)°
- |pitch|: medyan 0.65, %95 0.66, en çok 0.66 (n=26)°
- |yaw|: medyan 0.63, %95 0.67, en çok 0.67 (n=26)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 6.58 | 11.59 | 0.57 |
| 55 | 26 | 3.71 | 6.19 | 0.60 |
| 109 | 26 | 3.71 | 6.19 | 0.60 |
| 163 | 26 | 3.71 | 6.19 | 0.60 |
| 217 | 26 | 3.71 | 6.19 | 0.60 |

- Son rapor hatası: **3.71 m** (σ95 6.19 m, 26 gözlem); raporların %100'inde hata ≤ σ95
