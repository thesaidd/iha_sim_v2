# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t1_kapali/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (179.26, 557.74, 1.25); EKF origin 47.3997765, 8.5335913, 1.30 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t1_kapali/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3373 işlenen, 2219 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +80 ms (medyan fark 0.65 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2165 | 0 | 0.0 % |
| 25–30 | 22 | 12 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 18 | 9 | 3 | 33.3 % |
| 50–80 | 16 | 12 | 12 | 100.0 % |
| 80–1e+09 | 14 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.06, %95 1.58, en çok 1.76 (n=23)
- PnP: medyan 1.75, %95 2.68, en çok 2.85 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.46, %95 4.78, en çok 5.11 (n=23)
- PnP GERÇEK pozla: medyan 0.73, %95 1.92, en çok 2.15 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.59, %95 20.59, en çok 20.88 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.26, %95 1.27, en çok 1.29 (n=23) m
- düşey (D): medyan 0.78, %95 0.81, en çok 0.81 (n=23) m
- |roll|: medyan 0.04, %95 0.04, en çok 0.04 (n=23)°
- |pitch|: medyan 0.06, %95 0.07, en çok 0.07 (n=23)°
- |yaw|: medyan 0.35, %95 0.36, en çok 0.36 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 1.49 | 7.45 | 0.20 |
| 57 | 23 | 0.97 | 6.09 | 0.16 |
| 114 | 23 | 0.97 | 6.09 | 0.16 |
| 170 | 23 | 0.97 | 6.09 | 0.16 |
| 226 | 23 | 0.97 | 6.09 | 0.16 |

- Son rapor hatası: **0.97 m** (σ95 6.09 m, 23 gözlem); raporların %100'inde hata ≤ σ95
