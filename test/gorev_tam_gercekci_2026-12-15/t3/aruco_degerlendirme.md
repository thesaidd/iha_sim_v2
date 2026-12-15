# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t3/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (313.97, -373.43, 0.02); EKF origin 47.3979843, 8.5461733, 0.07 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 2845 işlenen, 33 beklenen (marker tam görüntüde), 31 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -20 ms (medyan fark 0.97 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 33 | 31 | 93.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.35, %95 1.86, en çok 1.93 (n=31)
- PnP: medyan 0.99, %95 1.39, en çok 1.47 (n=31)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.24, %95 1.49, en çok 1.52 (n=31)
- PnP GERÇEK pozla: medyan 0.77, %95 1.40, en çok 1.70 (n=31)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.01, %95 23.27, en çok 23.69 (n=31)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.03, %95 1.06, en çok 1.06 (n=31) m
- düşey (D): medyan 0.11, %95 0.14, en çok 0.15 (n=31) m
- |roll|: medyan 0.48, %95 0.49, en çok 0.50 (n=31)°
- |pitch|: medyan 0.05, %95 0.13, en çok 0.14 (n=31)°
- |yaw|: medyan 1.03, %95 1.19, en çok 1.20 (n=31)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 11 | 1.71 | 5.02 | 0.34 |
| 73 | 31 | 1.33 | 4.67 | 0.29 |
| 145 | 31 | 1.33 | 4.67 | 0.29 |
| 217 | 31 | 1.33 | 4.67 | 0.29 |
| 289 | 31 | 1.33 | 4.67 | 0.29 |

- Son rapor hatası: **1.33 m** (σ95 4.67 m, 31 gözlem); raporların %100'inde hata ≤ σ95
