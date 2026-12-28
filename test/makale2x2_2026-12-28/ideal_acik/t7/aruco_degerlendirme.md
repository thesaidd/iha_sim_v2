# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t7/aruco_log

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (391.57, -316.08, -0.07); EKF origin 47.3979708, 8.5461636, -0.02 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 2837 işlenen, 13 beklenen (marker tam görüntüde), 13 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 13 | 13 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.87, %95 1.98, en çok 2.00 (n=13)
- PnP: medyan 1.94, %95 2.13, en çok 2.14 (n=13)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.03, %95 0.05, en çok 0.07 (n=13)
- PnP GERÇEK pozla: medyan 1.00, %95 1.23, en çok 1.24 (n=13)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.81, %95 1.17, en çok 1.39 (n=13)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.05, en çok 0.05 (n=13) m
- düşey (D): medyan 0.05, %95 0.05, en çok 0.05 (n=13) m
- |roll|: medyan 0.12, %95 0.13, en çok 0.13 (n=13)°
- |pitch|: medyan 0.54, %95 0.55, en çok 0.56 (n=13)°
- |yaw|: medyan 1.17, %95 1.19, en çok 1.19 (n=13)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.96 | 4.61 | 0.42 |
| 74 | 13 | 1.85 | 4.16 | 0.44 |
| 148 | 13 | 1.85 | 4.16 | 0.44 |
| 222 | 13 | 1.85 | 4.16 | 0.44 |
| 295 | 13 | 1.85 | 4.16 | 0.44 |

- Son rapor hatası: **1.85 m** (σ95 4.16 m, 13 gözlem); raporların %100'inde hata ≤ σ95
