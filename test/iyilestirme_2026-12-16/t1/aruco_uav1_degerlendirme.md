# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t1/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (180.25, 558.55, -1.01); EKF origin 47.3997677, 8.5335806, -0.96 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3002 işlenen, 1735 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1686 | 0 | 0.0 % |
| 25–30 | 22 | 9 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 18 | 9 | 1 | 11.1 % |
| 50–80 | 16 | 9 | 9 | 100.0 % |
| 80–1e+09 | 14 | 9 | 8 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.96, %95 1.28, en çok 1.30 (n=18)
- PnP: medyan 0.63, %95 1.40, en çok 1.59 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.48, %95 1.58, en çok 1.59 (n=18)
- PnP GERÇEK pozla: medyan 0.60, %95 1.58, en çok 1.68 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.42, %95 20.19, en çok 20.31 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.10, en çok 0.10 (n=18) m
- düşey (D): medyan 1.37, %95 1.41, en çok 1.41 (n=18) m
- |roll|: medyan 0.40, %95 0.41, en çok 0.41 (n=18)°
- |pitch|: medyan 0.30, %95 0.33, en çok 0.33 (n=18)°
- |yaw|: medyan 0.05, %95 0.06, en çok 0.06 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.28 | 8.00 | 0.16 |
| 53 | 18 | 0.95 | 6.06 | 0.16 |
| 105 | 18 | 0.95 | 6.06 | 0.16 |
| 157 | 18 | 0.95 | 6.06 | 0.16 |
| 209 | 18 | 0.95 | 6.06 | 0.16 |

- Son rapor hatası: **0.95 m** (σ95 6.06 m, 18 gözlem); raporların %100'inde hata ≤ σ95
