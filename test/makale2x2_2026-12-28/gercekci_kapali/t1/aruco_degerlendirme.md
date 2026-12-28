# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t1/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (378.80, -389.51, 1.63); EKF origin 47.3979820, 8.5461772, 1.68 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2763 işlenen, 32 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -40 ms (medyan fark 1.69 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 25 | 19 | 76.0 % |
| 35–40 | 100 | 7 | 6 | 85.7 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.54, %95 2.92, en çok 3.13 (n=25)
- PnP: medyan 1.57, %95 3.16, en çok 3.29 (n=24)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.47, %95 1.89, en çok 2.01 (n=25)
- PnP GERÇEK pozla: medyan 0.87, %95 1.29, en çok 1.31 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.44, %95 23.53, en çok 24.23 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.80, %95 1.85, en çok 1.85 (n=25) m
- düşey (D): medyan 1.85, %95 1.87, en çok 1.88 (n=25) m
- |roll|: medyan 0.36, %95 0.39, en çok 0.39 (n=25)°
- |pitch|: medyan 0.17, %95 0.23, en çok 0.24 (n=25)°
- |yaw|: medyan 5.43, %95 5.50, en çok 5.50 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.93 | 5.28 | 0.37 |
| 75 | 25 | 0.77 | 4.52 | 0.17 |
| 149 | 25 | 0.77 | 4.52 | 0.17 |
| 223 | 25 | 0.77 | 4.52 | 0.17 |
| 296 | 25 | 0.77 | 4.52 | 0.17 |

- Son rapor hatası: **0.77 m** (σ95 4.52 m, 25 gözlem); raporların %100'inde hata ≤ σ95
