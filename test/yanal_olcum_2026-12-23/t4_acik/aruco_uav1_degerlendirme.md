# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t4_acik/aruco_log_uav1

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (196.07, 614.07, -0.79); EKF origin 47.3997764, 8.5335918, -0.74 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t4_acik/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2827 işlenen, 1684 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +80 ms (medyan fark 0.58 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1633 | 0 | 0.0 % |
| 25–30 | 21 | 11 | 0 | 0.0 % |
| 30–35 | 19 | 7 | 0 | 0.0 % |
| 35–40 | 18 | 6 | 0 | 0.0 % |
| 40–50 | 17 | 7 | 0 | 0.0 % |
| 50–80 | 15 | 10 | 8 | 80.0 % |
| 80–1e+09 | 13 | 10 | 10 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.75, %95 2.39, en çok 2.93 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.00, %95 1.08, en çok 1.09 (n=18)
- PnP GERÇEK pozla: medyan 0.42, %95 1.13, en çok 1.76 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.50, %95 20.73, en çok 20.90 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.14, %95 1.16, en çok 1.16 (n=18) m
- düşey (D): medyan 0.95, %95 0.99, en çok 0.99 (n=18) m
- |roll|: medyan 0.16, %95 0.19, en çok 0.19 (n=18)°
- |pitch|: medyan 0.37, %95 0.40, en çok 0.40 (n=18)°
- |yaw|: medyan 0.78, %95 0.84, en çok 0.85 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 2.27 | 4.55 | 0.50 |
| 54 | 18 | 1.81 | 4.17 | 0.43 |
| 107 | 18 | 1.81 | 4.17 | 0.43 |
| 160 | 18 | 1.81 | 4.17 | 0.43 |
| 212 | 18 | 1.81 | 4.17 | 0.43 |

- Son rapor hatası: **1.81 m** (σ95 4.17 m, 18 gözlem); raporların %100'inde hata ≤ σ95
