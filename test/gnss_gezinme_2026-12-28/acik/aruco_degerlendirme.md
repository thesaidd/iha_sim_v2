# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gnss_gezinme_2026-12-28/acik/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (379.62, -388.72, 2.73); EKF origin 47.3979745, 8.5461666, 2.78 m; senaryo /home/bap/sim/iha_sim_v2/test/gnss_gezinme_2026-12-28/acik/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2998 işlenen, 33 beklenen (marker tam görüntüde), 27 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +40 ms (medyan fark 0.39 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 102 | 33 | 27 | 81.8 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.93, %95 4.55, en çok 4.70 (n=27)
- PnP: medyan 3.74, %95 4.83, en çok 4.98 (n=27)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.77, %95 2.27, en çok 2.48 (n=27)
- PnP GERÇEK pozla: medyan 0.89, %95 1.45, en çok 1.50 (n=27)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.76, %95 23.32, en çok 24.16 (n=27)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.75, %95 0.80, en çok 0.83 (n=27) m
- düşey (D): medyan 0.70, %95 0.72, en çok 0.72 (n=27) m
- |roll|: medyan 1.16, %95 1.17, en çok 1.18 (n=27)°
- |pitch|: medyan 0.33, %95 0.43, en çok 0.44 (n=27)°
- |yaw|: medyan 5.36, %95 5.47, en çok 5.48 (n=27)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 2.85 | 3.94 | 0.72 |
| 73 | 27 | 2.92 | 3.44 | 0.85 |
| 145 | 27 | 2.92 | 3.44 | 0.85 |
| 217 | 27 | 2.92 | 3.44 | 0.85 |
| 289 | 27 | 2.92 | 3.44 | 0.85 |

- Son rapor hatası: **2.92 m** (σ95 3.44 m, 27 gözlem); raporların %100'inde hata ≤ σ95
