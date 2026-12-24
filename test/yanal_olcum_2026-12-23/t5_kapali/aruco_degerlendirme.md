# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t5_kapali/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.29, -434.71, 1.78); EKF origin 47.3979696, 8.5461615, 1.83 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t5_kapali/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 2969 işlenen, 32 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 32 | 23 | 71.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.58, %95 1.72, en çok 1.76 (n=23)
- PnP: medyan 1.34, %95 1.79, en çok 2.35 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.37, %95 1.74, en çok 1.79 (n=23)
- PnP GERÇEK pozla: medyan 1.99, %95 2.27, en çok 2.91 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.81, %95 24.00, en çok 24.19 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.11, en çok 0.11 (n=23) m
- düşey (D): medyan 1.45, %95 1.46, en çok 1.46 (n=23) m
- |roll|: medyan 0.77, %95 0.80, en çok 0.81 (n=23)°
- |pitch|: medyan 0.16, %95 0.18, en çok 0.19 (n=23)°
- |yaw|: medyan 0.77, %95 0.96, en çok 0.96 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.72 | 4.33 | 0.40 |
| 74 | 23 | 1.52 | 3.63 | 0.42 |
| 147 | 23 | 1.52 | 3.63 | 0.42 |
| 220 | 23 | 1.52 | 3.63 | 0.42 |
| 292 | 23 | 1.52 | 3.63 | 0.42 |

- Son rapor hatası: **1.52 m** (σ95 3.63 m, 23 gözlem); raporların %100'inde hata ≤ σ95
