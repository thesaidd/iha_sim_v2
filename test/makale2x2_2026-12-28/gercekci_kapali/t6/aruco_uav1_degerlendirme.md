# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t6/aruco_log_uav1

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (196.75, 511.15, -2.15); EKF origin 47.3997717, 8.5335777, -2.10 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 2666 işlenen, 1519 beklenen (marker tam görüntüde), 16 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +10 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1477 | 0 | 0.0 % |
| 25–30 | 21 | 9 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 18 | 5 | 0 | 0.0 % |
| 40–50 | 17 | 5 | 0 | 0.0 % |
| 50–80 | 15 | 8 | 8 | 100.0 % |
| 80–1e+09 | 13 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.88, %95 1.33, en çok 1.39 (n=16)
- PnP: medyan 1.02, %95 1.75, en çok 2.03 (n=16)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.95, %95 4.73, en çok 4.80 (n=16)
- PnP GERÇEK pozla: medyan 0.54, %95 1.39, en çok 1.75 (n=16)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.61, %95 20.91, en çok 20.93 (n=16)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.20, %95 0.21, en çok 0.21 (n=16) m
- düşey (D): medyan 1.77, %95 1.79, en çok 1.79 (n=16) m
- |roll|: medyan 0.08, %95 0.11, en çok 0.11 (n=16)°
- |pitch|: medyan 0.24, %95 0.25, en çok 0.26 (n=16)°
- |yaw|: medyan 1.16, %95 1.23, en çok 1.23 (n=16)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.27 | 7.50 | 0.17 |
| 54 | 16 | 0.88 | 5.93 | 0.15 |
| 107 | 16 | 0.88 | 5.93 | 0.15 |
| 160 | 16 | 0.88 | 5.93 | 0.15 |
| 213 | 16 | 0.88 | 5.93 | 0.15 |

- Son rapor hatası: **0.88 m** (σ95 5.93 m, 16 gözlem); raporların %100'inde hata ≤ σ95
