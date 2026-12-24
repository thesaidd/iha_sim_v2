# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t7/aruco_log

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (391.26, -316.06, -0.49); EKF origin 47.3979736, 8.5461632, -0.44 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 2763 işlenen, 12 beklenen (marker tam görüntüde), 12 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 12 | 12 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 5.33, %95 5.63, en çok 5.67 (n=12)
- PnP: medyan 5.43, %95 5.95, en çok 6.02 (n=12)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.21, %95 1.32, en çok 1.33 (n=12)
- PnP GERÇEK pozla: medyan 0.33, %95 1.03, en çok 1.14 (n=12)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.38, %95 23.57, en çok 23.81 (n=12)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.09, en çok 0.09 (n=12) m
- düşey (D): medyan 0.09, %95 0.11, en çok 0.11 (n=12) m
- |roll|: medyan 1.03, %95 1.03, en çok 1.03 (n=12)°
- |pitch|: medyan 0.54, %95 0.58, en çok 0.58 (n=12)°
- |yaw|: medyan 4.74, %95 4.76, en çok 4.76 (n=12)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 5.59 | 4.72 | 1.18 |
| 71 | 12 | 5.36 | 4.26 | 1.26 |
| 141 | 12 | 5.36 | 4.26 | 1.26 |
| 211 | 12 | 5.36 | 4.26 | 1.26 |
| 281 | 12 | 5.36 | 4.26 | 1.26 |

- Son rapor hatası: **5.36 m** (σ95 4.26 m, 12 gözlem); raporların %0'inde hata ≤ σ95
