# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t19/aruco_log

- Gerçek hedef: ENU (-437.5832, 376.9553) → (47.4013614, 8.5403668); geolocator NED (376.99, -436.31, -0.05); EKF origin 47.3979713, 8.5461639, -0.00 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t19/senaryo.json (yaw -172.6°); gz→NED dönüşümü wgs84
- Kare: 2591 işlenen, 31 beklenen (marker tam görüntüde), 31 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 23 | 23 | 100.0 % |
| 35–40 | 99 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.18, %95 1.70, en çok 1.89 (n=31)
- PnP: medyan 1.01, %95 1.78, en çok 1.95 (n=31)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.07, %95 0.11, en çok 0.12 (n=31)
- PnP GERÇEK pozla: medyan 0.45, %95 1.11, en çok 1.49 (n=31)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.22, %95 1.83, en çok 1.97 (n=31)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.05, en çok 0.05 (n=31) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.03 (n=31) m
- |roll|: medyan 0.39, %95 0.40, en çok 0.41 (n=31)°
- |pitch|: medyan 0.36, %95 0.41, en çok 0.42 (n=31)°
- |yaw|: medyan 2.57, %95 2.66, en çok 2.66 (n=31)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 1.36 | 2.11 | 0.64 |
| 73 | 31 | 0.87 | 1.65 | 0.53 |
| 146 | 31 | 0.87 | 1.65 | 0.53 |
| 218 | 31 | 0.87 | 1.65 | 0.53 |
| 290 | 31 | 0.87 | 1.65 | 0.53 |

- Son rapor hatası: **0.87 m** (σ95 1.65 m, 31 gözlem); raporların %100'inde hata ≤ σ95
