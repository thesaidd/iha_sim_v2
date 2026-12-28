# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t8/aruco_log_uav1

- Gerçek hedef: ENU (-371.706, 403.9104) → (47.4016039, 8.5412395); geolocator NED (204.02, 576.54, 0.21); EKF origin 47.3997694, 8.5335791, 0.26 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t8/senaryo.json (yaw 45.5°); gz→NED dönüşümü wgs84
- Kare: 3016 işlenen, 1944 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1905 | 0 | 0.0 % |
| 25–30 | 24 | 7 | 0 | 0.0 % |
| 30–35 | 22 | 6 | 0 | 0.0 % |
| 35–40 | 21 | 6 | 2 | 33.3 % |
| 40–50 | 20 | 7 | 6 | 85.7 % |
| 50–80 | 18 | 8 | 8 | 100.0 % |
| 80–1e+09 | 17 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.07, %95 1.94, en çok 2.50 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.43, %95 0.56, en çok 0.56 (n=21)
- PnP GERÇEK pozla: medyan 1.16, %95 2.34, en çok 3.01 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.29, %95 2.71, en çok 2.71 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.06 (n=21) m
- düşey (D): medyan 0.01, %95 0.04, en çok 0.04 (n=21) m
- |roll|: medyan 0.27, %95 0.28, en çok 0.28 (n=21)°
- |pitch|: medyan 0.13, %95 0.13, en çok 0.13 (n=21)°
- |yaw|: medyan 0.62, %95 0.63, en çok 0.63 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.50 | 3.47 | 0.72 |
| 63 | 21 | 1.06 | 1.21 | 0.88 |
| 126 | 21 | 1.06 | 1.21 | 0.88 |
| 188 | 21 | 1.06 | 1.21 | 0.88 |
| 250 | 21 | 1.06 | 1.21 | 0.88 |

- Son rapor hatası: **1.06 m** (σ95 1.21 m, 21 gözlem); raporların %99'inde hata ≤ σ95
