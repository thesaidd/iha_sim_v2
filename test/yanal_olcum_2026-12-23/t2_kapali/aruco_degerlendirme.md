# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t2_kapali/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (447.82, -389.92, 1.34); EKF origin 47.3979721, 8.5461639, 1.39 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t2_kapali/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3200 işlenen, 47 beklenen (marker tam görüntüde), 28 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.10 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 156 | 10 | 0 | 0.0 % |
| 30–35 | 99 | 25 | 19 | 76.0 % |
| 35–40 | 99 | 12 | 9 | 75.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.66, %95 2.20, en çok 2.28 (n=28)
- PnP: medyan 1.65, %95 2.31, en çok 2.36 (n=28)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.19, %95 1.56, en çok 1.61 (n=28)
- PnP GERÇEK pozla: medyan 1.63, %95 2.04, en çok 2.17 (n=28)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.11, %95 23.99, en çok 24.15 (n=28)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.10, %95 0.12, en çok 0.12 (n=28) m
- düşey (D): medyan 2.03, %95 2.05, en çok 2.05 (n=28) m
- |roll|: medyan 0.11, %95 0.15, en çok 0.15 (n=28)°
- |pitch|: medyan 0.87, %95 0.96, en çok 0.97 (n=28)°
- |yaw|: medyan 2.29, %95 2.33, en çok 2.33 (n=28)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 1.82 | 4.34 | 0.42 |
| 65 | 28 | 1.59 | 3.37 | 0.47 |
| 130 | 28 | 1.59 | 3.37 | 0.47 |
| 194 | 28 | 1.59 | 3.37 | 0.47 |
| 258 | 28 | 1.59 | 3.37 | 0.47 |

- Son rapor hatası: **1.59 m** (σ95 3.37 m, 28 gözlem); raporların %100'inde hata ≤ σ95
