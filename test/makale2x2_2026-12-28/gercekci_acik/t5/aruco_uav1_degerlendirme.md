# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t5/aruco_log_uav1

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (154.79, 511.35, 1.56); EKF origin 47.3997818, 8.5335916, 1.61 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_acik/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3875 işlenen, 2639 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +90 ms (medyan fark 0.81 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2591 | 0 | 0.0 % |
| 25–30 | 22 | 9 | 0 | 0.0 % |
| 30–35 | 20 | 8 | 0 | 0.0 % |
| 35–40 | 19 | 5 | 0 | 0.0 % |
| 40–50 | 17 | 7 | 0 | 0.0 % |
| 50–80 | 15 | 10 | 10 | 100.0 % |
| 80–1e+09 | 13 | 9 | 8 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.86, %95 2.39, en çok 2.45 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 4.14, %95 5.48, en çok 5.68 (n=18)
- PnP GERÇEK pozla: medyan 0.71, %95 1.46, en çok 1.47 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.45, %95 20.15, en çok 20.29 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.43, %95 1.44, en çok 1.44 (n=18) m
- düşey (D): medyan 1.94, %95 1.95, en çok 1.95 (n=18) m
- |roll|: medyan 0.09, %95 0.11, en çok 0.11 (n=18)°
- |pitch|: medyan 0.37, %95 0.41, en çok 0.41 (n=18)°
- |yaw|: medyan 0.28, %95 0.29, en çok 0.29 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.36 | 5.64 | 0.42 |
| 55 | 18 | 1.91 | 4.33 | 0.44 |
| 109 | 18 | 1.91 | 4.33 | 0.44 |
| 163 | 18 | 1.91 | 4.33 | 0.44 |
| 217 | 18 | 1.91 | 4.33 | 0.44 |

- Son rapor hatası: **1.91 m** (σ95 4.33 m, 18 gözlem); raporların %100'inde hata ≤ σ95
