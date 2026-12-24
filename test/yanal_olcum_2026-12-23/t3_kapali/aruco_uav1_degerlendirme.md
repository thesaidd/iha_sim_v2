# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t3_kapali/aruco_log_uav1

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (114.52, 573.22, -0.48); EKF origin 47.3997781, 8.5335955, -0.43 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t3_kapali/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3320 işlenen, 2382 beklenen (marker tam görüntüde), 17 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +110 ms (medyan fark 1.20 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2340 | 0 | 0.0 % |
| 25–30 | 23 | 7 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 19 | 7 | 0 | 0.0 % |
| 40–50 | 18 | 5 | 1 | 20.0 % |
| 50–80 | 15 | 9 | 9 | 100.0 % |
| 80–1e+09 | 14 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.55, %95 1.96, en çok 2.03 (n=17)
- PnP: medyan 2.50, %95 3.24, en çok 3.34 (n=17)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.43, %95 0.45, en çok 0.45 (n=17)
- PnP GERÇEK pozla: medyan 0.89, %95 1.93, en çok 2.08 (n=17)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.40, %95 20.93, en çok 21.00 (n=17)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.87, %95 1.88, en çok 1.89 (n=17) m
- düşey (D): medyan 0.48, %95 0.50, en çok 0.50 (n=17) m
- |roll|: medyan 0.09, %95 0.09, en çok 0.09 (n=17)°
- |pitch|: medyan 0.46, %95 0.46, en çok 0.46 (n=17)°
- |yaw|: medyan 0.06, %95 0.07, en çok 0.07 (n=17)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 1.76 | 7.39 | 0.24 |
| 51 | 17 | 1.49 | 6.15 | 0.24 |
| 102 | 17 | 1.49 | 6.15 | 0.24 |
| 153 | 17 | 1.49 | 6.15 | 0.24 |
| 203 | 17 | 1.49 | 6.15 | 0.24 |

- Son rapor hatası: **1.49 m** (σ95 6.15 m, 17 gözlem); raporların %100'inde hata ≤ σ95
