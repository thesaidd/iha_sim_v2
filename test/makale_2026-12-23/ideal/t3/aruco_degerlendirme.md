# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t3/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (315.44, -372.70, -0.04); EKF origin 47.3979710, 8.5461636, 0.01 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3981 işlenen, 36 beklenen (marker tam görüntüde), 36 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 11 | 11 | 100.0 % |
| 35–40 | 100 | 25 | 25 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.55, %95 0.85, en çok 0.86 (n=36)
- PnP: medyan 0.52, %95 0.65, en çok 0.74 (n=36)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.13, en çok 0.14 (n=36)
- PnP GERÇEK pozla: medyan 0.54, %95 0.80, en çok 0.83 (n=36)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.11, %95 2.19, en çok 2.39 (n=36)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.05, en çok 0.05 (n=36) m
- düşey (D): medyan 0.04, %95 0.05, en çok 0.05 (n=36) m
- |roll|: medyan 0.18, %95 0.23, en çok 0.24 (n=36)°
- |pitch|: medyan 0.29, %95 0.32, en çok 0.33 (n=36)°
- |yaw|: medyan 0.56, %95 0.60, en çok 0.60 (n=36)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 0.82 | 2.07 | 0.39 |
| 68 | 36 | 0.57 | 1.65 | 0.35 |
| 136 | 36 | 0.57 | 1.65 | 0.35 |
| 203 | 36 | 0.57 | 1.65 | 0.35 |
| 270 | 36 | 0.57 | 1.65 | 0.35 |

- Son rapor hatası: **0.57 m** (σ95 1.65 m, 36 gözlem); raporların %100'inde hata ≤ σ95
