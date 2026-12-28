# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t3/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (315.41, -372.70, 0.02); EKF origin 47.3979713, 8.5461635, 0.07 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3509 işlenen, 35 beklenen (marker tam görüntüde), 34 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 11 | 11 | 100.0 % |
| 35–40 | 100 | 24 | 23 | 95.8 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.22, %95 0.46, en çok 0.48 (n=34)
- PnP: medyan 0.32, %95 0.62, en çok 0.70 (n=34)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.11, en çok 0.12 (n=34)
- PnP GERÇEK pozla: medyan 0.56, %95 0.96, en çok 1.02 (n=34)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.06, %95 2.08, en çok 2.36 (n=34)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.04, en çok 0.04 (n=34) m
- düşey (D): medyan 0.01, %95 0.03, en çok 0.03 (n=34) m
- |roll|: medyan 0.02, %95 0.03, en çok 0.03 (n=34)°
- |pitch|: medyan 0.01, %95 0.02, en çok 0.02 (n=34)°
- |yaw|: medyan 0.51, %95 0.55, en çok 0.55 (n=34)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 0.46 | 3.99 | 0.11 |
| 72 | 34 | 0.20 | 3.45 | 0.06 |
| 144 | 34 | 0.20 | 3.45 | 0.06 |
| 216 | 34 | 0.20 | 3.45 | 0.06 |
| 287 | 34 | 0.20 | 3.45 | 0.06 |

- Son rapor hatası: **0.20 m** (σ95 3.45 m, 34 gözlem); raporların %100'inde hata ≤ σ95
