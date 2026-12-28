# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t10/aruco_log_uav1

- Gerçek hedef: ENU (-329.9388, 295.1947) → (47.4006261, 8.5417929); geolocator NED (96.13, 618.36, 2.66); EKF origin 47.3997619, 8.5335770, 2.71 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t10/senaryo.json (yaw -151.9°); gz→NED dönüşümü wgs84
- Kare: 3582 işlenen, 2563 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -40 ms (medyan fark 0.61 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2518 | 0 | 0.0 % |
| 25–30 | 23 | 8 | 0 | 0.0 % |
| 30–35 | 21 | 6 | 0 | 0.0 % |
| 35–40 | 19 | 5 | 0 | 0.0 % |
| 40–50 | 18 | 7 | 3 | 42.9 % |
| 50–80 | 16 | 12 | 11 | 91.7 % |
| 80–1e+09 | 14 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.88, %95 3.83, en çok 3.91 (n=21)
- PnP: medyan 1.22, %95 1.78, en çok 2.13 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 6.89, %95 9.01, en çok 9.18 (n=21)
- PnP GERÇEK pozla: medyan 0.90, %95 2.02, en çok 2.57 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.10, %95 21.34, en çok 21.54 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.83, %95 0.83, en çok 0.84 (n=21) m
- düşey (D): medyan 2.17, %95 2.20, en çok 2.20 (n=21) m
- |roll|: medyan 0.29, %95 0.30, en çok 0.30 (n=21)°
- |pitch|: medyan 0.08, %95 0.10, en çok 0.10 (n=21)°
- |yaw|: medyan 1.33, %95 1.36, en çok 1.36 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 3.87 | 8.97 | 0.43 |
| 59 | 21 | 2.65 | 6.23 | 0.43 |
| 117 | 21 | 2.65 | 6.23 | 0.43 |
| 175 | 21 | 2.65 | 6.23 | 0.43 |
| 233 | 21 | 2.65 | 6.23 | 0.43 |

- Son rapor hatası: **2.65 m** (σ95 6.23 m, 21 gözlem); raporların %100'inde hata ≤ σ95
