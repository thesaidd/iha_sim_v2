# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t2_acik/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (447.97, -389.66, 1.78); EKF origin 47.3979708, 8.5461604, 1.83 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t2_acik/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3356 işlenen, 47 beklenen (marker tam görüntüde), 24 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +10 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 155 | 13 | 0 | 0.0 % |
| 30–35 | 99 | 34 | 24 | 70.6 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.96, %95 1.45, en çok 1.49 (n=24)
- PnP: medyan 0.86, %95 1.32, en çok 1.38 (n=24)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.25, %95 1.66, en çok 1.69 (n=24)
- PnP GERÇEK pozla: medyan 1.60, %95 2.26, en çok 2.42 (n=24)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.36, %95 23.89, en çok 24.00 (n=24)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.09, %95 0.13, en çok 0.13 (n=24) m
- düşey (D): medyan 2.23, %95 2.27, en çok 2.28 (n=24) m
- |roll|: medyan 0.74, %95 0.85, en çok 0.86 (n=24)°
- |pitch|: medyan 0.21, %95 0.26, en çok 0.27 (n=24)°
- |yaw|: medyan 0.25, %95 0.30, en çok 0.30 (n=24)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 0.82 | 4.12 | 0.20 |
| 64 | 24 | 1.02 | 3.39 | 0.30 |
| 128 | 24 | 1.02 | 3.39 | 0.30 |
| 191 | 24 | 1.02 | 3.39 | 0.30 |
| 254 | 24 | 1.02 | 3.39 | 0.30 |

- Son rapor hatası: **1.02 m** (σ95 3.39 m, 24 gözlem); raporların %100'inde hata ≤ σ95
