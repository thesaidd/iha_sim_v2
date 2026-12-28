# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t12/aruco_log

- Gerçek hedef: ENU (-415.9125, 324.0125) → (47.4008853, 8.5406539); geolocator NED (324.09, -414.68, -0.02); EKF origin 47.3979708, 8.5461636, 0.03 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t12/senaryo.json (yaw -120.1°); gz→NED dönüşümü wgs84
- Kare: 3734 işlenen, 23 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 18 | 18 | 100.0 % |
| 35–40 | 99 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.24, %95 0.39, en çok 0.47 (n=23)
- PnP: medyan 0.29, %95 0.54, en çok 0.83 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.11, en çok 0.12 (n=23)
- PnP GERÇEK pozla: medyan 0.47, %95 0.79, en çok 0.87 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.05, %95 2.02, en çok 2.17 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.04, en çok 0.04 (n=23) m
- düşey (D): medyan 0.03, %95 0.04, en çok 0.05 (n=23) m
- |roll|: medyan 0.05, %95 0.06, en çok 0.06 (n=23)°
- |pitch|: medyan 0.17, %95 0.18, en çok 0.18 (n=23)°
- |yaw|: medyan 0.64, %95 0.65, en çok 0.66 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.33 | 2.97 | 0.11 |
| 81 | 23 | 0.17 | 1.69 | 0.10 |
| 161 | 23 | 0.17 | 1.69 | 0.10 |
| 241 | 23 | 0.17 | 1.69 | 0.10 |
| 321 | 23 | 0.17 | 1.69 | 0.10 |

- Son rapor hatası: **0.17 m** (σ95 1.69 m, 23 gözlem); raporların %100'inde hata ≤ σ95
