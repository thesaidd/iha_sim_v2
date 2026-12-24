# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t8/aruco_log_uav1

- Gerçek hedef: ENU (-371.706, 403.9104) → (47.4016039, 8.5412395); geolocator NED (204.06, 576.56, 0.14); EKF origin 47.3997691, 8.5335789, 0.19 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t8/senaryo.json (yaw 45.5°); gz→NED dönüşümü wgs84
- Kare: 2800 işlenen, 1721 beklenen (marker tam görüntüde), 24 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1680 | 0 | 0.0 % |
| 25–30 | 24 | 8 | 0 | 0.0 % |
| 30–35 | 22 | 5 | 0 | 0.0 % |
| 35–40 | 22 | 4 | 0 | 0.0 % |
| 40–50 | 20 | 7 | 7 | 100.0 % |
| 50–80 | 18 | 12 | 12 | 100.0 % |
| 80–1e+09 | 17 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.78, %95 1.15, en çok 1.18 (n=24)
- PnP: medyan 0.75, %95 1.81, en çok 1.90 (n=24)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.27, %95 0.34, en çok 0.34 (n=24)
- PnP GERÇEK pozla: medyan 0.97, %95 2.38, en çok 2.52 (n=24)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.26, %95 2.34, en çok 2.51 (n=24)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.04, en çok 0.04 (n=24) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.02 (n=24) m
- |roll|: medyan 0.17, %95 0.18, en çok 0.18 (n=24)°
- |pitch|: medyan 0.24, %95 0.25, en çok 0.25 (n=24)°
- |yaw|: medyan 0.28, %95 0.31, en çok 0.31 (n=24)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 1.10 | 3.62 | 0.31 |
| 58 | 24 | 0.68 | 1.81 | 0.38 |
| 115 | 24 | 0.68 | 1.81 | 0.38 |
| 172 | 24 | 0.68 | 1.81 | 0.38 |
| 229 | 24 | 0.68 | 1.81 | 0.38 |

- Son rapor hatası: **0.68 m** (σ95 1.81 m, 24 gözlem); raporların %100'inde hata ≤ σ95
