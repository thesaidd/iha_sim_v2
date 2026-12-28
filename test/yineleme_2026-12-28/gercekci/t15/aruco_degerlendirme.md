# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t15/aruco_log

- Gerçek hedef: ENU (-354.21, 453.0179) → (47.4020456, 8.5414712); geolocator NED (452.95, -352.93, 0.96); EKF origin 47.3979723, 8.5461605, 1.01 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t15/senaryo.json (yaw -95.0°); gz→NED dönüşümü wgs84
- Kare: 2876 işlenen, 24 beklenen (marker tam görüntüde), 24 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 98 | 24 | 24 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.08, %95 2.35, en çok 2.37 (n=24)
- PnP: medyan 2.21, %95 2.37, en çok 2.64 (n=24)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.24, %95 1.47, en çok 1.48 (n=24)
- PnP GERÇEK pozla: medyan 1.89, %95 2.32, en çok 2.75 (n=24)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 24.01, %95 24.46, en çok 24.63 (n=24)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.10, en çok 0.10 (n=24) m
- düşey (D): medyan 1.75, %95 1.80, en çok 1.81 (n=24) m
- |roll|: medyan 0.39, %95 0.40, en çok 0.41 (n=24)°
- |pitch|: medyan 0.35, %95 0.36, en çok 0.36 (n=24)°
- |yaw|: medyan 1.39, %95 1.43, en çok 1.43 (n=24)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 2.29 | 3.97 | 0.58 |
| 73 | 24 | 2.11 | 3.60 | 0.59 |
| 145 | 24 | 2.11 | 3.60 | 0.59 |
| 217 | 24 | 2.11 | 3.60 | 0.59 |
| 288 | 24 | 2.11 | 3.60 | 0.59 |

- Son rapor hatası: **2.11 m** (σ95 3.60 m, 24 gözlem); raporların %100'inde hata ≤ σ95
