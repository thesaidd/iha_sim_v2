# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t18/aruco_log

- Gerçek hedef: ENU (-395.5032, 338.5859) → (47.4010164, 8.5409243); geolocator NED (338.63, -394.33, -0.02); EKF origin 47.3979711, 8.5461636, 0.03 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/ideal/t18/senaryo.json (yaw 120.4°); gz→NED dönüşümü wgs84
- Kare: 2807 işlenen, 28 beklenen (marker tam görüntüde), 28 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 13 | 13 | 100.0 % |
| 35–40 | 100 | 15 | 15 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.15, %95 1.95, en çok 2.04 (n=28)
- PnP: medyan 1.02, %95 1.88, en çok 1.98 (n=28)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.10, en çok 0.11 (n=28)
- PnP GERÇEK pozla: medyan 0.86, %95 1.23, en çok 1.40 (n=28)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.07, %95 1.73, en çok 1.78 (n=28)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.06 (n=28) m
- düşey (D): medyan 0.03, %95 0.04, en çok 0.04 (n=28) m
- |roll|: medyan 0.47, %95 0.48, en çok 0.48 (n=28)°
- |pitch|: medyan 0.04, %95 0.08, en çok 0.08 (n=28)°
- |yaw|: medyan 2.13, %95 2.20, en çok 2.21 (n=28)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 1.05 | 2.29 | 0.46 |
| 83 | 28 | 1.20 | 1.76 | 0.68 |
| 165 | 28 | 1.20 | 1.76 | 0.68 |
| 247 | 28 | 1.20 | 1.76 | 0.68 |
| 328 | 28 | 1.20 | 1.76 | 0.68 |

- Son rapor hatası: **1.20 m** (σ95 1.76 m, 28 gözlem); raporların %100'inde hata ≤ σ95
