# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t20/aruco_log_uav1

- Gerçek hedef: ENU (-444.5552, 324.7025) → (47.4008915, 8.5402744); geolocator NED (124.81, 503.93, 0.16); EKF origin 47.3997692, 8.5335790, 0.21 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t20/senaryo.json (yaw -84.1°); gz→NED dönüşümü wgs84
- Kare: 3967 işlenen, 2699 beklenen (marker tam görüntüde), 26 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2655 | 0 | 0.0 % |
| 25–30 | 24 | 9 | 0 | 0.0 % |
| 30–35 | 22 | 7 | 0 | 0.0 % |
| 35–40 | 21 | 6 | 4 | 66.7 % |
| 40–50 | 20 | 6 | 6 | 100.0 % |
| 50–80 | 18 | 11 | 11 | 100.0 % |
| 80–1e+09 | 16 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.69, %95 1.15, en çok 1.19 (n=26)
- PnP: medyan 1.21, %95 2.76, en çok 3.18 (n=26)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.32, %95 0.43, en çok 0.44 (n=26)
- PnP GERÇEK pozla: medyan 1.15, %95 3.11, en çok 3.56 (n=26)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.10, %95 2.28, en çok 2.34 (n=26)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.08, en çok 0.08 (n=26) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.04 (n=26) m
- |roll|: medyan 0.12, %95 0.13, en çok 0.13 (n=26)°
- |pitch|: medyan 0.27, %95 0.27, en çok 0.27 (n=26)°
- |yaw|: medyan 0.74, %95 0.75, en çok 0.75 (n=26)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 1.17 | 6.26 | 0.19 |
| 58 | 26 | 0.65 | 2.00 | 0.32 |
| 115 | 26 | 0.65 | 2.00 | 0.32 |
| 172 | 26 | 0.65 | 2.00 | 0.32 |
| 229 | 26 | 0.65 | 2.00 | 0.32 |

- Son rapor hatası: **0.65 m** (σ95 2.00 m, 26 gözlem); raporların %100'inde hata ≤ σ95
