# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/dalis_olcum_2026-12-22/t1/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.08, -388.57, -0.93); EKF origin 47.3979705, 8.5461647, -0.88 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/dalis_olcum_2026-12-22/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2808 işlenen, 35 beklenen (marker tam görüntüde), 35 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 33 | 33 | 100.0 % |
| 35–40 | 100 | 2 | 2 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.19, %95 2.53, en çok 2.66 (n=35)
- PnP: medyan 0.92, %95 2.44, en çok 2.59 (n=35)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.15, %95 1.22, en çok 1.23 (n=35)
- PnP GERÇEK pozla: medyan 0.93, %95 1.32, en çok 1.35 (n=35)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.61, %95 23.50, en çok 23.64 (n=35)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.08, en çok 0.08 (n=35) m
- düşey (D): medyan 1.00, %95 1.03, en çok 1.03 (n=35) m
- |roll|: medyan 0.86, %95 0.88, en çok 0.88 (n=35)°
- |pitch|: medyan 0.31, %95 0.41, en çok 0.43 (n=35)°
- |yaw|: medyan 3.11, %95 3.23, en çok 3.23 (n=35)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 0.45 | 4.04 | 0.11 |
| 69 | 35 | 1.33 | 3.38 | 0.39 |
| 138 | 35 | 1.33 | 3.38 | 0.39 |
| 206 | 35 | 1.33 | 3.38 | 0.39 |
| 274 | 35 | 1.33 | 3.38 | 0.39 |

- Son rapor hatası: **1.33 m** (σ95 3.38 m, 35 gözlem); raporların %100'inde hata ≤ σ95
