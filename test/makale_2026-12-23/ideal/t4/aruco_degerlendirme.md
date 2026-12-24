# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t4/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (396.79, -332.13, -0.03); EKF origin 47.3979710, 8.5461637, 0.02 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2849 işlenen, 14 beklenen (marker tam görüntüde), 10 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 14 | 10 | 71.4 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.85, %95 1.92, en çok 1.94 (n=10)
- PnP: medyan 2.01, %95 2.10, en çok 2.11 (n=10)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.03, %95 0.04, en çok 0.04 (n=10)
- PnP GERÇEK pozla: medyan 1.10, %95 1.23, en çok 1.23 (n=10)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.78, %95 0.98, en çok 1.02 (n=10)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.04, en çok 0.04 (n=10) m
- düşey (D): medyan 0.03, %95 0.03, en çok 0.03 (n=10) m
- |roll|: medyan 0.42, %95 0.42, en çok 0.42 (n=10)°
- |pitch|: medyan 0.39, %95 0.40, en çok 0.41 (n=10)°
- |yaw|: medyan 1.50, %95 1.52, en çok 1.52 (n=10)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.90 | 2.70 | 0.70 |
| 74 | 10 | 1.86 | 2.17 | 0.86 |
| 148 | 10 | 1.86 | 2.17 | 0.86 |
| 221 | 10 | 1.86 | 2.17 | 0.86 |
| 294 | 10 | 1.86 | 2.17 | 0.86 |

- Son rapor hatası: **1.86 m** (σ95 2.17 m, 10 gözlem); raporların %100'inde hata ≤ σ95
