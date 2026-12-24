# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t8/aruco_log

- Gerçek hedef: ENU (-371.706, 403.9104) → (47.4016039, 8.5412395); geolocator NED (403.99, -370.61, -0.06); EKF origin 47.3979709, 8.5461637, -0.01 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t8/senaryo.json (yaw 45.5°); gz→NED dönüşümü wgs84
- Kare: 3276 işlenen, 24 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 22 | 21 | 95.5 % |
| 35–40 | 100 | 2 | 2 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.91, %95 1.13, en çok 1.18 (n=23)
- PnP: medyan 1.04, %95 1.37, en çok 1.58 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.04, %95 0.12, en çok 0.13 (n=23)
- PnP GERÇEK pozla: medyan 0.91, %95 1.16, en çok 1.28 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.09, %95 2.02, en çok 2.15 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.06 (n=23) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.04 (n=23) m
- |roll|: medyan 0.30, %95 0.31, en çok 0.31 (n=23)°
- |pitch|: medyan 0.18, %95 0.22, en çok 0.22 (n=23)°
- |yaw|: medyan 1.73, %95 1.77, en çok 1.77 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 8 | 0.94 | 2.21 | 0.43 |
| 71 | 23 | 0.84 | 1.88 | 0.45 |
| 141 | 23 | 0.84 | 1.88 | 0.45 |
| 211 | 23 | 0.84 | 1.88 | 0.45 |
| 280 | 23 | 0.84 | 1.88 | 0.45 |

- Son rapor hatası: **0.84 m** (σ95 1.88 m, 23 gözlem); raporların %100'inde hata ≤ σ95
