# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t6/aruco_log_uav1

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (198.63, 511.95, -2.59); EKF origin 47.3997548, 8.5335671, -2.54 m; senaryo /home/bap/sim/iha_sim_v2/test/iyilestirme_2026-12-16/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 2841 işlenen, 1549 beklenen (marker tam görüntüde), 20 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -90 ms (medyan fark 0.70 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1506 | 0 | 0.0 % |
| 25–30 | 22 | 8 | 0 | 0.0 % |
| 30–35 | 21 | 5 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 18 | 6 | 3 | 50.0 % |
| 50–80 | 16 | 11 | 11 | 100.0 % |
| 80–1e+09 | 14 | 7 | 6 | 85.7 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.95, %95 5.75, en çok 5.90 (n=20)
- PnP: medyan 1.57, %95 1.70, en çok 1.97 (n=20)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 4.84, %95 5.93, en çok 5.98 (n=20)
- PnP GERÇEK pozla: medyan 0.71, %95 2.56, en çok 3.22 (n=20)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.44, %95 20.52, en çok 20.58 (n=20)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.34, %95 1.37, en çok 1.37 (n=20) m
- düşey (D): medyan 2.99, %95 3.01, en çok 3.01 (n=20) m
- |roll|: medyan 0.33, %95 0.34, en çok 0.34 (n=20)°
- |pitch|: medyan 0.72, %95 0.73, en çok 0.73 (n=20)°
- |yaw|: medyan 1.22, %95 1.25, en çok 1.25 (n=20)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 5.47 | 7.62 | 0.72 |
| 52 | 20 | 3.74 | 5.91 | 0.63 |
| 104 | 20 | 3.74 | 5.91 | 0.63 |
| 155 | 20 | 3.74 | 5.91 | 0.63 |
| 206 | 20 | 3.74 | 5.91 | 0.63 |

- Son rapor hatası: **3.74 m** (σ95 5.91 m, 20 gözlem); raporların %100'inde hata ≤ σ95
