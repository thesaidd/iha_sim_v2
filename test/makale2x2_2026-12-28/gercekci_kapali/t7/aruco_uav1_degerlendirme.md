# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t7/aruco_log_uav1

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (189.80, 629.81, 0.09); EKF origin 47.3997856, 8.5335957, 0.14 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 2534 işlenen, 1533 beklenen (marker tam görüntüde), 11 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +120 ms (medyan fark 1.15 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1507 | 0 | 0.0 % |
| 25–30 | 21 | 6 | 0 | 0.0 % |
| 30–35 | 20 | 3 | 0 | 0.0 % |
| 35–40 | 19 | 1 | 0 | 0.0 % |
| 40–50 | 17 | 7 | 2 | 28.6 % |
| 50–80 | 15 | 6 | 6 | 100.0 % |
| 80–1e+09 | 13 | 3 | 3 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.25, %95 1.34, en çok 1.35 (n=11)
- PnP: medyan 2.46, %95 3.25, en çok 3.40 (n=11)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.03, %95 1.56, en çok 1.62 (n=11)
- PnP GERÇEK pozla: medyan 0.73, %95 1.76, en çok 1.90 (n=11)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.20, %95 21.24, en çok 21.25 (n=11)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.90, %95 1.92, en çok 1.92 (n=11) m
- düşey (D): medyan 0.18, %95 0.20, en çok 0.21 (n=11) m
- |roll|: medyan 0.09, %95 0.09, en çok 0.09 (n=11)°
- |pitch|: medyan 0.18, %95 0.19, en çok 0.19 (n=11)°
- |yaw|: medyan 0.25, %95 0.26, en çok 0.26 (n=11)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 1.25 | 8.71 | 0.14 |
| 59 | 11 | 1.27 | 6.35 | 0.20 |
| 117 | 11 | 1.27 | 6.35 | 0.20 |
| 175 | 11 | 1.27 | 6.35 | 0.20 |
| 233 | 11 | 1.27 | 6.35 | 0.20 |

- Son rapor hatası: **1.27 m** (σ95 6.35 m, 11 gözlem); raporların %100'inde hata ≤ σ95
