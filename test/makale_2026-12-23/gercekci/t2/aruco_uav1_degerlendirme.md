# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t2/aruco_log_uav1

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (249.51, 558.44, -0.90); EKF origin 47.3997558, 8.5335632, -0.85 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3435 işlenen, 760 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -120 ms (medyan fark 0.88 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 25 | 707 | 0 | 0.0 % |
| 25–30 | 22 | 10 | 0 | 0.0 % |
| 30–35 | 20 | 6 | 0 | 0.0 % |
| 35–40 | 19 | 7 | 1 | 14.3 % |
| 40–50 | 17 | 10 | 3 | 30.0 % |
| 50–80 | 15 | 12 | 11 | 91.7 % |
| 80–1e+09 | 13 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.83, %95 2.71, en çok 3.77 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.29, %95 1.46, en çok 1.47 (n=23)
- PnP GERÇEK pozla: medyan 0.80, %95 4.30, en çok 5.58 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.30, %95 21.56, en çok 21.82 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.76, %95 1.78, en çok 1.79 (n=23) m
- düşey (D): medyan 0.51, %95 0.52, en çok 0.52 (n=23) m
- |roll|: medyan 0.08, %95 0.11, en çok 0.11 (n=23)°
- |pitch|: medyan 0.92, %95 0.93, en çok 0.93 (n=23)°
- |yaw|: medyan 1.42, %95 1.44, en çok 1.45 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.79 | 6.66 | 0.42 |
| 52 | 23 | 1.61 | 4.48 | 0.36 |
| 104 | 23 | 1.61 | 4.48 | 0.36 |
| 155 | 23 | 1.61 | 4.48 | 0.36 |
| 206 | 23 | 1.61 | 4.48 | 0.36 |

- Son rapor hatası: **1.61 m** (σ95 4.48 m, 23 gözlem); raporların %100'inde hata ≤ σ95
