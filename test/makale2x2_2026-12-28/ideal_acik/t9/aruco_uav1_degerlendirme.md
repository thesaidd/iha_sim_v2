# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t9/aruco_log_uav1

- Gerçek hedef: ENU (-314.7316, 314.7322) → (47.4008019, 8.5419943); geolocator NED (114.85, 633.36, 0.15); EKF origin 47.3997693, 8.5335791, 0.20 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t9/senaryo.json (yaw 49.9°); gz→NED dönüşümü wgs84
- Kare: 2843 işlenen, 1759 beklenen (marker tam görüntüde), 20 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1720 | 0 | 0.0 % |
| 25–30 | 24 | 8 | 0 | 0.0 % |
| 30–35 | 23 | 7 | 0 | 0.0 % |
| 35–40 | 21 | 5 | 2 | 40.0 % |
| 40–50 | 20 | 7 | 6 | 85.7 % |
| 50–80 | 18 | 8 | 8 | 100.0 % |
| 80–1e+09 | 16 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.01, %95 2.28, en çok 7.40 (n=20)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.29, %95 0.37, en çok 0.38 (n=20)
- PnP GERÇEK pozla: medyan 1.16, %95 2.72, en çok 8.12 (n=20)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.87, %95 2.20, en çok 3.27 (n=20)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.07, en çok 0.07 (n=20) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.04 (n=20) m
- |roll|: medyan 0.11, %95 0.11, en çok 0.11 (n=20)°
- |pitch|: medyan 0.20, %95 0.22, en çok 0.22 (n=20)°
- |yaw|: medyan 0.24, %95 0.26, en çok 0.26 (n=20)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 7.40 | 3.77 | 1.96 |
| 59 | 20 | 1.26 | 1.25 | 1.01 |
| 117 | 20 | 1.26 | 1.25 | 1.01 |
| 175 | 20 | 1.26 | 1.25 | 1.01 |
| 232 | 20 | 1.26 | 1.25 | 1.01 |

- Son rapor hatası: **1.26 m** (σ95 1.25 m, 20 gözlem); raporların %0'inde hata ≤ σ95
