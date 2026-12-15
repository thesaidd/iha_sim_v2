# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t1/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.03, -388.52, -0.02); EKF origin 47.3979709, 8.5461641, 0.03 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_2026-12-15/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3844 işlenen, 27 beklenen (marker tam görüntüde), 27 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.07 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 26 | 26 | 100.0 % |
| 35–40 | 100 | 1 | 1 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.57, %95 0.64, en çok 0.65 (n=27)
- PnP: medyan 0.55, %95 0.81, en çok 0.85 (n=27)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.12, en çok 0.12 (n=27)
- PnP GERÇEK pozla: medyan 0.36, %95 0.72, en çok 0.76 (n=27)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.13, %95 2.05, en çok 2.10 (n=27)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.07, %95 0.08, en çok 0.08 (n=27) m
- düşey (D): medyan 0.05, %95 0.05, en çok 0.05 (n=27) m
- |roll|: medyan 0.07, %95 0.07, en çok 0.07 (n=27)°
- |pitch|: medyan 0.28, %95 0.29, en çok 0.30 (n=27)°
- |yaw|: medyan 0.34, %95 0.36, en çok 0.36 (n=27)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 0.58 | 2.94 | 0.20 |
| 85 | 27 | 0.57 | 1.65 | 0.34 |
| 170 | 27 | 0.57 | 1.65 | 0.34 |
| 255 | 27 | 0.57 | 1.65 | 0.34 |
| 339 | 27 | 0.57 | 1.65 | 0.34 |

- Son rapor hatası: **0.57 m** (σ95 1.65 m, 27 gözlem); raporların %100'inde hata ≤ σ95
