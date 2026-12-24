# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t1/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (179.80, 558.56, 3.49); EKF origin 47.3997718, 8.5335805, 3.54 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3293 işlenen, 1720 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1671 | 0 | 0.0 % |
| 25–30 | 22 | 10 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 19 | 4 | 0 | 0.0 % |
| 40–50 | 18 | 9 | 3 | 33.3 % |
| 50–80 | 15 | 10 | 10 | 100.0 % |
| 80–1e+09 | 13 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.59, %95 2.21, en çok 2.56 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 8.56, %95 11.54, en çok 11.77 (n=22)
- PnP GERÇEK pozla: medyan 0.77, %95 2.65, en çok 2.99 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.48, %95 21.54, en çok 21.83 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.10, en çok 0.11 (n=22) m
- düşey (D): medyan 2.83, %95 2.87, en çok 2.87 (n=22) m
- |roll|: medyan 0.04, %95 0.06, en çok 0.06 (n=22)°
- |pitch|: medyan 0.06, %95 0.08, en çok 0.08 (n=22)°
- |yaw|: medyan 0.69, %95 0.72, en çok 0.73 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.78 | 5.18 | 0.34 |
| 62 | 22 | 0.68 | 4.36 | 0.16 |
| 124 | 22 | 0.68 | 4.36 | 0.16 |
| 186 | 22 | 0.68 | 4.36 | 0.16 |
| 247 | 22 | 0.68 | 4.36 | 0.16 |

- Son rapor hatası: **0.68 m** (σ95 4.36 m, 22 gözlem); raporların %100'inde hata ≤ σ95
