# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t7/aruco_log_uav1

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (191.64, 631.11, 0.11); EKF origin 47.3997690, 8.5335784, 0.16 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 3024 işlenen, 1825 beklenen (marker tam görüntüde), 24 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1783 | 0 | 0.0 % |
| 25–30 | 24 | 8 | 0 | 0.0 % |
| 30–35 | 22 | 8 | 1 | 12.5 % |
| 35–40 | 21 | 5 | 2 | 40.0 % |
| 40–50 | 20 | 8 | 8 | 100.0 % |
| 50–80 | 18 | 9 | 9 | 100.0 % |
| 80–1e+09 | 17 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.24, %95 2.03, en çok 2.23 (n=24)
- PnP: medyan 0.98, %95 2.94, en çok 3.88 (n=24)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.19, %95 0.26, en çok 0.26 (n=24)
- PnP GERÇEK pozla: medyan 1.22, %95 3.77, en çok 4.96 (n=24)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.12, %95 2.59, en çok 3.29 (n=24)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.09, en çok 0.09 (n=24) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.03 (n=24) m
- |roll|: medyan 0.26, %95 0.26, en çok 0.26 (n=24)°
- |pitch|: medyan 0.47, %95 0.49, en çok 0.49 (n=24)°
- |yaw|: medyan 0.54, %95 0.58, en çok 0.59 (n=24)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.23 | 8.41 | 0.26 |
| 61 | 24 | 1.15 | 1.96 | 0.58 |
| 122 | 24 | 1.15 | 1.96 | 0.58 |
| 182 | 24 | 1.15 | 1.96 | 0.58 |
| 242 | 24 | 1.15 | 1.96 | 0.58 |

- Son rapor hatası: **1.15 m** (σ95 1.96 m, 24 gözlem); raporların %100'inde hata ≤ σ95
