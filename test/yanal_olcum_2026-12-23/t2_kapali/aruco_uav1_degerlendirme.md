# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t2_kapali/aruco_log_uav1

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (249.11, 557.66, 1.74); EKF origin 47.3997594, 8.5335735, 1.79 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t2_kapali/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3460 işlenen, 600 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -80 ms (medyan fark 0.57 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 36 | 546 | 0 | 0.0 % |
| 25–30 | 22 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 18 | 9 | 4 | 44.4 % |
| 50–80 | 16 | 13 | 13 | 100.0 % |
| 80–1e+09 | 13 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.40, %95 3.43, en çok 3.47 (n=25)
- PnP: medyan 0.68, %95 2.69, en çok 4.33 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 4.91, %95 6.68, en çok 6.81 (n=25)
- PnP GERÇEK pozla: medyan 0.88, %95 4.16, en çok 5.90 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.21, %95 21.21, en çok 21.39 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.22, %95 1.26, en çok 1.26 (n=25) m
- düşey (D): medyan 1.59, %95 1.63, en çok 1.64 (n=25) m
- |roll|: medyan 0.01, %95 0.02, en çok 0.02 (n=25)°
- |pitch|: medyan 0.09, %95 0.09, en çok 0.09 (n=25)°
- |yaw|: medyan 0.10, %95 0.11, en çok 0.11 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 8 | 3.21 | 7.71 | 0.42 |
| 52 | 25 | 2.24 | 6.34 | 0.35 |
| 103 | 25 | 2.24 | 6.34 | 0.35 |
| 154 | 25 | 2.24 | 6.34 | 0.35 |
| 204 | 25 | 2.24 | 6.34 | 0.35 |

- Son rapor hatası: **2.24 m** (σ95 6.34 m, 25 gözlem); raporların %100'inde hata ≤ σ95
