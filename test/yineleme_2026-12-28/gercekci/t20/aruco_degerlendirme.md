# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t20/aruco_log

- Gerçek hedef: ENU (-444.5552, 324.7025) → (47.4008915, 8.5402744); geolocator NED (324.61, -443.63, -0.28); EKF origin 47.3979723, 8.5461687, -0.23 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t20/senaryo.json (yaw -84.1°); gz→NED dönüşümü wgs84
- Kare: 3174 işlenen, 24 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.11 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 24 | 23 | 95.8 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.82, %95 2.09, en çok 2.11 (n=23)
- PnP: medyan 2.11, %95 2.51, en çok 2.54 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.27, %95 1.35, en çok 1.36 (n=23)
- PnP GERÇEK pozla: medyan 0.99, %95 1.60, en çok 1.65 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.11, %95 23.53, en çok 23.59 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.11, %95 0.13, en çok 0.13 (n=23) m
- düşey (D): medyan 0.79, %95 0.80, en çok 0.80 (n=23) m
- |roll|: medyan 1.00, %95 1.06, en çok 1.06 (n=23)°
- |pitch|: medyan 0.21, %95 0.23, en çok 0.23 (n=23)°
- |yaw|: medyan 1.09, %95 1.18, en çok 1.18 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 2.06 | 3.76 | 0.55 |
| 77 | 23 | 1.81 | 3.38 | 0.53 |
| 154 | 23 | 1.81 | 3.38 | 0.53 |
| 230 | 23 | 1.81 | 3.38 | 0.53 |
| 306 | 23 | 1.81 | 3.38 | 0.53 |

- Son rapor hatası: **1.81 m** (σ95 3.38 m, 23 gözlem); raporların %100'inde hata ≤ σ95
