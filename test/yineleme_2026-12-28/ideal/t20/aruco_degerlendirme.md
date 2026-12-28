# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t20/aruco_log

- Gerçek hedef: ENU (-444.5552, 324.7025) → (47.4008915, 8.5402744); geolocator NED (324.78, -443.26, -0.07); EKF origin 47.3979708, 8.5461638, -0.02 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t20/senaryo.json (yaw -84.1°); gz→NED dönüşümü wgs84
- Kare: 3420 işlenen, 25 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 13 | 13 | 100.0 % |
| 35–40 | 100 | 12 | 12 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.50, %95 0.55, en çok 0.57 (n=25)
- PnP: medyan 0.42, %95 0.80, en çok 0.83 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.07, %95 0.13, en çok 0.14 (n=25)
- PnP GERÇEK pozla: medyan 0.49, %95 0.93, en çok 1.03 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.16, %95 2.18, en çok 2.25 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.04, en çok 0.04 (n=25) m
- düşey (D): medyan 0.04, %95 0.07, en çok 0.08 (n=25) m
- |roll|: medyan 0.13, %95 0.15, en çok 0.15 (n=25)°
- |pitch|: medyan 0.22, %95 0.23, en çok 0.23 (n=25)°
- |yaw|: medyan 0.11, %95 0.13, en çok 0.13 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 0.53 | 2.59 | 0.20 |
| 79 | 25 | 0.49 | 1.67 | 0.29 |
| 158 | 25 | 0.49 | 1.67 | 0.29 |
| 236 | 25 | 0.49 | 1.67 | 0.29 |
| 314 | 25 | 0.49 | 1.67 | 0.29 |

- Son rapor hatası: **0.49 m** (σ95 1.67 m, 25 gözlem); raporların %100'inde hata ≤ σ95
