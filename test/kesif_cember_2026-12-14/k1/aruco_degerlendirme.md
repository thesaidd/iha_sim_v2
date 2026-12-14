# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k1/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.02, -388.52, -0.05); EKF origin 47.3979710, 8.5461640, -0.00 m; senaryo /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2411 işlenen, 8 beklenen (marker tam görüntüde), 8 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.96, %95 1.02, en çok 1.03 (n=8)
- PnP: medyan 0.23, %95 0.43, en çok 0.44 (n=8)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.03, %95 0.06, en çok 0.06 (n=8)
- PnP GERÇEK pozla: medyan 1.46, %95 1.74, en çok 1.80 (n=8)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.04, %95 1.21, en çok 1.23 (n=8)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.04, en çok 0.04 (n=8) m
- düşey (D): medyan 0.05, %95 0.05, en çok 0.05 (n=8) m
- |roll|: medyan 0.41, %95 0.41, en çok 0.41 (n=8)°
- |pitch|: medyan 0.11, %95 0.17, en çok 0.18 (n=8)°
- |yaw|: medyan 0.07, %95 0.07, en çok 0.07 (n=8)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 1.03 | 4.53 | 0.23 |
| 51 | 8 | 0.96 | 2.31 | 0.42 |
| 101 | 8 | 0.96 | 2.31 | 0.42 |
| 151 | 8 | 0.96 | 2.31 | 0.42 |
| 200 | 8 | 0.96 | 2.31 | 0.42 |

- Son rapor hatası: **0.96 m** (σ95 2.31 m, 8 gözlem); raporların %100'inde hata ≤ σ95
