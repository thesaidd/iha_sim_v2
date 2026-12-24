# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t1/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.01, -388.48, -0.06); EKF origin 47.3979711, 8.5461634, -0.01 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2696 işlenen, 30 beklenen (marker tam görüntüde), 30 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 25 | 25 | 100.0 % |
| 35–40 | 99 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.81, %95 1.35, en çok 1.41 (n=30)
- PnP: medyan 0.96, %95 1.40, en çok 1.50 (n=30)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.14, en çok 0.15 (n=30)
- PnP GERÇEK pozla: medyan 0.45, %95 0.83, en çok 0.94 (n=30)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.07, %95 2.21, en çok 2.41 (n=30)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.05, en çok 0.05 (n=30) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.03 (n=30) m
- |roll|: medyan 0.46, %95 0.46, en çok 0.46 (n=30)°
- |pitch|: medyan 0.15, %95 0.16, en çok 0.16 (n=30)°
- |yaw|: medyan 1.34, %95 1.36, en çok 1.36 (n=30)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.64 | 3.01 | 0.21 |
| 76 | 30 | 0.82 | 1.65 | 0.50 |
| 152 | 30 | 0.82 | 1.65 | 0.50 |
| 228 | 30 | 0.82 | 1.65 | 0.50 |
| 303 | 30 | 0.82 | 1.65 | 0.50 |

- Son rapor hatası: **0.82 m** (σ95 1.65 m, 30 gözlem); raporların %100'inde hata ≤ σ95
