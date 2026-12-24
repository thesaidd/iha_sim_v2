# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t10/aruco_log_uav1

- Gerçek hedef: ENU (-329.9388, 295.1947) → (47.4006261, 8.5417929); geolocator NED (95.31, 618.27, 0.14); EKF origin 47.3997693, 8.5335783, 0.19 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t10/senaryo.json (yaw -151.9°); gz→NED dönüşümü wgs84
- Kare: 3887 işlenen, 2796 beklenen (marker tam görüntüde), 27 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.02 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2753 | 0 | 0.0 % |
| 25–30 | 25 | 9 | 0 | 0.0 % |
| 30–35 | 23 | 6 | 1 | 16.7 % |
| 35–40 | 21 | 5 | 5 | 100.0 % |
| 40–50 | 20 | 6 | 4 | 66.7 % |
| 50–80 | 18 | 12 | 12 | 100.0 % |
| 80–1e+09 | 17 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.29, %95 0.42, en çok 0.44 (n=27)
- PnP: medyan 0.76, %95 5.69, en çok 7.32 (n=26)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.26, %95 0.34, en çok 0.38 (n=27)
- PnP GERÇEK pozla: medyan 0.90, %95 6.06, en çok 8.80 (n=27)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.85, %95 2.84, en çok 3.13 (n=27)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.02, %95 0.04, en çok 0.05 (n=27) m
- düşey (D): medyan 0.07, %95 0.09, en çok 0.09 (n=27) m
- |roll|: medyan 0.31, %95 0.32, en çok 0.33 (n=27)°
- |pitch|: medyan 0.05, %95 0.06, en çok 0.06 (n=27)°
- |yaw|: medyan 0.22, %95 0.25, en çok 0.25 (n=27)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.44 | 9.50 | 0.05 |
| 59 | 27 | 0.29 | 2.10 | 0.14 |
| 118 | 27 | 0.29 | 2.10 | 0.14 |
| 176 | 27 | 0.29 | 2.10 | 0.14 |
| 234 | 27 | 0.29 | 2.10 | 0.14 |

- Son rapor hatası: **0.29 m** (σ95 2.10 m, 27 gözlem); raporların %100'inde hata ≤ σ95
