# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t10/aruco_log_uav1

- Gerçek hedef: ENU (-329.9388, 295.1947) → (47.4006261, 8.5417929); geolocator NED (94.42, 617.88, -2.54); EKF origin 47.3997773, 8.5335833, -2.49 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t10/senaryo.json (yaw -151.9°); gz→NED dönüşümü wgs84
- Kare: 3939 işlenen, 2760 beklenen (marker tam görüntüde), 26 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +40 ms (medyan fark 0.44 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2707 | 0 | 0.0 % |
| 25–30 | 21 | 8 | 0 | 0.0 % |
| 30–35 | 19 | 8 | 0 | 0.0 % |
| 35–40 | 18 | 5 | 0 | 0.0 % |
| 40–50 | 16 | 8 | 2 | 25.0 % |
| 50–80 | 14 | 13 | 13 | 100.0 % |
| 80–1e+09 | 12 | 11 | 11 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.66, %95 2.65, en çok 3.69 (n=26)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 5.32, %95 6.38, en çok 6.62 (n=26)
- PnP GERÇEK pozla: medyan 0.79, %95 1.91, en çok 3.16 (n=26)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.44, %95 21.66, en çok 22.04 (n=26)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.68, %95 0.73, en çok 0.73 (n=26) m
- düşey (D): medyan 1.98, %95 2.04, en çok 2.04 (n=26) m
- |roll|: medyan 0.40, %95 0.42, en çok 0.42 (n=26)°
- |pitch|: medyan 0.31, %95 0.32, en çok 0.32 (n=26)°
- |yaw|: medyan 0.85, %95 0.86, en çok 0.86 (n=26)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 2.71 | 5.11 | 0.53 |
| 54 | 26 | 1.73 | 4.37 | 0.40 |
| 107 | 26 | 1.73 | 4.37 | 0.40 |
| 160 | 26 | 1.73 | 4.37 | 0.40 |
| 212 | 26 | 1.73 | 4.37 | 0.40 |

- Son rapor hatası: **1.73 m** (σ95 4.37 m, 26 gözlem); raporların %100'inde hata ≤ σ95
