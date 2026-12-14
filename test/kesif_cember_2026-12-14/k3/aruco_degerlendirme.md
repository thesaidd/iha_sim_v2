# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k3/aruco_log

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (315.43, -372.73, 0.01); EKF origin 47.3979711, 8.5461639, 0.06 m; senaryo /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 1799 işlenen, 15 beklenen (marker tam görüntüde), 15 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 8 | 8 | 100.0 % |
| 35–40 | 100 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.25, %95 0.45, en çok 0.45 (n=15)
- PnP: medyan 0.52, %95 0.79, en çok 0.88 (n=15)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.09, en çok 0.09 (n=15)
- PnP GERÇEK pozla: medyan 0.72, %95 1.07, en çok 1.18 (n=15)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.14, %95 1.71, en çok 1.73 (n=15)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.07, en çok 0.07 (n=15) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.02 (n=15) m
- |roll|: medyan 0.03, %95 0.04, en çok 0.04 (n=15)°
- |pitch|: medyan 0.05, %95 0.08, en çok 0.08 (n=15)°
- |yaw|: medyan 0.45, %95 0.51, en çok 0.53 (n=15)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 0.43 | 2.45 | 0.18 |
| 51 | 15 | 0.25 | 1.82 | 0.14 |
| 102 | 15 | 0.25 | 1.82 | 0.14 |
| 153 | 15 | 0.25 | 1.82 | 0.14 |
| 203 | 15 | 0.25 | 1.82 | 0.14 |

- Son rapor hatası: **0.25 m** (σ95 1.82 m, 15 gözlem); raporların %100'inde hata ≤ σ95
