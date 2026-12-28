# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t12/aruco_log_uav1

- Gerçek hedef: ENU (-415.9125, 324.0125) → (47.4008853, 8.5406539); geolocator NED (124.10, 532.51, 0.13); EKF origin 47.3997694, 8.5335786, 0.18 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t12/senaryo.json (yaw -120.1°); gz→NED dönüşümü wgs84
- Kare: 4477 işlenen, 3087 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 3048 | 0 | 0.0 % |
| 25–30 | 24 | 10 | 0 | 0.0 % |
| 30–35 | 22 | 6 | 0 | 0.0 % |
| 35–40 | 21 | 3 | 2 | 66.7 % |
| 40–50 | 20 | 6 | 5 | 83.3 % |
| 50–80 | 18 | 9 | 9 | 100.0 % |
| 80–1e+09 | 17 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.19, %95 0.30, en çok 0.33 (n=21)
- PnP: medyan 0.69, %95 2.10, en çok 2.91 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.21, %95 0.29, en çok 0.30 (n=21)
- PnP GERÇEK pozla: medyan 0.82, %95 2.55, en çok 3.49 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.02, %95 2.17, en çok 2.25 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.05, en çok 0.05 (n=21) m
- düşey (D): medyan 0.03, %95 0.04, en çok 0.04 (n=21) m
- |roll|: medyan 0.21, %95 0.22, en çok 0.22 (n=21)°
- |pitch|: medyan 0.10, %95 0.10, en çok 0.11 (n=21)°
- |yaw|: medyan 0.31, %95 0.33, en çok 0.33 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 0.28 | 3.71 | 0.08 |
| 58 | 21 | 0.20 | 1.87 | 0.11 |
| 116 | 21 | 0.20 | 1.87 | 0.11 |
| 174 | 21 | 0.20 | 1.87 | 0.11 |
| 231 | 21 | 0.20 | 1.87 | 0.11 |

- Son rapor hatası: **0.20 m** (σ95 1.87 m, 21 gözlem); raporların %100'inde hata ≤ σ95
