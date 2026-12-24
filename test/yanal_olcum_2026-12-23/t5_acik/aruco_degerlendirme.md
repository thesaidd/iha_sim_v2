# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t5_acik/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.24, -434.63, -1.97); EKF origin 47.3979701, 8.5461605, -1.92 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t5_acik/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3422 işlenen, 29 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.14 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 29 | 21 | 72.4 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.97, %95 2.85, en çok 2.93 (n=21)
- PnP: medyan 1.70, %95 2.88, en çok 3.39 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.67, %95 1.88, en çok 1.89 (n=21)
- PnP GERÇEK pozla: medyan 1.95, %95 2.30, en çok 3.79 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.68, %95 24.28, en çok 24.32 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.14, %95 0.15, en çok 0.16 (n=21) m
- düşey (D): medyan 2.31, %95 2.33, en çok 2.33 (n=21) m
- |roll|: medyan 0.83, %95 0.86, en çok 0.86 (n=21)°
- |pitch|: medyan 0.25, %95 0.26, en çok 0.28 (n=21)°
- |yaw|: medyan 2.36, %95 2.40, en çok 2.41 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.93 | 5.40 | 0.54 |
| 82 | 21 | 2.00 | 3.57 | 0.56 |
| 164 | 21 | 2.00 | 3.57 | 0.56 |
| 246 | 21 | 2.00 | 3.57 | 0.56 |
| 327 | 21 | 2.00 | 3.57 | 0.56 |

- Son rapor hatası: **2.00 m** (σ95 3.57 m, 21 gözlem); raporların %100'inde hata ≤ σ95
