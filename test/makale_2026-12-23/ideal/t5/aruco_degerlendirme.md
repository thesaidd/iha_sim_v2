# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t5/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.17, -434.87, -0.05); EKF origin 47.3979707, 8.5461636, 0.00 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 2872 işlenen, 32 beklenen (marker tam görüntüde), 31 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -110 ms (medyan fark 0.20 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 18 | 17 | 94.4 % |
| 35–40 | 100 | 14 | 14 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.26, %95 1.72, en çok 1.78 (n=30)
- PnP: medyan 1.12, %95 1.96, en çok 2.06 (n=29)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.07, %95 0.10, en çok 0.11 (n=31)
- PnP GERÇEK pozla: medyan 0.80, %95 1.10, en çok 5.55 (n=31)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.20, %95 1.74, en çok 3.67 (n=31)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.54, %95 1.84, en çok 1.86 (n=30) m
- düşey (D): medyan 0.03, %95 0.09, en çok 0.10 (n=30) m
- |roll|: medyan 0.41, %95 0.43, en çok 0.44 (n=30)°
- |pitch|: medyan 1.02, %95 1.18, en çok 1.19 (n=30)°
- |yaw|: medyan 1.13, %95 1.20, en çok 1.20 (n=30)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 1.68 | 2.15 | 0.78 |
| 83 | 30 | 0.75 | 1.72 | 0.44 |
| 165 | 30 | 0.75 | 1.72 | 0.44 |
| 247 | 30 | 0.75 | 1.72 | 0.44 |
| 328 | 30 | 0.75 | 1.72 | 0.44 |

- Son rapor hatası: **0.75 m** (σ95 1.72 m, 30 gözlem); raporların %100'inde hata ≤ σ95
