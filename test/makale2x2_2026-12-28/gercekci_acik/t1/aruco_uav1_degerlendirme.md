# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t1/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (177.90, 557.38, -1.36); EKF origin 47.3997888, 8.5335962, -1.31 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2984 işlenen, 1912 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +180 ms (medyan fark 1.47 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1861 | 0 | 0.0 % |
| 25–30 | 22 | 9 | 0 | 0.0 % |
| 30–35 | 20 | 6 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 17 | 8 | 4 | 50.0 % |
| 50–80 | 15 | 13 | 12 | 92.3 % |
| 80–1e+09 | 13 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 3.87, %95 4.76, en çok 7.40 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 2.38, %95 2.63, en çok 2.64 (n=25)
- PnP GERÇEK pozla: medyan 0.87, %95 1.89, en çok 4.96 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.77, %95 20.67, en çok 20.74 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 2.68, %95 2.70, en çok 2.70 (n=25) m
- düşey (D): medyan 1.69, %95 1.71, en çok 1.71 (n=25) m
- |roll|: medyan 0.11, %95 0.12, en çok 0.12 (n=25)°
- |pitch|: medyan 0.11, %95 0.14, en çok 0.14 (n=25)°
- |yaw|: medyan 1.30, %95 1.32, en çok 1.33 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 8 | 4.75 | 4.91 | 0.97 |
| 61 | 25 | 3.91 | 4.37 | 0.89 |
| 122 | 25 | 3.91 | 4.37 | 0.89 |
| 183 | 25 | 3.91 | 4.37 | 0.89 |
| 243 | 25 | 3.91 | 4.37 | 0.89 |

- Son rapor hatası: **3.91 m** (σ95 4.37 m, 25 gözlem); raporların %100'inde hata ≤ σ95
