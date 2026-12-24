# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t9/aruco_log_uav1

- Gerçek hedef: ENU (-314.7316, 314.7322) → (47.4008019, 8.5419943); geolocator NED (114.63, 633.42, -1.57); EKF origin 47.3997712, 8.5335783, -1.52 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t9/senaryo.json (yaw 49.9°); gz→NED dönüşümü wgs84
- Kare: 2871 işlenen, 1730 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +10 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1680 | 0 | 0.0 % |
| 25–30 | 22 | 12 | 0 | 0.0 % |
| 30–35 | 20 | 6 | 0 | 0.0 % |
| 35–40 | 19 | 5 | 0 | 0.0 % |
| 40–50 | 17 | 8 | 2 | 25.0 % |
| 50–80 | 15 | 11 | 10 | 90.9 % |
| 80–1e+09 | 14 | 8 | 7 | 87.5 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.74, %95 1.56, en çok 1.81 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 2.73, %95 3.17, en çok 3.22 (n=19)
- PnP GERÇEK pozla: medyan 0.70, %95 1.78, en çok 2.03 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.69, %95 21.45, en çok 21.50 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.10, en çok 0.10 (n=19) m
- düşey (D): medyan 1.71, %95 1.76, en çok 1.76 (n=19) m
- |roll|: medyan 0.07, %95 0.10, en çok 0.10 (n=19)°
- |pitch|: medyan 0.33, %95 0.34, en çok 0.34 (n=19)°
- |yaw|: medyan 0.11, %95 0.12, en çok 0.12 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 1.67 | 5.42 | 0.31 |
| 54 | 19 | 0.84 | 4.36 | 0.19 |
| 108 | 19 | 0.84 | 4.36 | 0.19 |
| 162 | 19 | 0.84 | 4.36 | 0.19 |
| 215 | 19 | 0.84 | 4.36 | 0.19 |

- Son rapor hatası: **0.84 m** (σ95 4.36 m, 19 gözlem); raporların %100'inde hata ≤ σ95
