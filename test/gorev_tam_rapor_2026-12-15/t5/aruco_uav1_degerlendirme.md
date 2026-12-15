# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t5/aruco_log_uav1

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (156.20, 512.30, 0.11); EKF origin 47.3997692, 8.5335789, 0.16 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3685 işlenen, 2560 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2517 | 0 | 0.0 % |
| 25–30 | 24 | 10 | 0 | 0.0 % |
| 30–35 | 23 | 8 | 1 | 12.5 % |
| 35–40 | 21 | 5 | 2 | 40.0 % |
| 40–50 | 20 | 8 | 8 | 100.0 % |
| 50–80 | 18 | 9 | 9 | 100.0 % |
| 80–1e+09 | 16 | 3 | 3 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.20, %95 0.25, en çok 0.27 (n=23)
- PnP: medyan 0.95, %95 3.87, en çok 6.83 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.22, %95 0.29, en çok 0.30 (n=23)
- PnP GERÇEK pozla: medyan 1.23, %95 4.61, en çok 7.44 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.15, %95 2.90, en çok 3.30 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.06, en çok 0.06 (n=23) m
- düşey (D): medyan 0.02, %95 0.04, en çok 0.04 (n=23) m
- |roll|: medyan 0.16, %95 0.17, en çok 0.17 (n=23)°
- |pitch|: medyan 0.04, %95 0.05, en çok 0.06 (n=23)°
- |yaw|: medyan 0.04, %95 0.05, en çok 0.05 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.20 | 8.99 | 0.02 |
| 53 | 23 | 0.18 | 2.15 | 0.08 |
| 105 | 23 | 0.18 | 2.15 | 0.08 |
| 157 | 23 | 0.18 | 2.15 | 0.08 |
| 209 | 23 | 0.18 | 2.15 | 0.08 |

- Son rapor hatası: **0.18 m** (σ95 2.15 m, 23 gözlem); raporların %100'inde hata ≤ σ95
