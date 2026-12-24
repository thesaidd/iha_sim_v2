# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t6_acik/aruco_log

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (396.90, -436.55, 1.62); EKF origin 47.3979717, 8.5461696, 1.67 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t6_acik/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 3107 işlenen, 28 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 23 | 21 | 91.3 % |
| 35–40 | 100 | 5 | 4 | 80.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.40, %95 2.71, en çok 2.78 (n=25)
- PnP: medyan 2.60, %95 3.01, en çok 3.10 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.37, %95 1.91, en çok 2.04 (n=25)
- PnP GERÇEK pozla: medyan 0.87, %95 1.43, en çok 1.54 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.14, %95 23.29, en çok 23.78 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.07, en çok 0.07 (n=25) m
- düşey (D): medyan 1.85, %95 1.89, en çok 1.89 (n=25) m
- |roll|: medyan 1.25, %95 1.30, en çok 1.31 (n=25)°
- |pitch|: medyan 0.33, %95 0.40, en çok 0.40 (n=25)°
- |yaw|: medyan 0.08, %95 0.29, en çok 0.31 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 2.71 | 4.09 | 0.66 |
| 73 | 25 | 2.45 | 3.46 | 0.71 |
| 146 | 25 | 2.45 | 3.46 | 0.71 |
| 218 | 25 | 2.45 | 3.46 | 0.71 |
| 290 | 25 | 2.45 | 3.46 | 0.71 |

- Son rapor hatası: **2.45 m** (σ95 3.46 m, 25 gözlem); raporların %100'inde hata ≤ σ95
