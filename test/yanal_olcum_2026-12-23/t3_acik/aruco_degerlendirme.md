# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t3_acik/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (315.22, -372.70, -1.14); EKF origin 47.3979730, 8.5461636, -1.09 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t3_acik/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3988 işlenen, 27 beklenen (marker tam görüntüde), 24 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.12 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 22 | 20 | 90.9 % |
| 35–40 | 100 | 5 | 4 | 80.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.83, %95 2.03, en çok 2.11 (n=24)
- PnP: medyan 1.97, %95 2.44, en çok 2.62 (n=24)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.14, %95 1.20, en çok 1.24 (n=24)
- PnP GERÇEK pozla: medyan 0.87, %95 1.24, en çok 1.29 (n=24)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.50, %95 24.56, en çok 25.07 (n=24)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.12, %95 0.14, en çok 0.15 (n=24) m
- düşey (D): medyan 1.34, %95 1.34, en çok 1.35 (n=24) m
- |roll|: medyan 0.07, %95 0.18, en çok 0.20 (n=24)°
- |pitch|: medyan 0.60, %95 0.62, en çok 0.63 (n=24)°
- |yaw|: medyan 0.37, %95 0.47, en çok 0.48 (n=24)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 2.02 | 4.05 | 0.50 |
| 64 | 24 | 1.85 | 3.43 | 0.54 |
| 128 | 24 | 1.85 | 3.43 | 0.54 |
| 192 | 24 | 1.85 | 3.43 | 0.54 |
| 255 | 24 | 1.85 | 3.43 | 0.54 |

- Son rapor hatası: **1.85 m** (σ95 3.43 m, 24 gözlem); raporların %100'inde hata ≤ σ95
