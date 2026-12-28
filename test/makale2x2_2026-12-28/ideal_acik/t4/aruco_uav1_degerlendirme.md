# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t4/aruco_log_uav1

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (196.86, 615.07, 0.16); EKF origin 47.3997693, 8.5335785, 0.21 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2878 işlenen, 1725 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.05 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1685 | 0 | 0.0 % |
| 25–30 | 24 | 8 | 0 | 0.0 % |
| 30–35 | 22 | 7 | 2 | 28.6 % |
| 35–40 | 21 | 5 | 3 | 60.0 % |
| 40–50 | 20 | 5 | 5 | 100.0 % |
| 50–80 | 18 | 10 | 10 | 100.0 % |
| 80–1e+09 | 16 | 5 | 5 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.71, %95 2.25, en çok 2.84 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.30, %95 0.43, en çok 0.46 (n=25)
- PnP GERÇEK pozla: medyan 0.93, %95 2.78, en çok 3.48 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.21, %95 2.38, en çok 2.42 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.05, %95 0.07, en çok 0.07 (n=25) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.03 (n=25) m
- |roll|: medyan 0.38, %95 0.39, en çok 0.39 (n=25)°
- |pitch|: medyan 0.17, %95 0.19, en çok 0.19 (n=25)°
- |yaw|: medyan 0.56, %95 0.57, en çok 0.57 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 1.03 | 2.78 | 0.37 |
| 60 | 25 | 0.94 | 1.20 | 0.78 |
| 120 | 25 | 0.94 | 1.20 | 0.78 |
| 180 | 25 | 0.94 | 1.20 | 0.78 |
| 239 | 25 | 0.94 | 1.20 | 0.78 |

- Son rapor hatası: **0.94 m** (σ95 1.20 m, 25 gözlem); raporların %99'inde hata ≤ σ95
