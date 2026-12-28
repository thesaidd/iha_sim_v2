# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t7/aruco_log

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (391.22, -316.29, -0.19); EKF origin 47.3979739, 8.5461664, -0.14 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 2750 işlenen, 15 beklenen (marker tam görüntüde), 15 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 15 | 15 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 4.22, %95 4.49, en çok 4.51 (n=15)
- PnP: medyan 4.72, %95 5.28, en çok 5.83 (n=15)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.40, %95 1.54, en çok 1.54 (n=15)
- PnP GERÇEK pozla: medyan 0.39, %95 1.62, en çok 2.31 (n=15)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.66, %95 23.80, en çok 23.94 (n=15)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.10, en çok 0.10 (n=15) m
- düşey (D): medyan 1.05, %95 1.07, en çok 1.08 (n=15) m
- |roll|: medyan 1.40, %95 1.41, en çok 1.41 (n=15)°
- |pitch|: medyan 0.03, %95 0.10, en çok 0.10 (n=15)°
- |yaw|: medyan 4.81, %95 4.89, en çok 4.90 (n=15)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 4.37 | 4.58 | 0.95 |
| 77 | 15 | 4.24 | 4.31 | 0.98 |
| 153 | 15 | 4.24 | 4.31 | 0.98 |
| 229 | 15 | 4.24 | 4.31 | 0.98 |
| 305 | 15 | 4.24 | 4.31 | 0.98 |

- Son rapor hatası: **4.24 m** (σ95 4.31 m, 15 gözlem); raporların %100'inde hata ≤ σ95
