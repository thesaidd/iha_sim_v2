# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t2/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (448.15, -389.86, 1.50); EKF origin 47.3979692, 8.5461631, 1.55 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 2389 işlenen, 23 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 156 | 5 | 0 | 0.0 % |
| 30–35 | 100 | 15 | 15 | 100.0 % |
| 35–40 | 98 | 3 | 3 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.34, %95 2.60, en çok 2.63 (n=18)
- PnP: medyan 2.36, %95 2.91, en çok 3.03 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.04, %95 1.48, en çok 1.50 (n=18)
- PnP GERÇEK pozla: medyan 1.82, %95 2.27, en çok 2.39 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.96, %95 24.26, en çok 24.38 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.06 (n=18) m
- düşey (D): medyan 1.48, %95 1.50, en çok 1.50 (n=18) m
- |roll|: medyan 0.05, %95 0.11, en çok 0.12 (n=18)°
- |pitch|: medyan 1.29, %95 1.35, en çok 1.35 (n=18)°
- |yaw|: medyan 1.84, %95 1.87, en çok 1.88 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 2.45 | 3.94 | 0.62 |
| 69 | 18 | 2.28 | 3.44 | 0.66 |
| 137 | 18 | 2.28 | 3.44 | 0.66 |
| 205 | 18 | 2.28 | 3.44 | 0.66 |
| 272 | 18 | 2.28 | 3.44 | 0.66 |

- Son rapor hatası: **2.28 m** (σ95 3.44 m, 18 gözlem); raporların %100'inde hata ≤ σ95
