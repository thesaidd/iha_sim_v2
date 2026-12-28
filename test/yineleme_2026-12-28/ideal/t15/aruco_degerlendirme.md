# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t15/aruco_log

- Gerçek hedef: ENU (-354.21, 453.0179) → (47.4020456, 8.5414712); geolocator NED (453.12, -353.16, 0.03); EKF origin 47.3979708, 8.5461636, 0.08 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t15/senaryo.json (yaw -95.0°); gz→NED dönüşümü wgs84
- Kare: 3271 işlenen, 26 beklenen (marker tam görüntüde), 26 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 11 | 11 | 100.0 % |
| 35–40 | 100 | 15 | 15 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.82, %95 0.86, en çok 0.86 (n=26)
- PnP: medyan 1.01, %95 1.14, en çok 1.16 (n=26)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.04, %95 0.07, en çok 0.07 (n=26)
- PnP GERÇEK pozla: medyan 0.76, %95 0.88, en çok 1.04 (n=26)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.02, %95 1.43, en çok 1.54 (n=26)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.05, en çok 0.05 (n=26) m
- düşey (D): medyan 0.03, %95 0.05, en çok 0.05 (n=26) m
- |roll|: medyan 0.32, %95 0.35, en çok 0.35 (n=26)°
- |pitch|: medyan 0.32, %95 0.33, en çok 0.33 (n=26)°
- |yaw|: medyan 0.03, %95 0.05, en çok 0.06 (n=26)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 0.78 | 2.32 | 0.33 |
| 73 | 26 | 0.82 | 1.75 | 0.47 |
| 146 | 26 | 0.82 | 1.75 | 0.47 |
| 218 | 26 | 0.82 | 1.75 | 0.47 |
| 290 | 26 | 0.82 | 1.75 | 0.47 |

- Son rapor hatası: **0.82 m** (σ95 1.75 m, 26 gözlem); raporların %100'inde hata ≤ σ95
