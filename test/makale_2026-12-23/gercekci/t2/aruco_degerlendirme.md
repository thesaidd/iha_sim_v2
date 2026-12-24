# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t2/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (447.93, -390.05, -3.41); EKF origin 47.3979712, 8.5461657, -3.36 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3198 işlenen, 38 beklenen (marker tam görüntüde), 24 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +10 ms (medyan fark 0.09 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 155 | 13 | 0 | 0.0 % |
| 30–35 | 99 | 21 | 20 | 95.2 % |
| 35–40 | 99 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.57, %95 2.75, en çok 2.79 (n=24)
- PnP: medyan 2.49, %95 3.00, en çok 3.02 (n=24)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.73, %95 2.41, en çok 2.47 (n=24)
- PnP GERÇEK pozla: medyan 1.66, %95 2.24, en çok 2.28 (n=24)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.16, %95 24.02, en çok 24.19 (n=24)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.10, %95 0.12, en çok 0.13 (n=24) m
- düşey (D): medyan 3.21, %95 3.27, en çok 3.27 (n=24) m
- |roll|: medyan 0.16, %95 0.18, en çok 0.19 (n=24)°
- |pitch|: medyan 1.49, %95 1.54, en çok 1.54 (n=24)°
- |yaw|: medyan 1.58, %95 1.61, en çok 1.62 (n=24)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.73 | 4.93 | 0.55 |
| 65 | 24 | 2.51 | 3.40 | 0.74 |
| 130 | 24 | 2.51 | 3.40 | 0.74 |
| 194 | 24 | 2.51 | 3.40 | 0.74 |
| 258 | 24 | 2.51 | 3.40 | 0.74 |

- Son rapor hatası: **2.51 m** (σ95 3.40 m, 24 gözlem); raporların %100'inde hata ≤ σ95
