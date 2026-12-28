# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t1/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (178.87, 557.83, -2.82); EKF origin 47.3997801, 8.5335901, -2.77 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2879 işlenen, 1806 beklenen (marker tam görüntüde), 17 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +100 ms (medyan fark 0.81 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1762 | 0 | 0.0 % |
| 25–30 | 21 | 9 | 0 | 0.0 % |
| 30–35 | 19 | 6 | 0 | 0.0 % |
| 35–40 | 18 | 6 | 0 | 0.0 % |
| 40–50 | 17 | 5 | 0 | 0.0 % |
| 50–80 | 15 | 9 | 8 | 88.9 % |
| 80–1e+09 | 12 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.62, %95 2.82, en çok 2.86 (n=17)
- PnP: medyan 2.30, %95 3.25, en çok 3.43 (n=17)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 5.57, %95 6.92, en çok 7.02 (n=17)
- PnP GERÇEK pozla: medyan 0.56, %95 1.57, en çok 1.76 (n=17)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.33, %95 21.19, en çok 21.88 (n=17)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.54, %95 1.56, en çok 1.56 (n=17) m
- düşey (D): medyan 2.06, %95 2.07, en çok 2.07 (n=17) m
- |roll|: medyan 0.09, %95 0.10, en çok 0.10 (n=17)°
- |pitch|: medyan 0.17, %95 0.18, en çok 0.18 (n=17)°
- |yaw|: medyan 1.01, %95 1.02, en çok 1.02 (n=17)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 2.80 | 8.00 | 0.35 |
| 62 | 17 | 2.62 | 6.16 | 0.43 |
| 123 | 17 | 2.62 | 6.16 | 0.43 |
| 184 | 17 | 2.62 | 6.16 | 0.43 |
| 244 | 17 | 2.62 | 6.16 | 0.43 |

- Son rapor hatası: **2.62 m** (σ95 6.16 m, 17 gözlem); raporların %100'inde hata ≤ σ95
