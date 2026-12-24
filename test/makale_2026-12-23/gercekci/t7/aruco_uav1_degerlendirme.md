# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t7/aruco_log_uav1

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (190.04, 630.30, -0.34); EKF origin 47.3997834, 8.5335892, -0.29 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 2856 işlenen, 1763 beklenen (marker tam görüntüde), 17 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +80 ms (medyan fark 0.68 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1710 | 0 | 0.0 % |
| 25–30 | 20 | 11 | 0 | 0.0 % |
| 30–35 | 19 | 8 | 0 | 0.0 % |
| 35–40 | 17 | 6 | 0 | 0.0 % |
| 40–50 | 16 | 9 | 0 | 0.0 % |
| 50–80 | 14 | 11 | 9 | 81.8 % |
| 80–1e+09 | 12 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 2.08, %95 2.93, en çok 3.74 (n=17)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.31, %95 0.41, en çok 0.43 (n=17)
- PnP GERÇEK pozla: medyan 0.67, %95 1.59, en çok 2.54 (n=17)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.42, %95 20.32, en çok 20.33 (n=17)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.21, %95 1.26, en çok 1.26 (n=17) m
- düşey (D): medyan 0.04, %95 0.05, en çok 0.05 (n=17) m
- |roll|: medyan 0.17, %95 0.19, en çok 0.19 (n=17)°
- |pitch|: medyan 0.06, %95 0.06, en çok 0.06 (n=17)°
- |yaw|: medyan 0.92, %95 0.98, en çok 0.99 (n=17)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 3.22 | 5.07 | 0.63 |
| 56 | 17 | 2.12 | 4.23 | 0.50 |
| 111 | 17 | 2.12 | 4.23 | 0.50 |
| 166 | 17 | 2.12 | 4.23 | 0.50 |
| 221 | 17 | 2.12 | 4.23 | 0.50 |

- Son rapor hatası: **2.12 m** (σ95 4.23 m, 17 gözlem); raporların %100'inde hata ≤ σ95
