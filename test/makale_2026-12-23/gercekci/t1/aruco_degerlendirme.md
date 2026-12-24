# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t1/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (379.63, -388.61, -0.79); EKF origin 47.3979745, 8.5461653, -0.74 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3237 işlenen, 29 beklenen (marker tam görüntüde), 28 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 98 | 14 | 14 | 100.0 % |
| 35–40 | 98 | 15 | 14 | 93.3 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.27, %95 4.12, en çok 4.29 (n=28)
- PnP: medyan 2.26, %95 4.15, en çok 4.30 (n=28)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.13, %95 1.20, en çok 1.22 (n=28)
- PnP GERÇEK pozla: medyan 0.87, %95 1.31, en çok 1.41 (n=28)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.23, %95 23.36, en çok 23.70 (n=28)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.08, en çok 0.08 (n=28) m
- düşey (D): medyan 0.51, %95 0.52, en çok 0.52 (n=28) m
- |roll|: medyan 0.58, %95 0.59, en çok 0.59 (n=28)°
- |pitch|: medyan 0.02, %95 0.03, en çok 0.05 (n=28)°
- |yaw|: medyan 4.18, %95 4.20, en çok 4.20 (n=28)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 4.09 | 3.99 | 1.03 |
| 75 | 28 | 2.28 | 3.35 | 0.68 |
| 150 | 28 | 2.28 | 3.35 | 0.68 |
| 225 | 28 | 2.28 | 3.35 | 0.68 |
| 299 | 28 | 2.28 | 3.35 | 0.68 |

- Son rapor hatası: **2.28 m** (σ95 3.35 m, 28 gözlem); raporların %100'inde hata ≤ σ95
