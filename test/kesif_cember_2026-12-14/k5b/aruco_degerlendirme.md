# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k5b/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.14, -434.90, -0.03); EKF origin 47.3979710, 8.5461641, 0.02 m; senaryo /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k5b/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3258 işlenen, 25 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 155 | 4 | 0 | 0.0 % |
| 30–35 | 100 | 17 | 17 | 100.0 % |
| 35–40 | 100 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.02, %95 1.16, en çok 1.17 (n=21)
- PnP: medyan 1.12, %95 1.31, en çok 1.40 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.08, en çok 0.08 (n=21)
- PnP GERÇEK pozla: medyan 0.66, %95 0.80, en çok 0.88 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.96, %95 1.45, en çok 1.46 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.06, en çok 0.06 (n=21) m
- düşey (D): medyan 0.01, %95 0.05, en çok 0.05 (n=21) m
- |roll|: medyan 0.11, %95 0.13, en çok 0.13 (n=21)°
- |pitch|: medyan 0.42, %95 0.45, en çok 0.45 (n=21)°
- |yaw|: medyan 0.58, %95 0.61, en çok 0.61 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.02 | 2.36 | 0.43 |
| 59 | 21 | 1.04 | 1.74 | 0.60 |
| 117 | 21 | 1.04 | 1.74 | 0.60 |
| 175 | 21 | 1.04 | 1.74 | 0.60 |
| 233 | 21 | 1.04 | 1.74 | 0.60 |

- Son rapor hatası: **1.04 m** (σ95 1.74 m, 21 gözlem); raporların %100'inde hata ≤ σ95
