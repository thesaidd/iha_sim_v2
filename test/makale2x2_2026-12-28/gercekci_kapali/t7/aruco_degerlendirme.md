# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t7/aruco_log

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (392.78, -315.60, -1.19); EKF origin 47.3979599, 8.5461572, -1.14 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 2477 işlenen, 9 beklenen (marker tam görüntüde), 7 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +30 ms (medyan fark 1.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 9 | 7 | 77.8 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.75, %95 2.90, en çok 2.93 (n=7)
- PnP: medyan 1.84, %95 2.24, en çok 2.26 (n=7)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.89, %95 1.01, en çok 1.03 (n=7)
- PnP GERÇEK pozla: medyan 0.57, %95 2.57, en çok 2.99 (n=7)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.30, %95 24.34, en çok 24.61 (n=7)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.15, %95 1.17, en çok 1.17 (n=7) m
- düşey (D): medyan 0.71, %95 0.71, en çok 0.72 (n=7) m
- |roll|: medyan 0.03, %95 0.05, en çok 0.05 (n=7)°
- |pitch|: medyan 0.42, %95 0.44, en çok 0.45 (n=7)°
- |yaw|: medyan 1.85, %95 1.90, en çok 1.91 (n=7)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.73 | 6.83 | 0.40 |
| 73 | 7 | 2.78 | 5.45 | 0.51 |
| 145 | 7 | 2.78 | 5.45 | 0.51 |
| 217 | 7 | 2.78 | 5.45 | 0.51 |
| 289 | 7 | 2.78 | 5.45 | 0.51 |

- Son rapor hatası: **2.78 m** (σ95 5.45 m, 7 gözlem); raporların %100'inde hata ≤ σ95
