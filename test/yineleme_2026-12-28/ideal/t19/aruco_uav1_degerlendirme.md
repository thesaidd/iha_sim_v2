# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t19/aruco_log_uav1

- Gerçek hedef: ENU (-437.5832, 376.9553) → (47.4013614, 8.5403668); geolocator NED (177.05, 510.89, 0.17); EKF origin 47.3997694, 8.5335786, 0.22 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t19/senaryo.json (yaw -172.6°); gz→NED dönüşümü wgs84
- Kare: 2977 işlenen, 1893 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1850 | 0 | 0.0 % |
| 25–30 | 24 | 12 | 0 | 0.0 % |
| 30–35 | 23 | 4 | 0 | 0.0 % |
| 35–40 | 21 | 5 | 3 | 60.0 % |
| 40–50 | 20 | 7 | 7 | 100.0 % |
| 50–80 | 18 | 11 | 11 | 100.0 % |
| 80–1e+09 | 17 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.71, %95 0.91, en çok 0.94 (n=25)
- PnP: medyan 1.11, %95 2.39, en çok 2.81 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.37, %95 0.48, en çok 0.50 (n=25)
- PnP GERÇEK pozla: medyan 1.30, %95 2.98, en çok 3.45 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.31, %95 2.52, en çok 2.72 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.05, en çok 0.05 (n=25) m
- düşey (D): medyan 0.07, %95 0.09, en çok 0.10 (n=25) m
- |roll|: medyan 0.17, %95 0.17, en çok 0.17 (n=25)°
- |pitch|: medyan 0.13, %95 0.15, en çok 0.15 (n=25)°
- |yaw|: medyan 0.44, %95 0.46, en çok 0.46 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 0.91 | 5.21 | 0.18 |
| 60 | 25 | 0.63 | 2.06 | 0.31 |
| 120 | 25 | 0.63 | 2.06 | 0.31 |
| 179 | 25 | 0.63 | 2.06 | 0.31 |
| 238 | 25 | 0.63 | 2.06 | 0.31 |

- Son rapor hatası: **0.63 m** (σ95 2.06 m, 25 gözlem); raporların %100'inde hata ≤ σ95
