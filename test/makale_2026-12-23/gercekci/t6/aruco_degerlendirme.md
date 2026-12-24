# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t6/aruco_log

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (396.81, -436.00, -1.48); EKF origin 47.3979725, 8.5461622, -1.43 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 2745 işlenen, 32 beklenen (marker tam görüntüde), 32 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 32 | 32 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.27, %95 2.06, en çok 2.14 (n=32)
- PnP: medyan 1.10, %95 1.87, en çok 1.94 (n=32)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.04, %95 1.25, en çok 1.29 (n=32)
- PnP GERÇEK pozla: medyan 0.85, %95 1.45, en çok 1.54 (n=32)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.95, %95 23.52, en çok 23.61 (n=32)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.07, en çok 0.08 (n=32) m
- düşey (D): medyan 1.08, %95 1.11, en çok 1.11 (n=32) m
- |roll|: medyan 0.83, %95 0.83, en çok 0.84 (n=32)°
- |pitch|: medyan 0.11, %95 0.15, en çok 0.16 (n=32)°
- |yaw|: medyan 2.06, %95 2.14, en çok 2.15 (n=32)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.57 | 4.56 | 0.13 |
| 75 | 32 | 1.30 | 3.42 | 0.38 |
| 150 | 32 | 1.30 | 3.42 | 0.38 |
| 224 | 32 | 1.30 | 3.42 | 0.38 |
| 298 | 32 | 1.30 | 3.42 | 0.38 |

- Son rapor hatası: **1.30 m** (σ95 3.42 m, 32 gözlem); raporların %100'inde hata ≤ σ95
