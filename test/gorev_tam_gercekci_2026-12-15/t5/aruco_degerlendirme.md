# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t5/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (357.21, -434.22, 0.46); EKF origin 47.3979613, 8.5461550, 0.51 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3678 işlenen, 30 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -140 ms (medyan fark 0.29 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 98 | 30 | 22 | 73.3 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 4.02, %95 4.37, en çok 4.38 (n=22)
- PnP: medyan 4.23, %95 4.64, en çok 4.88 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.34, %95 1.50, en çok 1.52 (n=22)
- PnP GERÇEK pozla: medyan 2.49, %95 4.88, en çok 7.59 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.91, %95 24.98, en çok 25.35 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.95, %95 1.99, en çok 1.99 (n=22) m
- düşey (D): medyan 1.20, %95 1.23, en çok 1.23 (n=22) m
- |roll|: medyan 0.36, %95 0.37, en çok 0.37 (n=22)°
- |pitch|: medyan 0.29, %95 0.52, en çok 0.52 (n=22)°
- |yaw|: medyan 0.41, %95 0.45, en çok 0.46 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 3.83 | 5.95 | 0.64 |
| 90 | 22 | 4.06 | 5.04 | 0.80 |
| 179 | 22 | 4.06 | 5.04 | 0.80 |
| 268 | 22 | 4.06 | 5.04 | 0.80 |
| 356 | 22 | 4.06 | 5.04 | 0.80 |

- Son rapor hatası: **4.06 m** (σ95 5.04 m, 22 gözlem); raporların %100'inde hata ≤ σ95
