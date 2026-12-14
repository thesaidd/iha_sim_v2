# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k4/aruco_log

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (396.78, -332.12, -0.09); EKF origin 47.3979712, 8.5461636, -0.04 m; senaryo /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 1355 işlenen, 12 beklenen (marker tam görüntüde), 10 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 153 | 2 | 0 | 0.0 % |
| 30–35 | 100 | 6 | 6 | 100.0 % |
| 35–40 | 100 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.42, %95 0.54, en çok 0.57 (n=10)
- PnP: medyan 0.29, %95 0.45, en çok 0.51 (n=10)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.04, %95 0.13, en çok 0.15 (n=10)
- PnP GERÇEK pozla: medyan 0.54, %95 0.77, en çok 0.88 (n=10)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.95, %95 2.12, en çok 2.39 (n=10)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.05, en çok 0.05 (n=10) m
- düşey (D): medyan 0.03, %95 0.05, en çok 0.05 (n=10) m
- |roll|: medyan 0.18, %95 0.19, en çok 0.19 (n=10)°
- |pitch|: medyan 0.07, %95 0.08, en çok 0.08 (n=10)°
- |yaw|: medyan 0.53, %95 0.53, en çok 0.53 (n=10)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.57 | 3.88 | 0.15 |
| 58 | 10 | 0.38 | 1.91 | 0.20 |
| 116 | 10 | 0.38 | 1.91 | 0.20 |
| 173 | 10 | 0.38 | 1.91 | 0.20 |
| 230 | 10 | 0.38 | 1.91 | 0.20 |

- Son rapor hatası: **0.38 m** (σ95 1.91 m, 10 gözlem); raporların %100'inde hata ≤ σ95
