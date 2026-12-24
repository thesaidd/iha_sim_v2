# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t3/aruco_log_uav1

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (116.76, 575.15, 2.81); EKF origin 47.3997579, 8.5335699, 2.86 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3378 işlenen, 2416 beklenen (marker tam görüntüde), 17 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -80 ms (medyan fark 1.00 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2372 | 0 | 0.0 % |
| 25–30 | 23 | 9 | 0 | 0.0 % |
| 30–35 | 21 | 5 | 0 | 0.0 % |
| 35–40 | 20 | 4 | 0 | 0.0 % |
| 40–50 | 18 | 8 | 1 | 12.5 % |
| 50–80 | 16 | 11 | 10 | 90.9 % |
| 80–1e+09 | 14 | 7 | 6 | 85.7 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.73, %95 1.24, en çok 1.27 (n=17)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 6.76, %95 8.88, en çok 9.16 (n=17)
- PnP GERÇEK pozla: medyan 0.73, %95 1.54, en çok 1.55 (n=17)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.42, %95 20.77, en çok 20.91 (n=17)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.47, %95 1.53, en çok 1.54 (n=17) m
- düşey (D): medyan 1.70, %95 1.74, en çok 1.74 (n=17) m
- |roll|: medyan 0.03, %95 0.04, en çok 0.04 (n=17)°
- |pitch|: medyan 0.15, %95 0.17, en çok 0.17 (n=17)°
- |yaw|: medyan 0.27, %95 0.28, en çok 0.28 (n=17)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 0.39 | 4.94 | 0.08 |
| 55 | 17 | 0.77 | 4.33 | 0.18 |
| 109 | 17 | 0.77 | 4.33 | 0.18 |
| 163 | 17 | 0.77 | 4.33 | 0.18 |
| 216 | 17 | 0.77 | 4.33 | 0.18 |

- Son rapor hatası: **0.77 m** (σ95 4.33 m, 17 gözlem); raporların %100'inde hata ≤ σ95
