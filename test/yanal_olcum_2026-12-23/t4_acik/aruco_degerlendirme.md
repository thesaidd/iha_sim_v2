# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t4_acik/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (396.50, -332.08, -0.12); EKF origin 47.3979737, 8.5461630, -0.07 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t4_acik/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2803 işlenen, 19 beklenen (marker tam görüntüde), 15 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 19 | 15 | 78.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.84, %95 2.01, en çok 2.04 (n=15)
- PnP: medyan 0.97, %95 1.56, en çok 1.95 (n=15)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.33, %95 1.48, en çok 1.51 (n=15)
- PnP GERÇEK pozla: medyan 0.71, %95 2.63, en çok 3.30 (n=15)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.86, %95 23.90, en çok 24.25 (n=15)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.11, en çok 0.11 (n=15) m
- düşey (D): medyan 0.19, %95 0.21, en çok 0.21 (n=15) m
- |roll|: medyan 0.76, %95 0.79, en çok 0.79 (n=15)°
- |pitch|: medyan 0.54, %95 0.58, en çok 0.58 (n=15)°
- |yaw|: medyan 1.21, %95 1.24, en çok 1.25 (n=15)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 1.66 | 4.94 | 0.34 |
| 68 | 15 | 1.84 | 3.99 | 0.46 |
| 135 | 15 | 1.84 | 3.99 | 0.46 |
| 202 | 15 | 1.84 | 3.99 | 0.46 |
| 269 | 15 | 1.84 | 3.99 | 0.46 |

- Son rapor hatası: **1.84 m** (σ95 3.99 m, 15 gözlem); raporların %100'inde hata ≤ σ95
