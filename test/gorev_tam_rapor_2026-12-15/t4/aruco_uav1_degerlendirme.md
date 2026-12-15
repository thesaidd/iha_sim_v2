# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t4/aruco_log_uav1

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (196.85, 615.04, 0.20); EKF origin 47.3997694, 8.5335789, 0.25 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 3506 işlenen, 2179 beklenen (marker tam görüntüde), 24 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2140 | 0 | 0.0 % |
| 25–30 | 24 | 9 | 0 | 0.0 % |
| 30–35 | 22 | 6 | 1 | 16.7 % |
| 35–40 | 21 | 3 | 2 | 66.7 % |
| 40–50 | 20 | 5 | 5 | 100.0 % |
| 50–80 | 18 | 11 | 11 | 100.0 % |
| 80–1e+09 | 17 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.05, %95 1.67, en çok 1.85 (n=24)
- PnP: medyan 0.96, %95 2.86, en çok 3.69 (n=24)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.39, %95 0.52, en çok 0.53 (n=24)
- PnP GERÇEK pozla: medyan 0.99, %95 3.42, en çok 4.48 (n=24)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.19, %95 2.51, en çok 2.63 (n=24)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.05, en çok 0.06 (n=24) m
- düşey (D): medyan 0.04, %95 0.05, en çok 0.06 (n=24) m
- |roll|: medyan 0.19, %95 0.19, en çok 0.19 (n=24)°
- |pitch|: medyan 0.31, %95 0.32, en çok 0.32 (n=24)°
- |yaw|: medyan 0.90, %95 0.92, en çok 0.93 (n=24)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 1.77 | 5.93 | 0.30 |
| 55 | 24 | 0.97 | 1.88 | 0.51 |
| 110 | 24 | 0.97 | 1.88 | 0.51 |
| 165 | 24 | 0.97 | 1.88 | 0.51 |
| 219 | 24 | 0.97 | 1.88 | 0.51 |

- Son rapor hatası: **0.97 m** (σ95 1.88 m, 24 gözlem); raporların %100'inde hata ≤ σ95
