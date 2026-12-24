# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t6_kapali/aruco_log

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (396.81, -436.13, 0.17); EKF origin 47.3979725, 8.5461640, 0.22 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t6_kapali/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 2851 işlenen, 21 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +10 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 21 | 18 | 85.7 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.66, %95 1.82, en çok 1.83 (n=18)
- PnP: medyan 2.07, %95 2.37, en çok 2.40 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.36, %95 1.49, en çok 1.50 (n=18)
- PnP GERÇEK pozla: medyan 0.75, %95 1.35, en çok 1.62 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.14, %95 23.05, en çok 23.10 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.09, %95 0.11, en çok 0.11 (n=18) m
- düşey (D): medyan 0.54, %95 0.55, en çok 0.55 (n=18) m
- |roll|: medyan 1.00, %95 1.03, en çok 1.03 (n=18)°
- |pitch|: medyan 0.20, %95 0.22, en çok 0.23 (n=18)°
- |yaw|: medyan 0.78, %95 0.83, en çok 0.84 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 7 | 1.78 | 3.83 | 0.46 |
| 73 | 18 | 1.62 | 3.51 | 0.46 |
| 146 | 18 | 1.62 | 3.51 | 0.46 |
| 218 | 18 | 1.62 | 3.51 | 0.46 |
| 290 | 18 | 1.62 | 3.51 | 0.46 |

- Son rapor hatası: **1.62 m** (σ95 3.51 m, 18 gözlem); raporların %100'inde hata ≤ σ95
