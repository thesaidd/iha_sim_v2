# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t6/aruco_log_uav1

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (198.61, 512.32, 1.47); EKF origin 47.3997549, 8.5335622, 1.52 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 2983 işlenen, 1626 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -120 ms (medyan fark 0.87 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1576 | 0 | 0.0 % |
| 25–30 | 22 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 19 | 5 | 0 | 0.0 % |
| 40–50 | 17 | 8 | 0 | 0.0 % |
| 50–80 | 15 | 11 | 11 | 100.0 % |
| 80–1e+09 | 13 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.80, %95 1.92, en çok 1.92 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.80, %95 5.08, en çok 5.19 (n=19)
- PnP GERÇEK pozla: medyan 0.60, %95 1.33, en çok 1.67 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.98, %95 20.43, en çok 20.46 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.74, %95 1.75, en çok 1.75 (n=19) m
- düşey (D): medyan 1.56, %95 1.59, en çok 1.59 (n=19) m
- |roll|: medyan 0.52, %95 0.54, en çok 0.54 (n=19)°
- |pitch|: medyan 0.36, %95 0.40, en çok 0.40 (n=19)°
- |yaw|: medyan 1.61, %95 1.64, en çok 1.64 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.71 | 4.93 | 0.35 |
| 53 | 19 | 1.75 | 4.27 | 0.41 |
| 105 | 19 | 1.75 | 4.27 | 0.41 |
| 157 | 19 | 1.75 | 4.27 | 0.41 |
| 209 | 19 | 1.75 | 4.27 | 0.41 |

- Son rapor hatası: **1.75 m** (σ95 4.27 m, 19 gözlem); raporların %100'inde hata ≤ σ95
