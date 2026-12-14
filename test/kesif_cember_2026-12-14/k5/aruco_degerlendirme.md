# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k5/aruco_log

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (356.15, -434.88, -0.04); EKF origin 47.3979709, 8.5461637, 0.01 m; senaryo /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 529 işlenen, 1 beklenen (marker tam görüntüde), 1 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +nan ms (medyan fark nan m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 100 | 1 | 1 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.32, %95 2.32, en çok 2.32 (n=1)
- PnP: medyan 2.02, %95 2.02, en çok 2.02 (n=1)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.06, en çok 0.06 (n=1)
- PnP GERÇEK pozla: medyan 3.61, %95 3.61, en çok 3.61 (n=1)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.99, %95 0.99, en çok 0.99 (n=1)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.10, %95 0.10, en çok 0.10 (n=1) m
- düşey (D): medyan 0.04, %95 0.04, en çok 0.04 (n=1) m
- |roll|: medyan 0.33, %95 0.33, en çok 0.33 (n=1)°
- |pitch|: medyan 0.06, %95 0.06, en çok 0.06 (n=1)°
- |yaw|: medyan 1.06, %95 1.06, en çok 1.06 (n=1)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 2.32 | 6.04 | 0.38 |
| 60 | 1 | 2.32 | 6.04 | 0.38 |
| 120 | 1 | 2.32 | 6.04 | 0.38 |
| 180 | 1 | 2.32 | 6.04 | 0.38 |
| 239 | 1 | 2.32 | 6.04 | 0.38 |

- Son rapor hatası: **2.32 m** (σ95 6.04 m, 1 gözlem); raporların %100'inde hata ≤ σ95
