# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t16/aruco_log

- Gerçek hedef: ENU (-354.0503, 303.2642) → (47.4006987, 8.5414734); geolocator NED (303.30, -352.99, 0.01); EKF origin 47.3979711, 8.5461634, 0.06 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t16/senaryo.json (yaw 150.1°); gz→NED dönüşümü wgs84
- Kare: 3468 işlenen, 30 beklenen (marker tam görüntüde), 30 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 17 | 17 | 100.0 % |
| 35–40 | 100 | 13 | 13 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.61, %95 0.85, en çok 0.91 (n=30)
- PnP: medyan 0.55, %95 0.80, en çok 0.88 (n=30)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.12, en çok 0.13 (n=30)
- PnP GERÇEK pozla: medyan 0.42, %95 0.73, en çok 0.85 (n=30)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.99, %95 2.27, en çok 2.43 (n=30)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.06, en çok 0.06 (n=30) m
- düşey (D): medyan 0.04, %95 0.05, en çok 0.05 (n=30) m
- |roll|: medyan 0.33, %95 0.34, en çok 0.34 (n=30)°
- |pitch|: medyan 0.06, %95 0.10, en çok 0.11 (n=30)°
- |yaw|: medyan 0.29, %95 0.33, en çok 0.34 (n=30)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.91 | 3.89 | 0.23 |
| 72 | 30 | 0.63 | 1.65 | 0.38 |
| 143 | 30 | 0.63 | 1.65 | 0.38 |
| 214 | 30 | 0.63 | 1.65 | 0.38 |
| 285 | 30 | 0.63 | 1.65 | 0.38 |

- Son rapor hatası: **0.63 m** (σ95 1.65 m, 30 gözlem); raporların %100'inde hata ≤ σ95
