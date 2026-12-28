# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t14/aruco_log

- Gerçek hedef: ENU (-390.8287, 350.8345) → (47.4011265, 8.5409862); geolocator NED (350.81, -389.37, -2.59); EKF origin 47.3979718, 8.5461596, -2.54 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t14/senaryo.json (yaw -125.3°); gz→NED dönüşümü wgs84
- Kare: 2160 işlenen, 8 beklenen (marker tam görüntüde), 8 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.02 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.28, %95 2.42, en çok 2.44 (n=8)
- PnP: medyan 2.04, %95 2.28, en çok 2.29 (n=8)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.53, %95 1.63, en çok 1.64 (n=8)
- PnP GERÇEK pozla: medyan 1.67, %95 1.76, en çok 1.77 (n=8)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.00, %95 23.46, en çok 23.47 (n=8)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.02, %95 0.04, en çok 0.04 (n=8) m
- düşey (D): medyan 2.20, %95 2.21, en çok 2.21 (n=8) m
- |roll|: medyan 1.30, %95 1.31, en çok 1.31 (n=8)°
- |pitch|: medyan 0.33, %95 0.37, en çok 0.38 (n=8)°
- |yaw|: medyan 0.77, %95 0.81, en çok 0.81 (n=8)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.44 | 5.07 | 0.48 |
| 79 | 8 | 2.24 | 3.56 | 0.63 |
| 157 | 8 | 2.24 | 3.56 | 0.63 |
| 235 | 8 | 2.24 | 3.56 | 0.63 |
| 313 | 8 | 2.24 | 3.56 | 0.63 |

- Son rapor hatası: **2.24 m** (σ95 3.56 m, 8 gözlem); raporların %100'inde hata ≤ σ95
