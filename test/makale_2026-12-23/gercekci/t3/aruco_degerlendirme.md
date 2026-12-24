# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t3/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (316.01, -372.78, -0.02); EKF origin 47.3979659, 8.5461646, 0.03 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3651 işlenen, 32 beklenen (marker tam görüntüde), 32 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 25 | 25 | 100.0 % |
| 35–40 | 101 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.84, %95 2.39, en çok 2.45 (n=32)
- PnP: medyan 1.38, %95 1.77, en çok 1.85 (n=32)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.37, %95 1.59, en çok 1.60 (n=32)
- PnP GERÇEK pozla: medyan 0.79, %95 1.67, en çok 2.34 (n=32)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.46, %95 24.38, en çok 24.44 (n=32)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.07, en çok 0.07 (n=32) m
- düşey (D): medyan 0.05, %95 0.12, en çok 0.13 (n=32) m
- |roll|: medyan 0.54, %95 0.63, en çok 0.64 (n=32)°
- |pitch|: medyan 1.01, %95 1.10, en çok 1.14 (n=32)°
- |yaw|: medyan 0.76, %95 0.80, en çok 0.80 (n=32)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 2.41 | 4.51 | 0.54 |
| 68 | 32 | 1.82 | 3.54 | 0.51 |
| 136 | 32 | 1.82 | 3.54 | 0.51 |
| 203 | 32 | 1.82 | 3.54 | 0.51 |
| 270 | 32 | 1.82 | 3.54 | 0.51 |

- Son rapor hatası: **1.82 m** (σ95 3.54 m, 32 gözlem); raporların %100'inde hata ≤ σ95
