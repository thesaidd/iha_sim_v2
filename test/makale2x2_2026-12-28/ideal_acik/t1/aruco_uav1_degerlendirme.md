# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t1/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (180.09, 558.69, 0.17); EKF origin 47.3997692, 8.5335787, 0.22 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2904 işlenen, 1781 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1734 | 0 | 0.0 % |
| 25–30 | 24 | 12 | 0 | 0.0 % |
| 30–35 | 23 | 7 | 0 | 0.0 % |
| 35–40 | 21 | 6 | 3 | 50.0 % |
| 40–50 | 20 | 6 | 6 | 100.0 % |
| 50–80 | 18 | 11 | 11 | 100.0 % |
| 80–1e+09 | 17 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.18, %95 2.34, en çok 2.64 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.32, %95 0.46, en çok 0.49 (n=25)
- PnP GERÇEK pozla: medyan 1.11, %95 2.63, en çok 2.99 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.19, %95 2.34, en çok 2.42 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.09, en çok 0.09 (n=25) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.03 (n=25) m
- |roll|: medyan 0.10, %95 0.10, en çok 0.10 (n=25)°
- |pitch|: medyan 0.60, %95 0.60, en çok 0.60 (n=25)°
- |yaw|: medyan 0.83, %95 0.87, en çok 0.87 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 2.30 | 2.67 | 0.86 |
| 58 | 25 | 1.18 | 1.19 | 0.99 |
| 116 | 25 | 1.18 | 1.19 | 0.99 |
| 174 | 25 | 1.18 | 1.19 | 0.99 |
| 231 | 25 | 1.18 | 1.19 | 0.99 |

- Son rapor hatası: **1.18 m** (σ95 1.19 m, 25 gözlem); raporların %99'inde hata ≤ σ95
