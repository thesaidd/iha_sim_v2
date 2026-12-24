# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t4_kapali/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (396.57, -332.38, -1.72); EKF origin 47.3979730, 8.5461670, -1.67 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t4_kapali/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2553 işlenen, 4 beklenen (marker tam görüntüde), 4 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +nan ms (medyan fark nan m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 7.47, %95 7.58, en çok 7.60 (n=4)
- PnP: medyan 8.06, %95 8.40, en çok 8.44 (n=4)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.70, %95 0.72, en çok 0.72 (n=4)
- PnP GERÇEK pozla: medyan 1.49, %95 2.05, en çok 2.13 (n=4)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.76, %95 24.01, en çok 24.04 (n=4)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.07, en çok 0.07 (n=4) m
- düşey (D): medyan 1.70, %95 1.71, en çok 1.71 (n=4) m
- |roll|: medyan 0.88, %95 0.88, en çok 0.88 (n=4)°
- |pitch|: medyan 0.63, %95 0.65, en çok 0.65 (n=4)°
- |yaw|: medyan 6.48, %95 6.49, en çok 6.49 (n=4)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 7.48 | 4.83 | 1.55 |
| 171 | 4 | 7.48 | 4.83 | 1.55 |
| 341 | 4 | 7.48 | 4.83 | 1.55 |
| 511 | 4 | 7.48 | 4.83 | 1.55 |
| 680 | 4 | 7.48 | 4.83 | 1.55 |

- Son rapor hatası: **7.48 m** (σ95 4.83 m, 4 gözlem); raporların %0'inde hata ≤ σ95
