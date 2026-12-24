# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t8/aruco_log

- Gerçek hedef: ENU (-371.706, 403.9104) → (47.4016039, 8.5412395); geolocator NED (404.11, -370.56, -2.64); EKF origin 47.3979698, 8.5461630, -2.59 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t8/senaryo.json (yaw 45.5°); gz→NED dönüşümü wgs84
- Kare: 2864 işlenen, 25 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 25 | 25 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.84, %95 2.30, en çok 2.37 (n=25)
- PnP: medyan 1.09, %95 1.86, en çok 1.89 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.40, %95 0.84, en çok 0.89 (n=25)
- PnP GERÇEK pozla: medyan 0.49, %95 1.04, en çok 1.24 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.03, %95 23.60, en çok 23.86 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.06, en çok 0.06 (n=25) m
- düşey (D): medyan 2.63, %95 2.65, en çok 2.65 (n=25) m
- |roll|: medyan 0.71, %95 0.74, en çok 0.74 (n=25)°
- |pitch|: medyan 0.51, %95 0.53, en çok 0.53 (n=25)°
- |yaw|: medyan 2.03, %95 2.06, en çok 2.06 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.49 | 4.65 | 0.32 |
| 70 | 25 | 1.84 | 3.88 | 0.47 |
| 140 | 25 | 1.84 | 3.88 | 0.47 |
| 209 | 25 | 1.84 | 3.88 | 0.47 |
| 278 | 25 | 1.84 | 3.88 | 0.47 |

- Son rapor hatası: **1.84 m** (σ95 3.88 m, 25 gözlem); raporların %100'inde hata ≤ σ95
