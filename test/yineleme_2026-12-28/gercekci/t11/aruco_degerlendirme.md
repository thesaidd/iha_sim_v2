# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t11/aruco_log

- Gerçek hedef: ENU (-384.5644, 300.5132) → (47.4006739, 8.5410692); geolocator NED (300.16, -383.69, -1.41); EKF origin 47.3979746, 8.5461671, -1.36 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t11/senaryo.json (yaw -27.3°); gz→NED dönüşümü wgs84
- Kare: 3214 işlenen, 25 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 14 | 14 | 100.0 % |
| 35–40 | 100 | 11 | 11 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.30, %95 0.47, en çok 0.47 (n=25)
- PnP: medyan 0.43, %95 0.63, en çok 0.80 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.19, %95 1.30, en çok 1.34 (n=25)
- PnP GERÇEK pozla: medyan 1.18, %95 1.46, en çok 1.59 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.90, %95 23.92, en çok 24.36 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.10, en çok 0.11 (n=25) m
- düşey (D): medyan 1.25, %95 1.29, en çok 1.29 (n=25) m
- |roll|: medyan 0.28, %95 0.35, en çok 0.36 (n=25)°
- |pitch|: medyan 0.28, %95 0.31, en çok 0.32 (n=25)°
- |yaw|: medyan 0.05, %95 0.10, en çok 0.10 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.18 | 5.09 | 0.04 |
| 72 | 25 | 0.30 | 3.31 | 0.09 |
| 144 | 25 | 0.30 | 3.31 | 0.09 |
| 215 | 25 | 0.30 | 3.31 | 0.09 |
| 286 | 25 | 0.30 | 3.31 | 0.09 |

- Son rapor hatası: **0.30 m** (σ95 3.31 m, 25 gözlem); raporların %100'inde hata ≤ σ95
