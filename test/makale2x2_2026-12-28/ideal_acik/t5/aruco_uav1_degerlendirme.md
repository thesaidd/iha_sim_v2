# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t5/aruco_log_uav1

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (156.19, 512.30, 0.15); EKF origin 47.3997692, 8.5335789, 0.20 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3488 işlenen, 1946 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1906 | 0 | 0.0 % |
| 25–30 | 25 | 11 | 0 | 0.0 % |
| 30–35 | 23 | 3 | 0 | 0.0 % |
| 35–40 | 22 | 5 | 1 | 20.0 % |
| 40–50 | 21 | 6 | 6 | 100.0 % |
| 50–80 | 18 | 11 | 11 | 100.0 % |
| 80–1e+09 | 17 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.10, %95 3.60, en çok 5.58 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.27, %95 0.36, en çok 0.38 (n=22)
- PnP GERÇEK pozla: medyan 1.07, %95 4.07, en çok 6.11 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.20, %95 3.02, en çok 3.27 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.08, en çok 0.08 (n=22) m
- düşey (D): medyan 0.01, %95 0.04, en çok 0.04 (n=22) m
- |roll|: medyan 0.19, %95 0.20, en çok 0.20 (n=22)°
- |pitch|: medyan 0.14, %95 0.15, en çok 0.15 (n=22)°
- |yaw|: medyan 0.80, %95 0.82, en çok 0.82 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 2.85 | 1.91 | 1.49 |
| 57 | 22 | 1.27 | 1.21 | 1.05 |
| 113 | 22 | 1.27 | 1.21 | 1.05 |
| 169 | 22 | 1.27 | 1.21 | 1.05 |
| 225 | 22 | 1.27 | 1.21 | 1.05 |

- Son rapor hatası: **1.27 m** (σ95 1.21 m, 22 gözlem); raporların %0'inde hata ≤ σ95
