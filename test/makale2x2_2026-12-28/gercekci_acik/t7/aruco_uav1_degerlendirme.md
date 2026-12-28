# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t7/aruco_log_uav1

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (192.71, 631.85, 0.80); EKF origin 47.3997594, 8.5335686, 0.85 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 2644 işlenen, 1578 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -110 ms (medyan fark 1.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1539 | 0 | 0.0 % |
| 25–30 | 21 | 8 | 0 | 0.0 % |
| 30–35 | 20 | 5 | 0 | 0.0 % |
| 35–40 | 18 | 3 | 0 | 0.0 % |
| 40–50 | 17 | 5 | 0 | 0.0 % |
| 50–80 | 15 | 11 | 11 | 100.0 % |
| 80–1e+09 | 13 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.77, %95 1.13, en çok 1.19 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 2.48, %95 3.39, en çok 3.47 (n=18)
- PnP GERÇEK pozla: medyan 0.65, %95 1.58, en çok 1.62 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.96, %95 20.58, en çok 20.91 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.73, %95 1.76, en çok 1.76 (n=18) m
- düşey (D): medyan 0.56, %95 0.57, en çok 0.57 (n=18) m
- |roll|: medyan 0.23, %95 0.26, en çok 0.26 (n=18)°
- |pitch|: medyan 0.44, %95 0.45, en çok 0.45 (n=18)°
- |yaw|: medyan 1.48, %95 1.53, en çok 1.54 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 0.50 | 4.97 | 0.10 |
| 61 | 18 | 0.66 | 4.30 | 0.15 |
| 121 | 18 | 0.66 | 4.30 | 0.15 |
| 181 | 18 | 0.66 | 4.30 | 0.15 |
| 240 | 18 | 0.66 | 4.30 | 0.15 |

- Son rapor hatası: **0.66 m** (σ95 4.30 m, 18 gözlem); raporların %100'inde hata ≤ σ95
