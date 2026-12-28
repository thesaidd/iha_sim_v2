# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t5/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.14, -434.89, -0.01); EKF origin 47.3979710, 8.5461639, 0.04 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3564 işlenen, 37 beklenen (marker tam görüntüde), 37 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 27 | 27 | 100.0 % |
| 35–40 | 100 | 10 | 10 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.19, %95 2.87, en çok 2.98 (n=37)
- PnP: medyan 2.00, %95 2.88, en çok 3.00 (n=36)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.09, en çok 0.10 (n=37)
- PnP GERÇEK pozla: medyan 0.76, %95 1.22, en çok 3.53 (n=37)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.14, %95 1.70, en çok 3.25 (n=37)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.06, en çok 0.07 (n=37) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.02 (n=37) m
- |roll|: medyan 0.65, %95 0.67, en çok 0.67 (n=37)°
- |pitch|: medyan 0.39, %95 0.43, en çok 0.43 (n=37)°
- |yaw|: medyan 3.10, %95 3.14, en çok 3.14 (n=37)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 2.20 | 2.74 | 0.80 |
| 90 | 37 | 2.13 | 1.70 | 1.26 |
| 180 | 37 | 2.13 | 1.70 | 1.26 |
| 269 | 37 | 2.13 | 1.70 | 1.26 |
| 358 | 37 | 2.13 | 1.70 | 1.26 |

- Son rapor hatası: **2.13 m** (σ95 1.70 m, 37 gözlem); raporların %0'inde hata ≤ σ95
