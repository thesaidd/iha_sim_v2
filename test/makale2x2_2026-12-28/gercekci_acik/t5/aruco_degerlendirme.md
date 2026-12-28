# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t5/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.23, -434.78, -2.63); EKF origin 47.3979702, 8.5461624, -2.58 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3257 işlenen, 18 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 18 | 18 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.34, %95 1.51, en çok 1.53 (n=18)
- PnP: medyan 1.43, %95 1.75, en çok 1.85 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.77, %95 1.07, en çok 1.33 (n=18)
- PnP GERÇEK pozla: medyan 0.74, %95 1.08, en çok 1.45 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.53, %95 24.07, en çok 24.45 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.08, en çok 0.08 (n=18) m
- düşey (D): medyan 1.97, %95 1.99, en çok 1.99 (n=18) m
- |roll|: medyan 0.63, %95 0.65, en çok 0.66 (n=18)°
- |pitch|: medyan 0.01, %95 0.08, en çok 0.11 (n=18)°
- |yaw|: medyan 0.61, %95 0.67, en çok 0.68 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 1.52 | 4.64 | 0.33 |
| 77 | 18 | 1.31 | 3.57 | 0.37 |
| 154 | 18 | 1.31 | 3.57 | 0.37 |
| 231 | 18 | 1.31 | 3.57 | 0.37 |
| 307 | 18 | 1.31 | 3.57 | 0.37 |

- Son rapor hatası: **1.31 m** (σ95 3.57 m, 18 gözlem); raporların %100'inde hata ≤ σ95
