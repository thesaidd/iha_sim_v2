# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t7/aruco_log_uav1

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (191.59, 631.09, 0.12); EKF origin 47.3997695, 8.5335788, 0.17 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 2756 işlenen, 1661 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1623 | 0 | 0.0 % |
| 25–30 | 24 | 11 | 0 | 0.0 % |
| 30–35 | 22 | 5 | 1 | 20.0 % |
| 35–40 | 21 | 4 | 2 | 50.0 % |
| 40–50 | 20 | 6 | 4 | 66.7 % |
| 50–80 | 18 | 8 | 8 | 100.0 % |
| 80–1e+09 | 17 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.98, %95 3.52, en çok 4.05 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.22, %95 0.28, en çok 0.30 (n=19)
- PnP GERÇEK pozla: medyan 1.04, %95 4.19, en çok 4.84 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.13, %95 2.65, en çok 2.69 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.07, en çok 0.07 (n=19) m
- düşey (D): medyan 0.01, %95 0.03, en çok 0.03 (n=19) m
- |roll|: medyan 0.34, %95 0.35, en çok 0.35 (n=19)°
- |pitch|: medyan 0.08, %95 0.08, en çok 0.08 (n=19)°
- |yaw|: medyan 0.52, %95 0.53, en çok 0.53 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 4.05 | 3.71 | 1.09 |
| 62 | 19 | 1.13 | 1.23 | 0.92 |
| 123 | 19 | 1.13 | 1.23 | 0.92 |
| 184 | 19 | 1.13 | 1.23 | 0.92 |
| 244 | 19 | 1.13 | 1.23 | 0.92 |

- Son rapor hatası: **1.13 m** (σ95 1.23 m, 19 gözlem); raporların %99'inde hata ≤ σ95
