# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t13/aruco_log

- Gerçek hedef: ENU (-405.5922, 340.8206) → (47.4010365, 8.5407906); geolocator NED (340.66, -404.59, -1.69); EKF origin 47.3979729, 8.5461662, -1.64 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t13/senaryo.json (yaw -113.7°); gz→NED dönüşümü wgs84
- Kare: 2647 işlenen, 32 beklenen (marker tam görüntüde), 32 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 32 | 32 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.83, %95 0.90, en çok 0.90 (n=32)
- PnP: medyan 0.46, %95 0.82, en çok 1.02 (n=32)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.72, %95 1.93, en çok 1.98 (n=32)
- PnP GERÇEK pozla: medyan 2.05, %95 2.56, en çok 2.64 (n=32)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 24.19, %95 24.49, en çok 24.55 (n=32)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.13, en çok 0.13 (n=32) m
- düşey (D): medyan 1.72, %95 1.77, en çok 1.77 (n=32) m
- |roll|: medyan 0.56, %95 0.57, en çok 0.57 (n=32)°
- |pitch|: medyan 0.41, %95 0.43, en çok 0.47 (n=32)°
- |yaw|: medyan 0.22, %95 0.26, en çok 0.27 (n=32)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 0.89 | 4.67 | 0.19 |
| 78 | 32 | 0.84 | 3.71 | 0.23 |
| 155 | 32 | 0.84 | 3.71 | 0.23 |
| 232 | 32 | 0.84 | 3.71 | 0.23 |
| 309 | 32 | 0.84 | 3.71 | 0.23 |

- Son rapor hatası: **0.84 m** (σ95 3.71 m, 32 gözlem); raporların %100'inde hata ≤ σ95
