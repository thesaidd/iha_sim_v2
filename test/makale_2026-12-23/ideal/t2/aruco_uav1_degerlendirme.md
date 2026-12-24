# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t2/aruco_log_uav1

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (248.01, 557.28, 0.15); EKF origin 47.3997693, 8.5335786, 0.20 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3448 işlenen, 507 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 38 | 467 | 0 | 0.0 % |
| 25–30 | 25 | 9 | 0 | 0.0 % |
| 30–35 | 23 | 7 | 0 | 0.0 % |
| 35–40 | 22 | 4 | 1 | 25.0 % |
| 40–50 | 21 | 5 | 5 | 100.0 % |
| 50–80 | 18 | 10 | 10 | 100.0 % |
| 80–1e+09 | 17 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.15, %95 1.83, en çok 1.84 (n=21)
- PnP: medyan 0.57, %95 1.32, en çok 1.79 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.28, %95 0.40, en çok 0.43 (n=21)
- PnP GERÇEK pozla: medyan 0.93, %95 2.00, en çok 2.51 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.41, %95 3.03, en çok 3.50 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.08, en çok 0.08 (n=21) m
- düşey (D): medyan 0.03, %95 0.05, en çok 0.05 (n=21) m
- |roll|: medyan 0.45, %95 0.46, en çok 0.46 (n=21)°
- |pitch|: medyan 0.42, %95 0.45, en çok 0.45 (n=21)°
- |yaw|: medyan 0.15, %95 0.16, en çok 0.16 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.80 | 4.19 | 0.43 |
| 57 | 21 | 1.06 | 1.89 | 0.56 |
| 113 | 21 | 1.06 | 1.89 | 0.56 |
| 169 | 21 | 1.06 | 1.89 | 0.56 |
| 224 | 21 | 1.06 | 1.89 | 0.56 |

- Son rapor hatası: **1.06 m** (σ95 1.89 m, 21 gözlem); raporların %100'inde hata ≤ σ95
