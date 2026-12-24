# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t5/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.33, -435.21, 1.80); EKF origin 47.3979693, 8.5461681, 1.85 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 2617 işlenen, 7 beklenen (marker tam görüntüde), 6 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 7 | 6 | 85.7 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.88, %95 0.89, en çok 0.90 (n=6)
- PnP: medyan 1.66, %95 1.75, en çok 1.76 (n=6)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.94, %95 1.02, en çok 1.04 (n=6)
- PnP GERÇEK pozla: medyan 2.83, %95 2.94, en çok 2.95 (n=6)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 25.38, %95 25.51, en çok 25.52 (n=6)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.09, en çok 0.09 (n=6) m
- düşey (D): medyan 1.65, %95 1.66, en çok 1.66 (n=6) m
- |roll|: medyan 0.23, %95 0.24, en çok 0.24 (n=6)°
- |pitch|: medyan 0.29, %95 0.31, en çok 0.32 (n=6)°
- |yaw|: medyan 0.81, %95 0.82, en çok 0.83 (n=6)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.83 | 5.36 | 0.15 |
| 74 | 6 | 0.87 | 4.18 | 0.21 |
| 147 | 6 | 0.87 | 4.18 | 0.21 |
| 220 | 6 | 0.87 | 4.18 | 0.21 |
| 293 | 6 | 0.87 | 4.18 | 0.21 |

- Son rapor hatası: **0.87 m** (σ95 4.18 m, 6 gözlem); raporların %100'inde hata ≤ σ95
