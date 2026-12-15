# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/kalibrasyon/k2/aruco_log

- Gerçek hedef: ENU (-60.0, -60.0) → (47.3974315, 8.5453666); geolocator NED (-59.71, -59.59, 1.80); EKF origin 47.3979684, 8.5461582, 1.82 m
- Kare: 5571 işlenen, 197 beklenen (marker tam görüntüde), 151 tespitli; sahte tespit (beklenmezken): 1
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -10 ms (medyan fark 0.68 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 25–30 | 99 | 45 | 9 | 20.0 % |
| 30–35 | 100 | 141 | 130 | 92.2 % |
| 35–40 | 99 | 11 | 11 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.45, %95 4.56, en çok 5.35 (n=151)
- PnP: medyan 2.35, %95 4.44, en çok 5.80 (n=145)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.36, %95 1.93, en çok 2.07 (n=151)
- PnP GERÇEK pozla: medyan 1.24, %95 4.52, en çok 12.36 (n=151)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.44, %95 24.87, en çok 26.21 (n=150)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.70, %95 0.77, en çok 0.80 (n=151) m
- düşey (D): medyan 1.83, %95 1.88, en çok 1.92 (n=151) m
- |roll|: medyan 0.37, %95 0.72, en çok 0.81 (n=151)°
- |pitch|: medyan 0.53, %95 0.97, en çok 0.98 (n=151)°
- |yaw|: medyan 4.10, %95 5.43, en çok 5.55 (n=151)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 4.12 | 5.46 | 0.75 |
| 114 | 40 | 2.45 | 4.56 | 0.54 |
| 227 | 77 | 0.34 | 4.60 | 0.07 |
| 340 | 114 | 0.17 | 4.65 | 0.04 |
| 452 | 151 | 0.69 | 4.61 | 0.15 |

- Son rapor hatası: **0.69 m** (σ95 4.61 m, 151 gözlem); raporların %100'inde hata ≤ σ95
