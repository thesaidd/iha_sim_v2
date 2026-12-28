# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t19/aruco_log_uav1

- Gerçek hedef: ENU (-437.5832, 376.9553) → (47.4013614, 8.5403668); geolocator NED (175.74, 510.03, 3.46); EKF origin 47.3997812, 8.5335902, 3.51 m; senaryo /home/bap/sim/iha_sim_v2/test/yineleme_2026-12-28/gercekci/t19/senaryo.json (yaw -172.6°); gz→NED dönüşümü wgs84
- Kare: 3062 işlenen, 1674 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +80 ms (medyan fark 0.60 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1619 | 0 | 0.0 % |
| 25–30 | 23 | 12 | 0 | 0.0 % |
| 30–35 | 22 | 7 | 0 | 0.0 % |
| 35–40 | 20 | 7 | 0 | 0.0 % |
| 40–50 | 18 | 8 | 4 | 50.0 % |
| 50–80 | 17 | 14 | 14 | 100.0 % |
| 80–1e+09 | 15 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.90, %95 2.64, en çok 6.18 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 8.54, %95 11.15, en çok 11.43 (n=25)
- PnP GERÇEK pozla: medyan 0.85, %95 1.91, en çok 5.66 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.05, %95 20.89, en çok 21.05 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.21, %95 1.23, en çok 1.23 (n=25) m
- düşey (D): medyan 2.65, %95 2.66, en çok 2.66 (n=25) m
- |roll|: medyan 0.03, %95 0.06, en çok 0.07 (n=25)°
- |pitch|: medyan 0.28, %95 0.30, en çok 0.30 (n=25)°
- |yaw|: medyan 0.19, %95 0.26, en çok 0.27 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 3.27 | 5.30 | 0.62 |
| 54 | 25 | 2.06 | 4.47 | 0.46 |
| 107 | 25 | 2.06 | 4.47 | 0.46 |
| 160 | 25 | 2.06 | 4.47 | 0.46 |
| 213 | 25 | 2.06 | 4.47 | 0.46 |

- Son rapor hatası: **2.06 m** (σ95 4.47 m, 25 gözlem); raporların %100'inde hata ≤ σ95
