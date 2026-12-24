# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t6_kapali/aruco_log_uav1

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (198.16, 511.63, 2.19); EKF origin 47.3997590, 8.5335713, 2.24 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t6_kapali/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 3154 işlenen, 1713 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -110 ms (medyan fark 0.88 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1668 | 0 | 0.0 % |
| 25–30 | 23 | 9 | 0 | 0.0 % |
| 30–35 | 21 | 5 | 0 | 0.0 % |
| 35–40 | 20 | 6 | 0 | 0.0 % |
| 40–50 | 19 | 8 | 2 | 25.0 % |
| 50–80 | 17 | 11 | 11 | 100.0 % |
| 80–1e+09 | 15 | 6 | 5 | 83.3 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 4.20, %95 4.95, en çok 5.02 (n=18)
- PnP: medyan 1.08, %95 1.48, en çok 1.51 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 5.44, %95 6.83, en çok 6.96 (n=18)
- PnP GERÇEK pozla: medyan 0.79, %95 1.64, en çok 1.82 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.48, %95 20.05, en çok 20.31 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.62, %95 1.63, en çok 1.63 (n=18) m
- düşey (D): medyan 1.34, %95 1.36, en çok 1.36 (n=18) m
- |roll|: medyan 0.30, %95 0.32, en çok 0.33 (n=18)°
- |pitch|: medyan 0.16, %95 0.20, en çok 0.20 (n=18)°
- |yaw|: medyan 0.21, %95 0.23, en çok 0.23 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 4.73 | 6.90 | 0.68 |
| 51 | 18 | 3.95 | 5.95 | 0.66 |
| 102 | 18 | 3.95 | 5.95 | 0.66 |
| 152 | 18 | 3.95 | 5.95 | 0.66 |
| 202 | 18 | 3.95 | 5.95 | 0.66 |

- Son rapor hatası: **3.95 m** (σ95 5.95 m, 18 gözlem); raporların %100'inde hata ≤ σ95
