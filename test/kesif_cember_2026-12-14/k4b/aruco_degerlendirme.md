# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k4b/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (396.76, -332.15, -0.04); EKF origin 47.3979713, 8.5461639, 0.01 m; senaryo /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k4b/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 3332 işlenen, 29 beklenen (marker tam görüntüde), 28 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 19 | 18 | 94.7 % |
| 35–40 | 99 | 10 | 10 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.96, %95 1.08, en çok 1.09 (n=28)
- PnP: medyan 1.03, %95 1.23, en çok 1.30 (n=28)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.09, en çok 0.09 (n=28)
- PnP GERÇEK pozla: medyan 0.54, %95 0.73, en çok 0.82 (n=28)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.00, %95 1.42, en çok 1.49 (n=28)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.07, en çok 0.07 (n=28) m
- düşey (D): medyan 0.04, %95 0.05, en çok 0.05 (n=28) m
- |roll|: medyan 0.08, %95 0.08, en çok 0.08 (n=28)°
- |pitch|: medyan 0.44, %95 0.47, en çok 0.48 (n=28)°
- |yaw|: medyan 0.56, %95 0.64, en çok 0.65 (n=28)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 1.09 | 3.92 | 0.28 |
| 64 | 28 | 0.97 | 1.68 | 0.58 |
| 128 | 28 | 0.97 | 1.68 | 0.58 |
| 192 | 28 | 0.97 | 1.68 | 0.58 |
| 255 | 28 | 0.97 | 1.68 | 0.58 |

- Son rapor hatası: **0.97 m** (σ95 1.68 m, 28 gözlem); raporların %100'inde hata ≤ σ95
