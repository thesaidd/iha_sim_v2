# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t6/aruco_log_uav1

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (197.02, 511.07, 0.10); EKF origin 47.3997692, 8.5335788, 0.15 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 3558 işlenen, 2323 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 2286 | 0 | 0.0 % |
| 25–30 | 24 | 8 | 0 | 0.0 % |
| 30–35 | 22 | 7 | 0 | 0.0 % |
| 35–40 | 21 | 4 | 3 | 75.0 % |
| 40–50 | 20 | 5 | 5 | 100.0 % |
| 50–80 | 18 | 8 | 8 | 100.0 % |
| 80–1e+09 | 16 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.15, %95 0.24, en çok 0.25 (n=21)
- PnP: medyan 0.95, %95 2.77, en çok 7.35 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.20, %95 0.26, en çok 0.27 (n=21)
- PnP GERÇEK pozla: medyan 1.18, %95 3.42, en çok 8.22 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.38, %95 2.76, en çok 3.46 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.04, en çok 0.04 (n=21) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.02 (n=21) m
- |roll|: medyan 0.05, %95 0.06, en çok 0.07 (n=21)°
- |pitch|: medyan 0.01, %95 0.01, en çok 0.01 (n=21)°
- |yaw|: medyan 0.18, %95 0.19, en çok 0.19 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 0.23 | 3.76 | 0.06 |
| 53 | 21 | 0.16 | 2.05 | 0.08 |
| 105 | 21 | 0.16 | 2.05 | 0.08 |
| 157 | 21 | 0.16 | 2.05 | 0.08 |
| 208 | 21 | 0.16 | 2.05 | 0.08 |

- Son rapor hatası: **0.16 m** (σ95 2.05 m, 21 gözlem); raporların %100'inde hata ≤ σ95
