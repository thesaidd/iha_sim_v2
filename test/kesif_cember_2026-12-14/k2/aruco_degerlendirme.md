# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k2/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (447.96, -389.92, -0.07); EKF origin 47.3979709, 8.5461639, -0.02 m; senaryo /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3133 işlenen, 34 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 155 | 9 | 0 | 0.0 % |
| 30–35 | 100 | 8 | 8 | 100.0 % |
| 35–40 | 100 | 17 | 17 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.73, %95 0.81, en çok 0.81 (n=25)
- PnP: medyan 0.83, %95 1.06, en çok 1.23 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.08, %95 0.12, en çok 0.13 (n=25)
- PnP GERÇEK pozla: medyan 0.55, %95 0.84, en çok 0.95 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.22, %95 1.91, en çok 2.05 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.06 (n=25) m
- düşey (D): medyan 0.01, %95 0.04, en çok 0.04 (n=25) m
- |roll|: medyan 0.21, %95 0.23, en çok 0.23 (n=25)°
- |pitch|: medyan 0.30, %95 0.33, en çok 0.33 (n=25)°
- |yaw|: medyan 0.13, %95 0.15, en çok 0.16 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.71 | 2.97 | 0.24 |
| 59 | 25 | 0.73 | 1.69 | 0.43 |
| 117 | 25 | 0.73 | 1.69 | 0.43 |
| 175 | 25 | 0.73 | 1.69 | 0.43 |
| 233 | 25 | 0.73 | 1.69 | 0.43 |

- Son rapor hatası: **0.73 m** (σ95 1.69 m, 25 gözlem); raporların %100'inde hata ≤ σ95
