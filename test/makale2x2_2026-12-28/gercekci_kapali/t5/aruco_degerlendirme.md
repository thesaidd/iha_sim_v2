# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t5/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.96, -434.41, 1.72); EKF origin 47.3979636, 8.5461575, 1.77 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 2873 işlenen, 33 beklenen (marker tam görüntüde), 27 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +20 ms (medyan fark 1.12 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 33 | 27 | 81.8 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 5.27, %95 7.46, en çok 7.65 (n=27)
- PnP: medyan 5.45, %95 7.64, en çok 8.06 (n=27)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.26, %95 1.74, en çok 1.76 (n=27)
- PnP GERÇEK pozla: medyan 2.05, %95 3.47, en çok 3.68 (n=27)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.84, %95 24.19, en çok 24.46 (n=27)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.18, %95 1.21, en çok 1.21 (n=27) m
- düşey (D): medyan 1.53, %95 1.55, en çok 1.55 (n=27) m
- |roll|: medyan 0.92, %95 0.94, en çok 0.94 (n=27)°
- |pitch|: medyan 0.33, %95 0.43, en çok 0.44 (n=27)°
- |yaw|: medyan 7.83, %95 7.94, en çok 7.95 (n=27)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 7.41 | 5.61 | 1.32 |
| 88 | 27 | 4.95 | 4.81 | 1.03 |
| 175 | 27 | 4.95 | 4.81 | 1.03 |
| 262 | 27 | 4.95 | 4.81 | 1.03 |
| 349 | 27 | 4.95 | 4.81 | 1.03 |

- Son rapor hatası: **4.95 m** (σ95 4.81 m, 27 gözlem); raporların %0'inde hata ≤ σ95
