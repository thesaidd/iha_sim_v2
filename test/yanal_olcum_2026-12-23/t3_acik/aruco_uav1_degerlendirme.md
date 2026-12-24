# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t3_acik/aruco_log_uav1

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (113.51, 573.58, -0.07); EKF origin 47.3997871, 8.5335907, -0.02 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t3_acik/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3394 işlenen, 2448 beklenen (marker tam görüntüde), 12 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +110 ms (medyan fark 1.29 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2408 | 0 | 0.0 % |
| 25–30 | 23 | 10 | 0 | 0.0 % |
| 30–35 | 21 | 8 | 0 | 0.0 % |
| 35–40 | 19 | 5 | 0 | 0.0 % |
| 40–50 | 18 | 3 | 0 | 0.0 % |
| 50–80 | 16 | 7 | 6 | 85.7 % |
| 80–1e+09 | 13 | 7 | 6 | 85.7 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 2.45, %95 3.10, en çok 3.11 (n=12)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.55, %95 0.96, en çok 0.98 (n=12)
- PnP GERÇEK pozla: medyan 0.59, %95 1.35, en çok 1.35 (n=12)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.79, %95 20.54, en çok 20.59 (n=12)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.96, %95 1.98, en çok 1.98 (n=12) m
- düşey (D): medyan 0.88, %95 0.89, en çok 0.89 (n=12) m
- |roll|: medyan 0.38, %95 0.38, en çok 0.38 (n=12)°
- |pitch|: medyan 0.36, %95 0.37, en çok 0.37 (n=12)°
- |yaw|: medyan 0.01, %95 0.02, en çok 0.02 (n=12)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 3.11 | 5.44 | 0.57 |
| 52 | 12 | 2.53 | 4.27 | 0.59 |
| 104 | 12 | 2.53 | 4.27 | 0.59 |
| 156 | 12 | 2.53 | 4.27 | 0.59 |
| 207 | 12 | 2.53 | 4.27 | 0.59 |

- Son rapor hatası: **2.53 m** (σ95 4.27 m, 12 gözlem); raporların %100'inde hata ≤ σ95
