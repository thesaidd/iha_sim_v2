# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t5/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.13, -435.37, 1.18); EKF origin 47.3979711, 8.5461703, 1.23 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 2199 işlenen, 26 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 26 | 25 | 96.2 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.24, %95 5.05, en çok 5.34 (n=25)
- PnP: medyan 3.30, %95 5.26, en çok 5.46 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.29, %95 1.57, en çok 1.61 (n=25)
- PnP GERÇEK pozla: medyan 1.94, %95 2.22, en çok 2.28 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 23.72, %95 24.44, en çok 24.50 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.13, en çok 0.13 (n=25) m
- düşey (D): medyan 1.79, %95 1.81, en çok 1.81 (n=25) m
- |roll|: medyan 0.55, %95 0.57, en çok 0.57 (n=25)°
- |pitch|: medyan 0.45, %95 0.58, en çok 0.59 (n=25)°
- |yaw|: medyan 4.41, %95 4.59, en çok 4.61 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 5.34 | 5.63 | 0.95 |
| 86 | 25 | 3.22 | 3.62 | 0.89 |
| 171 | 25 | 3.22 | 3.62 | 0.89 |
| 256 | 25 | 3.22 | 3.62 | 0.89 |
| 340 | 25 | 3.22 | 3.62 | 0.89 |

- Son rapor hatası: **3.22 m** (σ95 3.62 m, 25 gözlem); raporların %99'inde hata ≤ σ95
