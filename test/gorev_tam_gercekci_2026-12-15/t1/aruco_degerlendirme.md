# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t1/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (381.23, -388.17, 1.10); EKF origin 47.3979601, 8.5461594, 1.15 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3639 işlenen, 26 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -40 ms (medyan fark 0.82 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 26 | 21 | 80.8 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.90, %95 3.10, en çok 3.23 (n=21)
- PnP: medyan 2.13, %95 3.23, en çok 3.27 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.04, %95 1.44, en çok 1.47 (n=21)
- PnP GERÇEK pozla: medyan 2.12, %95 2.52, en çok 2.53 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.79, %95 24.01, en çok 24.26 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.94, %95 0.97, en çok 0.97 (n=21) m
- düşey (D): medyan 1.34, %95 1.38, en çok 1.39 (n=21) m
- |roll|: medyan 0.41, %95 0.46, en çok 0.47 (n=21)°
- |pitch|: medyan 0.25, %95 0.41, en çok 0.43 (n=21)°
- |yaw|: medyan 2.11, %95 2.70, en çok 2.76 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 3.23 | 6.20 | 0.52 |
| 108 | 21 | 2.03 | 4.80 | 0.42 |
| 215 | 21 | 2.03 | 4.80 | 0.42 |
| 322 | 21 | 2.03 | 4.80 | 0.42 |
| 429 | 21 | 2.03 | 4.80 | 0.42 |

- Son rapor hatası: **2.03 m** (σ95 4.80 m, 21 gözlem); raporların %100'inde hata ≤ σ95
