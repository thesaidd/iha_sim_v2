# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t5/aruco_log_uav1

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (156.21, 512.32, 0.17); EKF origin 47.3997691, 8.5335787, 0.22 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_kapali/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3238 işlenen, 1721 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1672 | 0 | 0.0 % |
| 25–30 | 25 | 11 | 0 | 0.0 % |
| 30–35 | 23 | 6 | 0 | 0.0 % |
| 35–40 | 22 | 7 | 1 | 14.3 % |
| 40–50 | 21 | 8 | 8 | 100.0 % |
| 50–80 | 19 | 12 | 12 | 100.0 % |
| 80–1e+09 | 17 | 5 | 4 | 80.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.56, %95 0.73, en çok 0.76 (n=25)
- PnP: medyan 0.99, %95 1.62, en çok 1.73 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.33, %95 0.42, en çok 0.43 (n=25)
- PnP GERÇEK pozla: medyan 1.23, %95 2.03, en çok 2.12 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.21, %95 2.77, en çok 2.82 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.07, en çok 0.07 (n=25) m
- düşey (D): medyan 0.03, %95 0.04, en çok 0.04 (n=25) m
- |roll|: medyan 0.22, %95 0.23, en çok 0.23 (n=25)°
- |pitch|: medyan 0.06, %95 0.06, en çok 0.06 (n=25)°
- |yaw|: medyan 0.36, %95 0.36, en çok 0.36 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 8 | 0.68 | 3.20 | 0.21 |
| 58 | 25 | 0.53 | 1.95 | 0.27 |
| 116 | 25 | 0.53 | 1.95 | 0.27 |
| 173 | 25 | 0.53 | 1.95 | 0.27 |
| 230 | 25 | 0.53 | 1.95 | 0.27 |

- Son rapor hatası: **0.53 m** (σ95 1.95 m, 25 gözlem); raporların %100'inde hata ≤ σ95
