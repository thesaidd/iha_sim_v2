# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t13/aruco_log

- Gerçek hedef: ENU (-405.5922, 340.8206) → (47.4010365, 8.5407906); geolocator NED (340.91, -404.40, 0.01); EKF origin 47.3979707, 8.5461637, 0.06 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t13/senaryo.json (yaw -113.7°); gz→NED dönüşümü wgs84
- Kare: 3022 işlenen, 29 beklenen (marker tam görüntüde), 29 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 23 | 23 | 100.0 % |
| 35–40 | 100 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.12, %95 1.79, en çok 1.87 (n=29)
- PnP: medyan 1.02, %95 1.74, en çok 1.79 (n=29)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.04, %95 0.08, en çok 0.08 (n=29)
- PnP GERÇEK pozla: medyan 0.74, %95 1.06, en çok 1.16 (n=29)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.98, %95 1.55, en çok 1.64 (n=29)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.06, en çok 0.06 (n=29) m
- düşey (D): medyan 0.02, %95 0.02, en çok 0.03 (n=29) m
- |roll|: medyan 0.40, %95 0.40, en çok 0.40 (n=29)°
- |pitch|: medyan 0.10, %95 0.12, en çok 0.12 (n=29)°
- |yaw|: medyan 2.24, %95 2.27, en çok 2.28 (n=29)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 1.17 | 2.75 | 0.42 |
| 81 | 29 | 1.11 | 1.76 | 0.63 |
| 161 | 29 | 1.11 | 1.76 | 0.63 |
| 241 | 29 | 1.11 | 1.76 | 0.63 |
| 320 | 29 | 1.11 | 1.76 | 0.63 |

- Son rapor hatası: **1.11 m** (σ95 1.76 m, 29 gözlem); raporların %100'inde hata ≤ σ95
