# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t3_kapali/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (314.87, -372.71, -0.53); EKF origin 47.3979761, 8.5461636, -0.48 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t3_kapali/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 4078 işlenen, 29 beklenen (marker tam görüntüde), 27 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 23 | 22 | 95.7 % |
| 35–40 | 101 | 6 | 5 | 83.3 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.24, %95 0.30, en çok 0.33 (n=27)
- PnP: medyan 0.56, %95 0.83, en çok 0.90 (n=27)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.22, %95 1.36, en çok 1.38 (n=27)
- PnP GERÇEK pozla: medyan 0.83, %95 1.13, en çok 1.19 (n=27)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.92, %95 24.38, en çok 24.54 (n=27)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.09, en çok 0.09 (n=27) m
- düşey (D): medyan 0.72, %95 0.74, en çok 0.74 (n=27) m
- |roll|: medyan 0.25, %95 0.30, en çok 0.31 (n=27)°
- |pitch|: medyan 0.39, %95 0.43, en çok 0.43 (n=27)°
- |yaw|: medyan 0.24, %95 0.29, en çok 0.30 (n=27)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 8 | 0.25 | 3.85 | 0.06 |
| 63 | 27 | 0.23 | 3.47 | 0.07 |
| 126 | 27 | 0.23 | 3.47 | 0.07 |
| 189 | 27 | 0.23 | 3.47 | 0.07 |
| 251 | 27 | 0.23 | 3.47 | 0.07 |

- Son rapor hatası: **0.23 m** (σ95 3.47 m, 27 gözlem); raporların %100'inde hata ≤ σ95
