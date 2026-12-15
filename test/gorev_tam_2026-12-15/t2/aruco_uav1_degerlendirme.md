# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t2/aruco_log_uav1

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (248.00, 557.27, 0.12); EKF origin 47.3997693, 8.5335787, 0.17 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 2788 işlenen, 478 beklenen (marker tam görüntüde), 16 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 35 | 450 | 0 | 0.0 % |
| 25–30 | 25 | 7 | 0 | 0.0 % |
| 30–35 | 23 | 4 | 1 | 25.0 % |
| 35–40 | 22 | 3 | 1 | 33.3 % |
| 40–50 | 21 | 7 | 7 | 100.0 % |
| 50–80 | 19 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.17, %95 1.49, en çok 1.55 (n=16)
- PnP: medyan 1.24, %95 3.04, en çok 3.52 (n=16)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.28, %95 0.36, en çok 0.38 (n=16)
- PnP GERÇEK pozla: medyan 1.21, %95 3.50, en çok 3.97 (n=16)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.45, %95 2.84, en çok 3.27 (n=16)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.08, en çok 0.08 (n=16) m
- düşey (D): medyan 0.05, %95 0.05, en çok 0.05 (n=16) m
- |roll|: medyan 0.03, %95 0.05, en çok 0.05 (n=16)°
- |pitch|: medyan 0.12, %95 0.13, en çok 0.13 (n=16)°
- |yaw|: medyan 0.90, %95 0.93, en çok 0.94 (n=16)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 1.55 | 8.89 | 0.17 |
| 62 | 16 | 1.08 | 2.43 | 0.44 |
| 123 | 16 | 1.08 | 2.43 | 0.44 |
| 184 | 16 | 1.08 | 2.43 | 0.44 |
| 244 | 16 | 1.08 | 2.43 | 0.44 |

- Son rapor hatası: **1.08 m** (σ95 2.43 m, 16 gözlem); raporların %100'inde hata ≤ σ95
