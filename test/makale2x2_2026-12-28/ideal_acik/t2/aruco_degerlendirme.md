# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t2/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (447.93, -389.87, -0.02); EKF origin 47.3979712, 8.5461632, 0.03 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3615 işlenen, 36 beklenen (marker tam görüntüde), 31 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 156 | 4 | 0 | 0.0 % |
| 30–35 | 101 | 7 | 7 | 100.0 % |
| 35–40 | 100 | 25 | 24 | 96.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.40, %95 0.48, en çok 0.54 (n=31)
- PnP: medyan 0.59, %95 0.74, en çok 0.98 (n=31)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.09, en çok 0.10 (n=31)
- PnP GERÇEK pozla: medyan 0.52, %95 0.83, en çok 1.14 (n=31)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.11, %95 1.61, en çok 1.77 (n=31)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.05, en çok 0.05 (n=31) m
- düşey (D): medyan 0.02, %95 0.02, en çok 0.02 (n=31) m
- |roll|: medyan 0.22, %95 0.23, en çok 0.26 (n=31)°
- |pitch|: medyan 0.03, %95 0.08, en çok 0.08 (n=31)°
- |yaw|: medyan 0.06, %95 0.11, en çok 0.11 (n=31)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 0.46 | 3.79 | 0.12 |
| 72 | 31 | 0.40 | 3.38 | 0.12 |
| 144 | 31 | 0.40 | 3.38 | 0.12 |
| 216 | 31 | 0.40 | 3.38 | 0.12 |
| 287 | 31 | 0.40 | 3.38 | 0.12 |

- Son rapor hatası: **0.40 m** (σ95 3.38 m, 31 gözlem); raporların %100'inde hata ≤ σ95
