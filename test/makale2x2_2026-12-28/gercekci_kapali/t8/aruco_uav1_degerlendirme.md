# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t8/aruco_log_uav1

- Gerçek hedef: ENU (-371.706, 403.9104) → (47.4016039, 8.5412395); geolocator NED (202.72, 575.86, -1.09); EKF origin 47.3997811, 8.5335882, -1.04 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t8/senaryo.json (yaw 45.5°); gz→NED dönüşümü wgs84
- Kare: 2482 işlenen, 1575 beklenen (marker tam görüntüde), 13 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +80 ms (medyan fark 0.56 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1533 | 0 | 0.0 % |
| 25–30 | 21 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 18 | 5 | 0 | 0.0 % |
| 40–50 | 17 | 6 | 1 | 16.7 % |
| 50–80 | 14 | 7 | 6 | 85.7 % |
| 80–1e+09 | 13 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.57, %95 1.60, en çok 1.61 (n=13)
- PnP: medyan 1.55, %95 2.41, en çok 2.88 (n=13)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.70, %95 1.86, en çok 1.86 (n=13)
- PnP GERÇEK pozla: medyan 0.53, %95 1.58, en çok 2.18 (n=13)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.82, %95 20.54, en çok 20.75 (n=13)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.20, %95 1.22, en çok 1.22 (n=13) m
- düşey (D): medyan 0.69, %95 0.72, en çok 0.73 (n=13) m
- |roll|: medyan 0.28, %95 0.29, en çok 0.29 (n=13)°
- |pitch|: medyan 0.12, %95 0.13, en çok 0.13 (n=13)°
- |yaw|: medyan 0.54, %95 0.55, en çok 0.55 (n=13)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 1.59 | 10.79 | 0.15 |
| 59 | 13 | 1.55 | 6.02 | 0.26 |
| 118 | 13 | 1.55 | 6.02 | 0.26 |
| 176 | 13 | 1.55 | 6.02 | 0.26 |
| 234 | 13 | 1.55 | 6.02 | 0.26 |

- Son rapor hatası: **1.55 m** (σ95 6.02 m, 13 gözlem); raporların %100'inde hata ≤ σ95
