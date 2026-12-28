# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t18/aruco_log_uav1

- Gerçek hedef: ENU (-395.5032, 338.5859) → (47.4010164, 8.5409243); geolocator NED (138.71, 552.86, 0.14); EKF origin 47.3997691, 8.5335786, 0.19 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t18/senaryo.json (yaw 120.4°); gz→NED dönüşümü wgs84
- Kare: 3063 işlenen, 1694 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1655 | 0 | 0.0 % |
| 25–30 | 25 | 8 | 0 | 0.0 % |
| 30–35 | 23 | 9 | 1 | 11.1 % |
| 35–40 | 22 | 6 | 4 | 66.7 % |
| 40–50 | 21 | 5 | 5 | 100.0 % |
| 50–80 | 19 | 9 | 9 | 100.0 % |
| 80–1e+09 | 17 | 2 | 2 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.19, %95 1.90, en çok 2.10 (n=21)
- PnP: medyan 1.26, %95 3.30, en çok 6.85 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.26, %95 0.37, en çok 0.39 (n=21)
- PnP GERÇEK pozla: medyan 1.33, %95 3.81, en çok 7.60 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.08, %95 2.52, en çok 3.51 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.07, en çok 0.07 (n=21) m
- düşey (D): medyan 0.02, %95 0.04, en çok 0.05 (n=21) m
- |roll|: medyan 0.07, %95 0.07, en çok 0.07 (n=21)°
- |pitch|: medyan 0.30, %95 0.31, en çok 0.31 (n=21)°
- |yaw|: medyan 0.90, %95 0.90, en çok 0.90 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.10 | 8.88 | 0.24 |
| 60 | 21 | 1.16 | 2.19 | 0.53 |
| 120 | 21 | 1.16 | 2.19 | 0.53 |
| 179 | 21 | 1.16 | 2.19 | 0.53 |
| 238 | 21 | 1.16 | 2.19 | 0.53 |

- Son rapor hatası: **1.16 m** (σ95 2.19 m, 21 gözlem); raporların %100'inde hata ≤ σ95
