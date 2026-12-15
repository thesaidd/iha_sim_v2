# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t4/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (396.81, -332.14, -0.08); EKF origin 47.3979709, 8.5461638, -0.03 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 3291 işlenen, 31 beklenen (marker tam görüntüde), 31 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 21 | 21 | 100.0 % |
| 35–40 | 100 | 10 | 10 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.40, %95 0.49, en çok 0.53 (n=31)
- PnP: medyan 0.60, %95 0.72, en çok 0.80 (n=31)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.07, %95 0.11, en çok 0.11 (n=31)
- PnP GERÇEK pozla: medyan 0.52, %95 1.03, en çok 1.12 (n=31)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.08, %95 1.53, en çok 1.56 (n=31)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.07, en çok 0.07 (n=31) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.03 (n=31) m
- |roll|: medyan 0.19, %95 0.20, en çok 0.20 (n=31)°
- |pitch|: medyan 0.01, %95 0.02, en çok 0.03 (n=31)°
- |yaw|: medyan 0.49, %95 0.51, en çok 0.51 (n=31)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 0.31 | 2.46 | 0.13 |
| 79 | 31 | 0.39 | 1.68 | 0.23 |
| 157 | 31 | 0.39 | 1.68 | 0.23 |
| 235 | 31 | 0.39 | 1.68 | 0.23 |
| 313 | 31 | 0.39 | 1.68 | 0.23 |

- Son rapor hatası: **0.39 m** (σ95 1.68 m, 31 gözlem); raporların %100'inde hata ≤ σ95
