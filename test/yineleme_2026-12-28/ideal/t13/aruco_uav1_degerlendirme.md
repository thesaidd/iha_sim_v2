# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t13/aruco_log_uav1

- Gerçek hedef: ENU (-405.5922, 340.8206) → (47.4010365, 8.5407906); geolocator NED (140.91, 542.78, 0.17); EKF origin 47.3997694, 8.5335789, 0.22 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t13/senaryo.json (yaw -113.7°); gz→NED dönüşümü wgs84
- Kare: 2845 işlenen, 1627 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1595 | 0 | 0.0 % |
| 25–30 | 23 | 5 | 0 | 0.0 % |
| 30–35 | 22 | 3 | 2 | 66.7 % |
| 35–40 | 21 | 5 | 1 | 20.0 % |
| 40–50 | 20 | 5 | 5 | 100.0 % |
| 50–80 | 18 | 9 | 9 | 100.0 % |
| 80–1e+09 | 17 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.25, %95 0.48, en çok 0.50 (n=22)
- PnP: medyan 0.81, %95 2.91, en çok 3.31 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.31, %95 0.42, en çok 0.44 (n=22)
- PnP GERÇEK pozla: medyan 0.90, %95 3.60, en çok 3.95 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.07, %95 2.59, en çok 2.63 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.09, en çok 0.09 (n=22) m
- düşey (D): medyan 0.03, %95 0.03, en çok 0.03 (n=22) m
- |roll|: medyan 0.04, %95 0.04, en çok 0.04 (n=22)°
- |pitch|: medyan 0.25, %95 0.28, en çok 0.29 (n=22)°
- |yaw|: medyan 0.14, %95 0.19, en çok 0.20 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 0.45 | 5.02 | 0.09 |
| 59 | 22 | 0.24 | 1.96 | 0.12 |
| 117 | 22 | 0.24 | 1.96 | 0.12 |
| 175 | 22 | 0.24 | 1.96 | 0.12 |
| 232 | 22 | 0.24 | 1.96 | 0.12 |

- Son rapor hatası: **0.24 m** (σ95 1.96 m, 22 gözlem); raporların %100'inde hata ≤ σ95
