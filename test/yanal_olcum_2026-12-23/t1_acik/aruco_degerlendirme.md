# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t1_acik/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.33, -388.41, -1.39); EKF origin 47.3979682, 8.5461625, -1.34 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t1_acik/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2886 işlenen, 29 beklenen (marker tam görüntüde), 28 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 29 | 28 | 96.6 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.75, %95 1.62, en çok 1.84 (n=28)
- PnP: medyan 0.79, %95 1.49, en çok 1.65 (n=27)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.10, %95 1.23, en çok 1.27 (n=28)
- PnP GERÇEK pozla: medyan 0.99, %95 1.49, en çok 2.81 (n=28)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.37, %95 23.71, en çok 23.89 (n=28)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.09, en çok 0.09 (n=28) m
- düşey (D): medyan 1.87, %95 1.90, en çok 1.90 (n=28) m
- |roll|: medyan 0.44, %95 0.45, en çok 0.46 (n=28)°
- |pitch|: medyan 0.17, %95 0.19, en çok 0.20 (n=28)°
- |yaw|: medyan 3.25, %95 3.36, en çok 3.38 (n=28)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.03 | 4.27 | 0.24 |
| 68 | 28 | 0.54 | 3.37 | 0.16 |
| 135 | 28 | 0.54 | 3.37 | 0.16 |
| 202 | 28 | 0.54 | 3.37 | 0.16 |
| 269 | 28 | 0.54 | 3.37 | 0.16 |

- Son rapor hatası: **0.54 m** (σ95 3.37 m, 28 gözlem); raporların %100'inde hata ≤ σ95
