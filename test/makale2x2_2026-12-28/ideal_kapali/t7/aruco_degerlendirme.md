# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t7/aruco_log

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (391.57, -316.11, 0.01); EKF origin 47.3979708, 8.5461640, 0.06 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 2557 işlenen, 8 beklenen (marker tam görüntüde), 7 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 8 | 7 | 87.5 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.60, %95 1.71, en çok 1.72 (n=7)
- PnP: medyan 1.86, %95 1.95, en çok 1.95 (n=7)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.04, %95 0.04, en çok 0.04 (n=7)
- PnP GERÇEK pozla: medyan 1.16, %95 1.26, en çok 1.27 (n=7)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.78, %95 0.82, en çok 0.82 (n=7)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.05, en çok 0.05 (n=7) m
- düşey (D): medyan 0.05, %95 0.05, en çok 0.05 (n=7) m
- |roll|: medyan 0.19, %95 0.19, en çok 0.19 (n=7)°
- |pitch|: medyan 0.39, %95 0.40, en çok 0.40 (n=7)°
- |yaw|: medyan 1.19, %95 1.21, en çok 1.21 (n=7)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 1.72 | 4.37 | 0.39 |
| 75 | 7 | 1.62 | 2.31 | 0.70 |
| 149 | 7 | 1.62 | 2.31 | 0.70 |
| 223 | 7 | 1.62 | 2.31 | 0.70 |
| 297 | 7 | 1.62 | 2.31 | 0.70 |

- Son rapor hatası: **1.62 m** (σ95 2.31 m, 7 gözlem); raporların %100'inde hata ≤ σ95
