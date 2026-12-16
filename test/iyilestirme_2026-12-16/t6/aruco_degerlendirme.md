# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t6/aruco_log

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (396.74, -436.06, -1.77); EKF origin 47.3979731, 8.5461630, -1.72 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 1999 işlenen, 18 beklenen (marker tam görüntüde), 17 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +10 ms (medyan fark 0.09 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 16 | 16 | 100.0 % |
| 35–40 | 100 | 2 | 1 | 50.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.75, %95 3.59, en çok 4.32 (n=17)
- PnP: medyan 2.79, %95 3.85, en çok 4.38 (n=17)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.97, %95 1.16, en çok 1.28 (n=17)
- PnP GERÇEK pozla: medyan 0.78, %95 1.18, en çok 1.40 (n=17)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.00, %95 23.16, en çok 23.73 (n=17)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.13, %95 0.14, en çok 0.14 (n=17) m
- düşey (D): medyan 1.27, %95 1.30, en çok 1.32 (n=17) m
- |roll|: medyan 1.17, %95 1.18, en çok 1.18 (n=17)°
- |pitch|: medyan 0.13, %95 0.17, en çok 0.18 (n=17)°
- |yaw|: medyan 5.71, %95 5.77, en çok 5.84 (n=17)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 3.16 | 4.29 | 0.74 |
| 75 | 17 | 2.42 | 3.55 | 0.68 |
| 149 | 17 | 2.42 | 3.55 | 0.68 |
| 223 | 17 | 2.42 | 3.55 | 0.68 |
| 297 | 17 | 2.42 | 3.55 | 0.68 |

- Son rapor hatası: **2.42 m** (σ95 3.55 m, 17 gözlem); raporların %100'inde hata ≤ σ95
