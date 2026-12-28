# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t14/aruco_log

- Gerçek hedef: ENU (-390.8287, 350.8345) → (47.4011265, 8.5409862); geolocator NED (350.88, -389.68, -0.01); EKF origin 47.3979711, 8.5461637, 0.04 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t14/senaryo.json (yaw -125.3°); gz→NED dönüşümü wgs84
- Kare: 3421 işlenen, 40 beklenen (marker tam görüntüde), 40 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 30 | 30 | 100.0 % |
| 35–40 | 100 | 10 | 10 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.00, %95 1.50, en çok 1.59 (n=40)
- PnP: medyan 0.98, %95 1.52, en çok 1.64 (n=40)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.09, en çok 0.10 (n=40)
- PnP GERÇEK pozla: medyan 0.50, %95 0.79, en çok 1.01 (n=40)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.04, %95 1.61, en çok 1.83 (n=40)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.06 (n=40) m
- düşey (D): medyan 0.03, %95 0.05, en çok 0.05 (n=40) m
- |roll|: medyan 0.29, %95 0.30, en çok 0.30 (n=40)°
- |pitch|: medyan 0.13, %95 0.15, en çok 0.15 (n=40)°
- |yaw|: medyan 2.11, %95 2.15, en çok 2.15 (n=40)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 9 | 0.98 | 2.01 | 0.49 |
| 81 | 40 | 0.90 | 1.65 | 0.55 |
| 161 | 40 | 0.90 | 1.65 | 0.55 |
| 241 | 40 | 0.90 | 1.65 | 0.55 |
| 321 | 40 | 0.90 | 1.65 | 0.55 |

- Son rapor hatası: **0.90 m** (σ95 1.65 m, 40 gözlem); raporların %100'inde hata ≤ σ95
