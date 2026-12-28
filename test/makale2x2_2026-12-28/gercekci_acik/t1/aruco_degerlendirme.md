# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t1/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (379.91, -388.29, 1.87); EKF origin 47.3979719, 8.5461610, 1.92 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2718 işlenen, 30 beklenen (marker tam görüntüde), 30 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 29 | 29 | 100.0 % |
| 35–40 | 100 | 1 | 1 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.22, %95 4.37, en çok 4.54 (n=30)
- PnP: medyan 3.33, %95 4.55, en çok 4.60 (n=30)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.55, %95 2.12, en çok 2.17 (n=30)
- PnP GERÇEK pozla: medyan 0.93, %95 1.38, en çok 1.48 (n=30)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.83, %95 23.84, en çok 23.89 (n=30)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.06, en çok 0.06 (n=30) m
- düşey (D): medyan 1.80, %95 1.82, en çok 1.82 (n=30) m
- |roll|: medyan 0.89, %95 0.90, en çok 0.90 (n=30)°
- |pitch|: medyan 0.27, %95 0.37, en çok 0.38 (n=30)°
- |yaw|: medyan 6.56, %95 6.71, en çok 6.71 (n=30)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 4.13 | 4.11 | 1.01 |
| 75 | 30 | 2.51 | 3.46 | 0.72 |
| 150 | 30 | 2.51 | 3.46 | 0.72 |
| 225 | 30 | 2.51 | 3.46 | 0.72 |
| 299 | 30 | 2.51 | 3.46 | 0.72 |

- Son rapor hatası: **2.51 m** (σ95 3.46 m, 30 gözlem); raporların %100'inde hata ≤ σ95
