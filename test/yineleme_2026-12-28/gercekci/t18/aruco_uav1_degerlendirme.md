# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t18/aruco_log_uav1

- Gerçek hedef: ENU (-395.5032, 338.5859) → (47.4010164, 8.5409243); geolocator NED (139.74, 553.26, 0.02); EKF origin 47.3997599, 8.5335734, 0.07 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t18/senaryo.json (yaw 120.4°); gz→NED dönüşümü wgs84
- Kare: 2921 işlenen, 1690 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -60 ms (medyan fark 0.60 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1640 | 0 | 0.0 % |
| 25–30 | 23 | 9 | 0 | 0.0 % |
| 30–35 | 21 | 8 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 18 | 7 | 1 | 14.3 % |
| 50–80 | 16 | 11 | 11 | 100.0 % |
| 80–1e+09 | 13 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.55, %95 0.78, en çok 0.87 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.78, %95 1.38, en çok 1.55 (n=21)
- PnP GERÇEK pozla: medyan 0.71, %95 1.63, en çok 2.02 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.76, %95 20.44, en çok 20.91 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.93, %95 0.97, en çok 0.98 (n=21) m
- düşey (D): medyan 0.18, %95 0.20, en çok 0.20 (n=21) m
- |roll|: medyan 0.18, %95 0.18, en çok 0.18 (n=21)°
- |pitch|: medyan 0.02, %95 0.04, en çok 0.05 (n=21)°
- |yaw|: medyan 0.01, %95 0.02, en çok 0.02 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 0.53 | 5.17 | 0.10 |
| 55 | 21 | 0.29 | 4.34 | 0.07 |
| 109 | 21 | 0.29 | 4.34 | 0.07 |
| 163 | 21 | 0.29 | 4.34 | 0.07 |
| 217 | 21 | 0.29 | 4.34 | 0.07 |

- Son rapor hatası: **0.29 m** (σ95 4.34 m, 21 gözlem); raporların %100'inde hata ≤ σ95
