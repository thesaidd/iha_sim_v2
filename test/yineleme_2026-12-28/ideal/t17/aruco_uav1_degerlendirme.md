# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t17/aruco_log_uav1

- Gerçek hedef: ENU (-425.5756, 383.8781) → (47.4014237, 8.5405258); geolocator NED (183.97, 522.86, 0.12); EKF origin 47.3997695, 8.5335788, 0.17 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t17/senaryo.json (yaw -14.2°); gz→NED dönüşümü wgs84
- Kare: 2786 işlenen, 1606 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1564 | 0 | 0.0 % |
| 25–30 | 24 | 9 | 0 | 0.0 % |
| 30–35 | 22 | 6 | 1 | 16.7 % |
| 35–40 | 21 | 4 | 2 | 50.0 % |
| 40–50 | 20 | 7 | 6 | 85.7 % |
| 50–80 | 18 | 10 | 10 | 100.0 % |
| 80–1e+09 | 17 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.96, %95 1.58, en çok 1.64 (n=25)
- PnP: medyan 0.98, %95 3.01, en çok 3.34 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.22, %95 0.31, en çok 0.32 (n=25)
- PnP GERÇEK pozla: medyan 0.88, %95 3.53, en çok 3.94 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.33, %95 2.62, en çok 2.67 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.07, en çok 0.08 (n=25) m
- düşey (D): medyan 0.05, %95 0.07, en çok 0.07 (n=25) m
- |roll|: medyan 0.23, %95 0.23, en çok 0.23 (n=25)°
- |pitch|: medyan 0.30, %95 0.31, en çok 0.31 (n=25)°
- |yaw|: medyan 1.09, %95 1.11, en çok 1.12 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 1.64 | 8.12 | 0.20 |
| 58 | 25 | 0.91 | 1.83 | 0.50 |
| 115 | 25 | 0.91 | 1.83 | 0.50 |
| 172 | 25 | 0.91 | 1.83 | 0.50 |
| 229 | 25 | 0.91 | 1.83 | 0.50 |

- Son rapor hatası: **0.91 m** (σ95 1.83 m, 25 gözlem); raporların %100'inde hata ≤ σ95
