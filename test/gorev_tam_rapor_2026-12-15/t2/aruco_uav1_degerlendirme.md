# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t2/aruco_log_uav1

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (248.01, 557.26, 0.13); EKF origin 47.3997692, 8.5335789, 0.18 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3521 işlenen, 666 beklenen (marker tam görüntüde), 27 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 36 | 621 | 0 | 0.0 % |
| 25–30 | 25 | 9 | 0 | 0.0 % |
| 30–35 | 23 | 8 | 2 | 25.0 % |
| 35–40 | 22 | 4 | 2 | 50.0 % |
| 40–50 | 20 | 8 | 7 | 87.5 % |
| 50–80 | 18 | 11 | 11 | 100.0 % |
| 80–1e+09 | 16 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.40, %95 0.76, en çok 0.80 (n=27)
- PnP: medyan 1.01, %95 2.21, en çok 5.09 (n=27)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.27, %95 0.36, en çok 0.37 (n=27)
- PnP GERÇEK pozla: medyan 1.12, %95 2.85, en çok 5.86 (n=27)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.43, %95 3.44, en çok 3.51 (n=27)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.07, en çok 0.07 (n=27) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.03 (n=27) m
- |roll|: medyan 0.17, %95 0.19, en çok 0.19 (n=27)°
- |pitch|: medyan 0.29, %95 0.32, en çok 0.33 (n=27)°
- |yaw|: medyan 0.10, %95 0.13, en çok 0.13 (n=27)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 0.77 | 5.71 | 0.13 |
| 55 | 27 | 0.32 | 2.10 | 0.15 |
| 109 | 27 | 0.32 | 2.10 | 0.15 |
| 163 | 27 | 0.32 | 2.10 | 0.15 |
| 217 | 27 | 0.32 | 2.10 | 0.15 |

- Son rapor hatası: **0.32 m** (σ95 2.10 m, 27 gözlem); raporların %100'inde hata ≤ σ95
