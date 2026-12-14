# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k3b/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (315.39, -372.72, -0.05); EKF origin 47.3979714, 8.5461638, 0.00 m; senaryo /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k3b/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 3281 işlenen, 33 beklenen (marker tam görüntüde), 32 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 16 | 16 | 100.0 % |
| 35–40 | 101 | 17 | 16 | 94.1 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.64, %95 0.89, en çok 0.93 (n=32)
- PnP: medyan 0.90, %95 1.20, en çok 1.25 (n=32)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.07, %95 0.11, en çok 0.12 (n=32)
- PnP GERÇEK pozla: medyan 0.69, %95 1.05, en çok 1.09 (n=32)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.17, %95 1.70, en çok 1.82 (n=32)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.08, en çok 0.08 (n=32) m
- düşey (D): medyan 0.01, %95 0.03, en çok 0.03 (n=32) m
- |roll|: medyan 0.24, %95 0.25, en çok 0.25 (n=32)°
- |pitch|: medyan 0.10, %95 0.11, en çok 0.11 (n=32)°
- |yaw|: medyan 0.44, %95 0.45, en çok 0.46 (n=32)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.91 | 3.11 | 0.29 |
| 51 | 32 | 0.61 | 1.70 | 0.36 |
| 102 | 32 | 0.61 | 1.70 | 0.36 |
| 152 | 32 | 0.61 | 1.70 | 0.36 |
| 202 | 32 | 0.61 | 1.70 | 0.36 |

- Son rapor hatası: **0.61 m** (σ95 1.70 m, 32 gözlem); raporların %100'inde hata ≤ σ95
