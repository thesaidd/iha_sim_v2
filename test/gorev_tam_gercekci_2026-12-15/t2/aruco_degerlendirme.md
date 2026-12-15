# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t2/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (449.03, -389.03, 1.65); EKF origin 47.3979613, 8.5461520, 1.70 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3315 işlenen, 29 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -30 ms (medyan fark 1.56 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 141 | 2 | 0 | 0.0 % |
| 30–35 | 99 | 20 | 14 | 70.0 % |
| 35–40 | 100 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.33, %95 3.64, en çok 3.66 (n=21)
- PnP: medyan 3.17, %95 3.77, en çok 3.90 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.32, %95 1.61, en çok 1.67 (n=21)
- PnP GERÇEK pozla: medyan 1.50, %95 1.94, en çok 2.16 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.73, %95 24.01, en çok 24.06 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.64, %95 1.69, en çok 1.69 (n=21) m
- düşey (D): medyan 1.75, %95 1.77, en çok 1.78 (n=21) m
- |roll|: medyan 0.59, %95 0.63, en çok 0.63 (n=21)°
- |pitch|: medyan 0.72, %95 0.81, en çok 0.81 (n=21)°
- |yaw|: medyan 0.02, %95 0.05, en çok 0.06 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 3.22 | 5.87 | 0.55 |
| 70 | 21 | 3.36 | 4.50 | 0.75 |
| 140 | 21 | 3.36 | 4.50 | 0.75 |
| 210 | 21 | 3.36 | 4.50 | 0.75 |
| 279 | 21 | 3.36 | 4.50 | 0.75 |

- Son rapor hatası: **3.36 m** (σ95 4.50 m, 21 gözlem); raporların %100'inde hata ≤ σ95
