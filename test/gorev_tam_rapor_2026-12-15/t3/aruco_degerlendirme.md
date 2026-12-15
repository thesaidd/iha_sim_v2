# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t3/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (315.40, -372.69, -0.03); EKF origin 47.3979713, 8.5461634, 0.02 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3795 işlenen, 35 beklenen (marker tam görüntüde), 34 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 8 | 7 | 87.5 % |
| 35–40 | 100 | 27 | 27 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.87, %95 0.92, en çok 0.93 (n=34)
- PnP: medyan 0.92, %95 1.12, en çok 1.26 (n=34)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.10, en çok 0.11 (n=34)
- PnP GERÇEK pozla: medyan 0.61, %95 0.93, en çok 0.98 (n=34)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.12, %95 1.59, en çok 1.76 (n=34)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.06 (n=34) m
- düşey (D): medyan 0.02, %95 0.05, en çok 0.06 (n=34) m
- |roll|: medyan 0.15, %95 0.16, en çok 0.16 (n=34)°
- |pitch|: medyan 0.33, %95 0.35, en çok 0.35 (n=34)°
- |yaw|: medyan 0.50, %95 0.52, en çok 0.52 (n=34)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 8 | 0.91 | 2.05 | 0.44 |
| 87 | 34 | 0.86 | 1.68 | 0.51 |
| 173 | 34 | 0.86 | 1.68 | 0.51 |
| 259 | 34 | 0.86 | 1.68 | 0.51 |
| 344 | 34 | 0.86 | 1.68 | 0.51 |

- Son rapor hatası: **0.86 m** (σ95 1.68 m, 34 gözlem); raporların %100'inde hata ≤ σ95
