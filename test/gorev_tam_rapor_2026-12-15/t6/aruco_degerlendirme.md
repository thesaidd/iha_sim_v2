# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t6/aruco_log

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (396.95, -436.11, -0.06); EKF origin 47.3979712, 8.5461636, -0.01 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 3379 işlenen, 4 beklenen (marker tam görüntüde), 4 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +nan ms (medyan fark nan m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 25–30 | 100 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.28, %95 0.29, en çok 0.29 (n=4)
- PnP: medyan 0.38, %95 0.59, en çok 0.63 (n=4)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.23, %95 0.25, en çok 0.25 (n=4)
- PnP GERÇEK pozla: medyan 2.21, %95 2.38, en çok 2.40 (n=4)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.55, %95 2.82, en çok 2.86 (n=4)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.05, en çok 0.05 (n=4) m
- düşey (D): medyan 0.04, %95 0.04, en çok 0.04 (n=4) m
- |roll|: medyan 0.06, %95 0.07, en çok 0.07 (n=4)°
- |pitch|: medyan 0.23, %95 0.23, en çok 0.23 (n=4)°
- |yaw|: medyan 0.03, %95 0.04, en çok 0.04 (n=4)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 0.28 | 3.00 | 0.09 |
| 63 | 4 | 0.28 | 3.00 | 0.09 |
| 126 | 4 | 0.28 | 3.00 | 0.09 |
| 188 | 4 | 0.28 | 3.00 | 0.09 |
| 250 | 4 | 0.28 | 3.00 | 0.09 |

- Son rapor hatası: **0.28 m** (σ95 3.00 m, 4 gözlem); raporların %100'inde hata ≤ σ95
