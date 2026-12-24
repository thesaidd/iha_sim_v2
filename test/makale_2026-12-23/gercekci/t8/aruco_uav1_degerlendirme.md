# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t8/aruco_log_uav1

- Gerçek hedef: ENU (-371.706, 403.9104) → (47.4016039, 8.5412395); geolocator NED (203.53, 576.09, 1.08); EKF origin 47.3997738, 8.5335851, 1.13 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t8/senaryo.json (yaw 45.5°); gz→NED dönüşümü wgs84
- Kare: 3053 işlenen, 1878 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +30 ms (medyan fark 0.17 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1827 | 0 | 0.0 % |
| 25–30 | 22 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 18 | 9 | 2 | 22.2 % |
| 50–80 | 16 | 10 | 9 | 90.0 % |
| 80–1e+09 | 14 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.05, %95 1.87, en çok 1.96 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.12, %95 4.27, en çok 4.63 (n=19)
- PnP GERÇEK pozla: medyan 0.55, %95 1.50, en çok 1.63 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.49, %95 20.64, en çok 20.78 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.43, %95 0.47, en çok 0.48 (n=19) m
- düşey (D): medyan 0.84, %95 0.85, en çok 0.85 (n=19) m
- |roll|: medyan 0.39, %95 0.39, en çok 0.39 (n=19)°
- |pitch|: medyan 0.27, %95 0.28, en çok 0.28 (n=19)°
- |yaw|: medyan 0.64, %95 0.65, en çok 0.65 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 1.96 | 5.87 | 0.33 |
| 57 | 19 | 1.16 | 4.33 | 0.27 |
| 113 | 19 | 1.16 | 4.33 | 0.27 |
| 169 | 19 | 1.16 | 4.33 | 0.27 |
| 224 | 19 | 1.16 | 4.33 | 0.27 |

- Son rapor hatası: **1.16 m** (σ95 4.33 m, 19 gözlem); raporların %100'inde hata ≤ σ95
