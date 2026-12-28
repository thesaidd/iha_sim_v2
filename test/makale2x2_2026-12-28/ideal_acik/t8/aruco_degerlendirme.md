# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t8/aruco_log

- Gerçek hedef: ENU (-371.706, 403.9104) → (47.4016039, 8.5412395); geolocator NED (403.97, -370.64, -0.01); EKF origin 47.3979711, 8.5461641, 0.04 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t8/senaryo.json (yaw 45.5°); gz→NED dönüşümü wgs84
- Kare: 3165 işlenen, 21 beklenen (marker tam görüntüde), 20 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 21 | 20 | 95.2 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.05, %95 1.36, en çok 1.39 (n=20)
- PnP: medyan 1.16, %95 1.47, en çok 1.52 (n=20)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.09, en çok 0.10 (n=20)
- PnP GERÇEK pozla: medyan 0.91, %95 1.38, en çok 1.45 (n=20)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.01, %95 1.68, en çok 1.84 (n=20)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.04, en çok 0.04 (n=20) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.03 (n=20) m
- |roll|: medyan 0.13, %95 0.13, en çok 0.14 (n=20)°
- |pitch|: medyan 0.23, %95 0.24, en çok 0.24 (n=20)°
- |yaw|: medyan 2.05, %95 2.06, en çok 2.06 (n=20)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 1.28 | 4.24 | 0.30 |
| 76 | 20 | 1.00 | 3.94 | 0.25 |
| 151 | 20 | 1.00 | 3.94 | 0.25 |
| 226 | 20 | 1.00 | 3.94 | 0.25 |
| 301 | 20 | 1.00 | 3.94 | 0.25 |

- Son rapor hatası: **1.00 m** (σ95 3.94 m, 20 gözlem); raporların %100'inde hata ≤ σ95
