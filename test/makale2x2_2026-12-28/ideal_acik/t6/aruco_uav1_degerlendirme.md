# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t6/aruco_log_uav1

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (197.02, 511.06, 0.16); EKF origin 47.3997692, 8.5335789, 0.21 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 2837 işlenen, 1601 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.09 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1567 | 0 | 0.0 % |
| 25–30 | 24 | 10 | 0 | 0.0 % |
| 30–35 | 23 | 4 | 1 | 25.0 % |
| 35–40 | 22 | 4 | 1 | 25.0 % |
| 40–50 | 20 | 4 | 4 | 100.0 % |
| 50–80 | 18 | 9 | 9 | 100.0 % |
| 80–1e+09 | 17 | 3 | 3 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.00, %95 2.55, en çok 3.17 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.31, %95 0.44, en çok 0.50 (n=18)
- PnP GERÇEK pozla: medyan 1.08, %95 3.24, en çok 4.67 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.35, %95 2.68, en çok 2.70 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.09, %95 0.10, en çok 0.10 (n=18) m
- düşey (D): medyan 0.04, %95 0.05, en çok 0.05 (n=18) m
- |roll|: medyan 0.32, %95 0.33, en çok 0.33 (n=18)°
- |pitch|: medyan 0.13, %95 0.13, en çok 0.13 (n=18)°
- |yaw|: medyan 0.36, %95 0.37, en çok 0.37 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 3.17 | 3.98 | 0.80 |
| 56 | 18 | 1.17 | 1.27 | 0.92 |
| 111 | 18 | 1.17 | 1.27 | 0.92 |
| 166 | 18 | 1.17 | 1.27 | 0.92 |
| 221 | 18 | 1.17 | 1.27 | 0.92 |

- Son rapor hatası: **1.17 m** (σ95 1.27 m, 18 gözlem); raporların %99'inde hata ≤ σ95
