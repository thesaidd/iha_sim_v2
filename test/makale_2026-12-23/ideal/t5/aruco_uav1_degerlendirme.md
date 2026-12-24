# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t5/aruco_log_uav1

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (156.21, 512.31, 0.17); EKF origin 47.3997690, 8.5335788, 0.22 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 2745 işlenen, 1477 beklenen (marker tam görüntüde), 20 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -60 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1443 | 0 | 0.0 % |
| 25–30 | 24 | 6 | 0 | 0.0 % |
| 30–35 | 23 | 5 | 0 | 0.0 % |
| 35–40 | 21 | 3 | 1 | 33.3 % |
| 40–50 | 20 | 6 | 5 | 83.3 % |
| 50–80 | 18 | 8 | 8 | 100.0 % |
| 80–1e+09 | 16 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.87, %95 2.07, en çok 2.36 (n=20)
- PnP: medyan 0.51, %95 1.19, en çok 1.42 (n=20)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.32, %95 0.41, en çok 0.45 (n=20)
- PnP GERÇEK pozla: medyan 0.88, %95 2.07, en çok 2.46 (n=20)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.17, %95 2.23, en çok 2.27 (n=20)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.87, %95 1.02, en çok 1.05 (n=20) m
- düşey (D): medyan 0.19, %95 0.23, en çok 0.23 (n=20) m
- |roll|: medyan 0.17, %95 0.19, en çok 0.19 (n=20)°
- |pitch|: medyan 0.80, %95 0.81, en çok 0.81 (n=20)°
- |yaw|: medyan 0.88, %95 0.90, en çok 0.90 (n=20)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.36 | 8.64 | 0.27 |
| 58 | 20 | 0.70 | 2.05 | 0.34 |
| 115 | 20 | 0.70 | 2.05 | 0.34 |
| 172 | 20 | 0.70 | 2.05 | 0.34 |
| 229 | 20 | 0.70 | 2.05 | 0.34 |

- Son rapor hatası: **0.70 m** (σ95 2.05 m, 20 gözlem); raporların %100'inde hata ≤ σ95
