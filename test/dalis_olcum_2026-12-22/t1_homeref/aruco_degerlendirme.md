# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/dalis_olcum_2026-12-22/t1_homeref/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.11, -388.40, 1.89); EKF origin 47.3979702, 8.5461624, 1.94 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/dalis_olcum_2026-12-22/t1_homeref/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3022 işlenen, 36 beklenen (marker tam görüntüde), 35 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.10 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 35 | 35 | 100.0 % |
| 35–40 | 100 | 1 | 0 | 0.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.69, %95 3.67, en çok 3.80 (n=35)
- PnP: medyan 2.85, %95 3.78, en çok 3.95 (n=35)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.51, %95 2.06, en çok 2.13 (n=35)
- PnP GERÇEK pozla: medyan 0.94, %95 1.43, en çok 1.65 (n=35)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.42, %95 23.64, en çok 23.91 (n=35)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.10, %95 0.14, en çok 0.15 (n=35) m
- düşey (D): medyan 2.51, %95 2.51, en çok 2.52 (n=35) m
- |roll|: medyan 0.86, %95 0.87, en çok 0.88 (n=35)°
- |pitch|: medyan 0.16, %95 0.27, en çok 0.28 (n=35)°
- |yaw|: medyan 5.50, %95 5.54, en çok 5.54 (n=35)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 9 | 3.16 | 3.88 | 0.81 |
| 71 | 35 | 2.14 | 3.43 | 0.62 |
| 141 | 35 | 2.14 | 3.43 | 0.62 |
| 211 | 35 | 2.14 | 3.43 | 0.62 |
| 280 | 35 | 2.14 | 3.43 | 0.62 |

- Son rapor hatası: **2.14 m** (σ95 3.43 m, 35 gözlem); raporların %100'inde hata ≤ σ95
