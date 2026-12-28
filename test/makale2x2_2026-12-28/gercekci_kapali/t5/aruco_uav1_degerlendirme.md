# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t5/aruco_log_uav1

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (155.04, 512.13, -1.82); EKF origin 47.3997795, 8.5335811, -1.77 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 2850 işlenen, 1515 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +60 ms (medyan fark 0.55 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1471 | 0 | 0.0 % |
| 25–30 | 22 | 10 | 0 | 0.0 % |
| 30–35 | 20 | 5 | 0 | 0.0 % |
| 35–40 | 19 | 5 | 0 | 0.0 % |
| 40–50 | 18 | 9 | 3 | 33.3 % |
| 50–80 | 16 | 8 | 8 | 100.0 % |
| 80–1e+09 | 13 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.52, %95 3.09, en çok 3.13 (n=18)
- PnP: medyan 1.98, %95 3.48, en çok 3.62 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.48, %95 3.98, en çok 4.00 (n=18)
- PnP GERÇEK pozla: medyan 0.86, %95 2.49, en çok 2.65 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.93, %95 21.68, en çok 21.72 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.97, %95 1.04, en çok 1.04 (n=18) m
- düşey (D): medyan 1.23, %95 1.24, en çok 1.24 (n=18) m
- |roll|: medyan 0.80, %95 0.83, en çok 0.83 (n=18)°
- |pitch|: medyan 0.61, %95 0.61, en çok 0.61 (n=18)°
- |yaw|: medyan 0.83, %95 0.84, en çok 0.84 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 2.96 | 8.50 | 0.35 |
| 54 | 18 | 2.35 | 6.61 | 0.36 |
| 108 | 18 | 2.35 | 6.61 | 0.36 |
| 162 | 18 | 2.35 | 6.61 | 0.36 |
| 215 | 18 | 2.35 | 6.61 | 0.36 |

- Son rapor hatası: **2.35 m** (σ95 6.61 m, 18 gözlem); raporların %100'inde hata ≤ σ95
