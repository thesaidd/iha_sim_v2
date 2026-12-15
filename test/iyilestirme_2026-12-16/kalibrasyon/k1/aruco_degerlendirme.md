# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/kalibrasyon/k1/aruco_log

- Gerçek hedef: ENU (-60.0, -60.0) → (47.3974315, 8.5453666); geolocator NED (-60.01, -60.44, 1.53); EKF origin 47.3979711, 8.5461696, 1.55 m
- Kare: 5453 işlenen, 210 beklenen (marker tam görüntüde), 140 tespitli; sahte tespit (beklenmezken): 1
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -10 ms (medyan fark 0.24 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 25–30 | 99 | 54 | 16 | 29.6 % |
| 30–35 | 100 | 150 | 117 | 78.0 % |
| 35–40 | 100 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.85, %95 3.48, en çok 4.32 (n=140)
- PnP: medyan 1.88, %95 4.17, en çok 6.00 (n=135)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.36, %95 1.87, en çok 2.02 (n=140)
- PnP GERÇEK pozla: medyan 1.30, %95 6.43, en çok 9.15 (n=140)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.46, %95 25.04, en çok 25.82 (n=139)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.24, %95 0.32, en çok 0.34 (n=140) m
- düşey (D): medyan 1.13, %95 1.17, en çok 1.18 (n=140) m
- |roll|: medyan 0.45, %95 0.85, en çok 0.85 (n=140)°
- |pitch|: medyan 0.35, %95 0.55, en çok 0.58 (n=140)°
- |yaw|: medyan 1.80, %95 3.07, en çok 3.16 (n=140)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.27 | 5.37 | 0.05 |
| 109 | 34 | 0.41 | 4.74 | 0.09 |
| 217 | 71 | 0.33 | 4.91 | 0.07 |
| 325 | 106 | 1.05 | 4.82 | 0.22 |
| 432 | 140 | 0.24 | 4.73 | 0.05 |

- Son rapor hatası: **0.24 m** (σ95 4.73 m, 140 gözlem); raporların %100'inde hata ≤ σ95
