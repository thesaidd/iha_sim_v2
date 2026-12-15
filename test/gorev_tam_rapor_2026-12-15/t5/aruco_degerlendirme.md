# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t5/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.13, -434.88, -0.06); EKF origin 47.3979711, 8.5461638, -0.01 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3564 işlenen, 22 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 18 | 18 | 100.0 % |
| 35–40 | 100 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.50, %95 0.66, en çok 0.66 (n=22)
- PnP: medyan 0.80, %95 0.93, en çok 0.97 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.09, en çok 0.09 (n=22)
- PnP GERÇEK pozla: medyan 0.64, %95 0.92, en çok 1.00 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.98, %95 1.38, en çok 1.42 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.08, en çok 0.08 (n=22) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.03 (n=22) m
- |roll|: medyan 0.25, %95 0.26, en çok 0.26 (n=22)°
- |pitch|: medyan 0.02, %95 0.04, en çok 0.04 (n=22)°
- |yaw|: medyan 0.30, %95 0.31, en çok 0.32 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 0.65 | 2.56 | 0.26 |
| 64 | 22 | 0.52 | 1.74 | 0.30 |
| 127 | 22 | 0.52 | 1.74 | 0.30 |
| 190 | 22 | 0.52 | 1.74 | 0.30 |
| 252 | 22 | 0.52 | 1.74 | 0.30 |

- Son rapor hatası: **0.52 m** (σ95 1.74 m, 22 gözlem); raporların %100'inde hata ≤ σ95
