# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t4/aruco_log_uav1

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (195.54, 614.32, -1.55); EKF origin 47.3997812, 8.5335885, -1.50 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2411 işlenen, 1450 beklenen (marker tam görüntüde), 9 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +80 ms (medyan fark 0.70 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1429 | 0 | 0.0 % |
| 25–30 | 21 | 2 | 0 | 0.0 % |
| 30–35 | 19 | 3 | 0 | 0.0 % |
| 35–40 | 18 | 4 | 0 | 0.0 % |
| 40–50 | 17 | 4 | 1 | 25.0 % |
| 50–80 | 15 | 2 | 2 | 100.0 % |
| 80–1e+09 | 12 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 2.23, %95 3.46, en çok 3.72 (n=9)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 2.38, %95 3.12, en çok 3.17 (n=9)
- PnP GERÇEK pozla: medyan 0.32, %95 1.48, en çok 1.79 (n=9)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.24, %95 20.53, en çok 20.67 (n=9)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.24, %95 1.25, en çok 1.25 (n=9) m
- düşey (D): medyan 1.77, %95 1.79, en çok 1.79 (n=9) m
- |roll|: medyan 0.40, %95 0.40, en çok 0.40 (n=9)°
- |pitch|: medyan 0.22, %95 0.25, en çok 0.26 (n=9)°
- |yaw|: medyan 2.11, %95 2.12, en çok 2.12 (n=9)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 3.72 | 5.59 | 0.67 |
| 57 | 9 | 2.44 | 4.21 | 0.58 |
| 114 | 9 | 2.44 | 4.21 | 0.58 |
| 171 | 9 | 2.44 | 4.21 | 0.58 |
| 227 | 9 | 2.44 | 4.21 | 0.58 |

- Son rapor hatası: **2.44 m** (σ95 4.21 m, 9 gözlem); raporların %100'inde hata ≤ σ95
