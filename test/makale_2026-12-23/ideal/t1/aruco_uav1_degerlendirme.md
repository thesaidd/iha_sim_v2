# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t1/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (180.10, 558.69, 0.15); EKF origin 47.3997690, 8.5335787, 0.20 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t1/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2909 işlenen, 1610 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1571 | 0 | 0.0 % |
| 25–30 | 24 | 7 | 0 | 0.0 % |
| 30–35 | 23 | 8 | 0 | 0.0 % |
| 35–40 | 21 | 4 | 3 | 75.0 % |
| 40–50 | 20 | 6 | 4 | 66.7 % |
| 50–80 | 18 | 9 | 9 | 100.0 % |
| 80–1e+09 | 17 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.26, %95 2.09, en çok 2.16 (n=21)
- PnP: medyan 1.10, %95 2.62, en çok 3.01 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.27, %95 0.39, en çok 0.41 (n=21)
- PnP GERÇEK pozla: medyan 0.95, %95 3.06, en çok 3.51 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.20, %95 2.45, en çok 2.63 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.05, en çok 0.05 (n=21) m
- düşey (D): medyan 0.03, %95 0.04, en çok 0.04 (n=21) m
- |roll|: medyan 0.11, %95 0.12, en çok 0.12 (n=21)°
- |pitch|: medyan 0.38, %95 0.40, en çok 0.40 (n=21)°
- |yaw|: medyan 1.21, %95 1.25, en çok 1.25 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 2.13 | 5.96 | 0.36 |
| 55 | 21 | 1.18 | 1.93 | 0.61 |
| 109 | 21 | 1.18 | 1.93 | 0.61 |
| 163 | 21 | 1.18 | 1.93 | 0.61 |
| 217 | 21 | 1.18 | 1.93 | 0.61 |

- Son rapor hatası: **1.18 m** (σ95 1.93 m, 21 gözlem); raporların %100'inde hata ≤ σ95
