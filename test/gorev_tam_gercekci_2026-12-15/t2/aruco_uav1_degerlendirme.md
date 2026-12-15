# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t2/aruco_log_uav1

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (249.68, 558.37, 2.47); EKF origin 47.3997542, 8.5335641, 2.52 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3569 işlenen, 559 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -110 ms (medyan fark 0.82 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 35 | 509 | 0 | 0.0 % |
| 25–30 | 22 | 12 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 19 | 2 | 0 | 0.0 % |
| 40–50 | 17 | 7 | 2 | 28.6 % |
| 50–80 | 15 | 13 | 11 | 84.6 % |
| 80–1e+09 | 13 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.10, %95 3.71, en çok 3.90 (n=22)
- PnP: medyan 1.57, %95 1.81, en çok 3.67 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 6.45, %95 8.80, en çok 9.21 (n=22)
- PnP GERÇEK pozla: medyan 0.74, %95 2.33, en çok 5.19 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.03, %95 21.44, en çok 21.55 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.70, %95 1.73, en çok 1.73 (n=22) m
- düşey (D): medyan 2.19, %95 2.23, en çok 2.23 (n=22) m
- |roll|: medyan 0.17, %95 0.19, en çok 0.19 (n=22)°
- |pitch|: medyan 0.07, %95 0.08, en çok 0.08 (n=22)°
- |yaw|: medyan 1.03, %95 1.06, en çok 1.07 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 3.81 | 9.40 | 0.40 |
| 56 | 22 | 2.89 | 6.21 | 0.47 |
| 112 | 22 | 2.89 | 6.21 | 0.47 |
| 168 | 22 | 2.89 | 6.21 | 0.47 |
| 223 | 22 | 2.89 | 6.21 | 0.47 |

- Son rapor hatası: **2.89 m** (σ95 6.21 m, 22 gözlem); raporların %100'inde hata ≤ σ95
