# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t18/aruco_log

- Gerçek hedef: ENU (-395.5032, 338.5859) → (47.4010164, 8.5409243); geolocator NED (339.07, -394.36, 2.19); EKF origin 47.3979671, 8.5461640, 2.24 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t18/senaryo.json (yaw 120.4°); gz→NED dönüşümü wgs84
- Kare: 2762 işlenen, 25 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 25 | 23 | 92.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.67, %95 0.77, en çok 0.82 (n=23)
- PnP: medyan 1.13, %95 1.44, en çok 1.52 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.36, %95 1.88, en çok 1.94 (n=23)
- PnP GERÇEK pozla: medyan 2.21, %95 2.39, en çok 2.44 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 24.34, %95 24.76, en çok 24.88 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.09, en çok 0.09 (n=23) m
- düşey (D): medyan 2.16, %95 2.20, en çok 2.20 (n=23) m
- |roll|: medyan 0.01, %95 0.02, en çok 0.02 (n=23)°
- |pitch|: medyan 0.32, %95 0.33, en çok 0.34 (n=23)°
- |yaw|: medyan 1.20, %95 1.29, en çok 1.29 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.82 | 5.86 | 0.14 |
| 79 | 23 | 0.63 | 3.82 | 0.17 |
| 157 | 23 | 0.63 | 3.82 | 0.17 |
| 235 | 23 | 0.63 | 3.82 | 0.17 |
| 312 | 23 | 0.63 | 3.82 | 0.17 |

- Son rapor hatası: **0.63 m** (σ95 3.82 m, 23 gözlem); raporların %100'inde hata ≤ σ95
