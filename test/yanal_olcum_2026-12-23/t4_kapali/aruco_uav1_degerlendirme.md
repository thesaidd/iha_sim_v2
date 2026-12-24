# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t4_kapali/aruco_log_uav1

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (197.27, 615.32, -0.80); EKF origin 47.3997656, 8.5335752, -0.75 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t4_kapali/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2305 işlenen, 1388 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -20 ms (medyan fark 0.27 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1338 | 0 | 0.0 % |
| 25–30 | 20 | 9 | 0 | 0.0 % |
| 30–35 | 19 | 7 | 0 | 0.0 % |
| 35–40 | 17 | 6 | 0 | 0.0 % |
| 40–50 | 16 | 8 | 3 | 37.5 % |
| 50–80 | 14 | 12 | 11 | 91.7 % |
| 80–1e+09 | 12 | 8 | 7 | 87.5 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.75, %95 2.87, en çok 2.98 (n=21)
- PnP: medyan 0.35, %95 1.25, en çok 1.50 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.14, %95 1.18, en çok 1.18 (n=21)
- PnP GERÇEK pozla: medyan 0.90, %95 2.12, en çok 2.40 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.40, %95 20.98, en çok 21.16 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.38, %95 0.42, en çok 0.42 (n=21) m
- düşey (D): medyan 0.64, %95 0.65, en çok 0.65 (n=21) m
- |roll|: medyan 0.47, %95 0.48, en çok 0.49 (n=21)°
- |pitch|: medyan 0.69, %95 0.70, en çok 0.70 (n=21)°
- |yaw|: medyan 0.30, %95 0.34, en çok 0.35 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 8 | 2.56 | 7.48 | 0.34 |
| 155 | 21 | 1.56 | 6.35 | 0.25 |
| 309 | 21 | 1.56 | 6.35 | 0.25 |
| 463 | 21 | 1.56 | 6.35 | 0.25 |
| 616 | 21 | 1.56 | 6.35 | 0.25 |

- Son rapor hatası: **1.56 m** (σ95 6.35 m, 21 gözlem); raporların %100'inde hata ≤ σ95
