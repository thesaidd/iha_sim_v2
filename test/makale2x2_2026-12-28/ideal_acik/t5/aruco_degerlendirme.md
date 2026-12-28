# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t5/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.10, -434.88, -0.04); EKF origin 47.3979713, 8.5461637, 0.01 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3331 işlenen, 32 beklenen (marker tam görüntüde), 31 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.02 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 17 | 17 | 100.0 % |
| 35–40 | 100 | 15 | 14 | 93.3 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.67, %95 1.01, en çok 1.07 (n=31)
- PnP: medyan 0.71, %95 1.04, en çok 1.09 (n=31)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.10, en çok 0.11 (n=31)
- PnP GERÇEK pozla: medyan 0.70, %95 1.09, en çok 1.10 (n=31)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.12, %95 1.63, en çok 1.74 (n=31)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.02, %95 0.04, en çok 0.04 (n=31) m
- düşey (D): medyan 0.04, %95 0.05, en çok 0.06 (n=31) m
- |roll|: medyan 0.15, %95 0.16, en çok 0.16 (n=31)°
- |pitch|: medyan 0.08, %95 0.09, en çok 0.10 (n=31)°
- |yaw|: medyan 1.63, %95 1.69, en çok 1.69 (n=31)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 0.89 | 4.33 | 0.21 |
| 88 | 31 | 0.53 | 3.51 | 0.15 |
| 175 | 31 | 0.53 | 3.51 | 0.15 |
| 262 | 31 | 0.53 | 3.51 | 0.15 |
| 349 | 31 | 0.53 | 3.51 | 0.15 |

- Son rapor hatası: **0.53 m** (σ95 3.51 m, 31 gözlem); raporların %100'inde hata ≤ σ95
