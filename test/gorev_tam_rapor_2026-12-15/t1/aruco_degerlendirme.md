# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t1_gorsel/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.00, -388.49, -0.10); EKF origin 47.3979711, 8.5461636, -0.05 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t1_gorsel/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2790 işlenen, 22 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 12 | 11 | 91.7 % |
| 35–40 | 99 | 10 | 10 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.41, %95 0.70, en çok 0.75 (n=21)
- PnP: medyan 0.37, %95 0.81, en çok 0.89 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.11, en çok 0.13 (n=21)
- PnP GERÇEK pozla: medyan 0.33, %95 0.64, en çok 0.93 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.03, %95 1.81, en çok 1.97 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.11, en çok 0.11 (n=21) m
- düşey (D): medyan 0.03, %95 0.04, en çok 0.04 (n=21) m
- |roll|: medyan 0.17, %95 0.18, en çok 0.19 (n=21)°
- |pitch|: medyan 0.20, %95 0.21, en çok 0.21 (n=21)°
- |yaw|: medyan 0.62, %95 0.68, en çok 0.69 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.29 | 2.94 | 0.10 |
| 79 | 21 | 0.44 | 1.68 | 0.26 |
| 157 | 21 | 0.44 | 1.68 | 0.26 |
| 235 | 21 | 0.44 | 1.68 | 0.26 |
| 313 | 21 | 0.44 | 1.68 | 0.26 |

- Son rapor hatası: **0.44 m** (σ95 1.68 m, 21 gözlem); raporların %100'inde hata ≤ σ95
