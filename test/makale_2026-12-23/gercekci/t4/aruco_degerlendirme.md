# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t4/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (397.25, -332.27, -2.47); EKF origin 47.3979670, 8.5461656, -2.42 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2480 işlenen, 6 beklenen (marker tam görüntüde), 6 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.15 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 5.23, %95 5.35, en çok 5.36 (n=6)
- PnP: medyan 5.55, %95 5.92, en çok 6.01 (n=6)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.45, %95 0.48, en çok 0.48 (n=6)
- PnP GERÇEK pozla: medyan 1.01, %95 1.51, en çok 1.55 (n=6)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.76, %95 24.08, en çok 24.09 (n=6)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.15, %95 0.16, en çok 0.16 (n=6) m
- düşey (D): medyan 2.47, %95 2.47, en çok 2.47 (n=6) m
- |roll|: medyan 1.07, %95 1.07, en çok 1.07 (n=6)°
- |pitch|: medyan 0.51, %95 0.53, en çok 0.53 (n=6)°
- |yaw|: medyan 4.46, %95 4.49, en çok 4.49 (n=6)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 5.25 | 4.70 | 1.12 |
| 73 | 6 | 5.25 | 4.70 | 1.12 |
| 145 | 6 | 5.25 | 4.70 | 1.12 |
| 217 | 6 | 5.25 | 4.70 | 1.12 |
| 288 | 6 | 5.25 | 4.70 | 1.12 |

- Son rapor hatası: **5.25 m** (σ95 4.70 m, 6 gözlem); raporların %0'inde hata ≤ σ95
