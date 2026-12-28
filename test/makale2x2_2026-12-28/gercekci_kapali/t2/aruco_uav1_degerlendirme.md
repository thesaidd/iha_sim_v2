# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t2/aruco_log_uav1

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (245.72, 555.84, 1.95); EKF origin 47.3997898, 8.5335978, 2.00 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 2837 işlenen, 490 beklenen (marker tam görüntüde), 17 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +160 ms (medyan fark 1.00 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 33 | 447 | 0 | 0.0 % |
| 25–30 | 23 | 10 | 0 | 0.0 % |
| 30–35 | 20 | 4 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 18 | 6 | 2 | 33.3 % |
| 50–80 | 16 | 8 | 7 | 87.5 % |
| 80–1e+09 | 13 | 9 | 8 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.94, %95 1.41, en çok 1.46 (n=17)
- PnP: medyan 2.59, %95 6.92, en çok 7.75 (n=17)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 5.27, %95 7.26, en çok 7.47 (n=17)
- PnP GERÇEK pozla: medyan 0.75, %95 5.37, en çok 6.24 (n=17)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.77, %95 21.55, en çok 21.65 (n=17)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 2.29, %95 2.33, en çok 2.33 (n=17) m
- düşey (D): medyan 1.87, %95 1.92, en çok 1.93 (n=17) m
- |roll|: medyan 0.10, %95 0.12, en çok 0.12 (n=17)°
- |pitch|: medyan 0.46, %95 0.47, en çok 0.48 (n=17)°
- |yaw|: medyan 1.11, %95 1.17, en çok 1.17 (n=17)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.91 | 9.10 | 0.10 |
| 57 | 17 | 0.94 | 6.16 | 0.15 |
| 113 | 17 | 0.94 | 6.16 | 0.15 |
| 169 | 17 | 0.94 | 6.16 | 0.15 |
| 224 | 17 | 0.94 | 6.16 | 0.15 |

- Son rapor hatası: **0.94 m** (σ95 6.16 m, 17 gözlem); raporların %100'inde hata ≤ σ95
