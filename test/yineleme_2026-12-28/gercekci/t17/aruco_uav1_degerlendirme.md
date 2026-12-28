# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t17/aruco_log_uav1

- Gerçek hedef: ENU (-425.5756, 383.8781) → (47.4014237, 8.5405258); geolocator NED (185.14, 523.78, 2.61); EKF origin 47.3997589, 8.5335665, 2.66 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t17/senaryo.json (yaw -14.2°); gz→NED dönüşümü wgs84
- Kare: 3039 işlenen, 1741 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -120 ms (medyan fark 1.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1692 | 0 | 0.0 % |
| 25–30 | 22 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 6 | 0 | 0.0 % |
| 35–40 | 19 | 4 | 0 | 0.0 % |
| 40–50 | 18 | 9 | 5 | 55.6 % |
| 50–80 | 16 | 11 | 10 | 90.9 % |
| 80–1e+09 | 14 | 8 | 7 | 87.5 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.33, %95 1.76, en çok 1.79 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 6.48, %95 8.46, en çok 8.79 (n=22)
- PnP GERÇEK pozla: medyan 0.76, %95 1.76, en çok 2.66 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.62, %95 20.40, en çok 20.65 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.82, %95 1.84, en çok 1.84 (n=22) m
- düşey (D): medyan 2.23, %95 2.24, en çok 2.25 (n=22) m
- |roll|: medyan 0.06, %95 0.09, en çok 0.09 (n=22)°
- |pitch|: medyan 0.66, %95 0.68, en çok 0.68 (n=22)°
- |yaw|: medyan 0.16, %95 0.18, en çok 0.18 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.48 | 5.44 | 0.09 |
| 55 | 22 | 1.28 | 4.41 | 0.29 |
| 109 | 22 | 1.28 | 4.41 | 0.29 |
| 163 | 22 | 1.28 | 4.41 | 0.29 |
| 216 | 22 | 1.28 | 4.41 | 0.29 |

- Son rapor hatası: **1.28 m** (σ95 4.41 m, 22 gözlem); raporların %100'inde hata ≤ σ95
