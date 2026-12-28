# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t13/aruco_log_uav1

- Gerçek hedef: ENU (-405.5922, 340.8206) → (47.4010365, 8.5407906); geolocator NED (140.59, 542.93, -3.53); EKF origin 47.3997723, 8.5335768, -3.48 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t13/senaryo.json (yaw -113.7°); gz→NED dönüşümü wgs84
- Kare: 3071 işlenen, 1745 beklenen (marker tam görüntüde), 19 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +10 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1701 | 0 | 0.0 % |
| 25–30 | 20 | 8 | 0 | 0.0 % |
| 30–35 | 19 | 7 | 0 | 0.0 % |
| 35–40 | 18 | 5 | 0 | 0.0 % |
| 40–50 | 17 | 5 | 1 | 20.0 % |
| 50–80 | 15 | 9 | 9 | 100.0 % |
| 80–1e+09 | 13 | 10 | 9 | 90.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.42, %95 1.32, en çok 1.53 (n=19)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 6.79, %95 8.44, en çok 8.53 (n=19)
- PnP GERÇEK pozla: medyan 0.48, %95 1.58, en çok 1.80 (n=19)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.71, %95 20.58, en çok 20.85 (n=19)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.11, %95 0.12, en çok 0.12 (n=19) m
- düşey (D): medyan 3.19, %95 3.21, en çok 3.21 (n=19) m
- |roll|: medyan 0.55, %95 0.56, en çok 0.56 (n=19)°
- |pitch|: medyan 0.27, %95 0.31, en çok 0.31 (n=19)°
- |yaw|: medyan 0.39, %95 0.41, en çok 0.42 (n=19)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 1.04 | 4.68 | 0.22 |
| 55 | 19 | 0.57 | 4.25 | 0.13 |
| 109 | 19 | 0.57 | 4.25 | 0.13 |
| 163 | 19 | 0.57 | 4.25 | 0.13 |
| 217 | 19 | 0.57 | 4.25 | 0.13 |

- Son rapor hatası: **0.57 m** (σ95 4.25 m, 19 gözlem); raporların %100'inde hata ≤ σ95
