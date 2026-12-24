# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t6/aruco_log

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (396.94, -436.12, -0.04); EKF origin 47.3979713, 8.5461638, 0.01 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 3054 işlenen, 29 beklenen (marker tam görüntüde), 29 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -10 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 17 | 17 | 100.0 % |
| 35–40 | 99 | 12 | 12 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.91, %95 2.13, en çok 2.17 (n=29)
- PnP: medyan 1.95, %95 2.25, en çok 2.36 (n=29)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.13, en çok 0.13 (n=29)
- PnP GERÇEK pozla: medyan 0.58, %95 0.87, en çok 0.98 (n=29)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.03, %95 2.17, en çok 2.27 (n=29)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.22, %95 0.39, en çok 0.41 (n=29) m
- düşey (D): medyan 0.05, %95 0.08, en çok 0.08 (n=29) m
- |roll|: medyan 0.04, %95 0.07, en çok 0.08 (n=29)°
- |pitch|: medyan 1.29, %95 1.31, en çok 1.32 (n=29)°
- |yaw|: medyan 0.38, %95 0.40, en çok 0.41 (n=29)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 2.14 | 2.67 | 0.80 |
| 74 | 29 | 1.91 | 1.68 | 1.13 |
| 147 | 29 | 1.91 | 1.68 | 1.13 |
| 220 | 29 | 1.91 | 1.68 | 1.13 |
| 292 | 29 | 1.91 | 1.68 | 1.13 |

- Son rapor hatası: **1.91 m** (σ95 1.68 m, 29 gözlem); raporların %0'inde hata ≤ σ95
