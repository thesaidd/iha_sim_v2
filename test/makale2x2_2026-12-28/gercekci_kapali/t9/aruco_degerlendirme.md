# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t9/aruco_log

- Gerçek hedef: ENU (-314.7316, 314.7322) → (47.4008019, 8.5419943); geolocator NED (316.07, -313.09, 0.80); EKF origin 47.3979594, 8.5461542, 0.85 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t9/senaryo.json (yaw 49.9°); gz→NED dönüşümü wgs84
- Kare: 2659 işlenen, 27 beklenen (marker tam görüntüde), 24 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +30 ms (medyan fark 1.43 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 27 | 24 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.91, %95 5.33, en çok 5.53 (n=24)
- PnP: medyan 3.99, %95 6.35, en çok 6.99 (n=24)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.29, %95 1.51, en çok 1.55 (n=24)
- PnP GERÇEK pozla: medyan 2.27, %95 4.41, en çok 5.49 (n=24)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 24.67, %95 24.90, en çok 24.94 (n=24)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.51, %95 1.55, en çok 1.55 (n=24) m
- düşey (D): medyan 1.47, %95 1.48, en çok 1.49 (n=24) m
- |roll|: medyan 1.16, %95 1.20, en çok 1.20 (n=24)°
- |pitch|: medyan 0.08, %95 0.16, en çok 0.18 (n=24)°
- |yaw|: medyan 5.02, %95 5.18, en çok 5.23 (n=24)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 5.48 | 6.29 | 0.87 |
| 73 | 24 | 3.79 | 5.00 | 0.76 |
| 146 | 24 | 3.79 | 5.00 | 0.76 |
| 219 | 24 | 3.79 | 5.00 | 0.76 |
| 291 | 24 | 3.79 | 5.00 | 0.76 |

- Son rapor hatası: **3.79 m** (σ95 5.00 m, 24 gözlem); raporların %100'inde hata ≤ σ95
