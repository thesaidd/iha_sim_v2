# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t9/aruco_log_uav1

- Gerçek hedef: ENU (-314.7316, 314.7322) → (47.4008019, 8.5419943); geolocator NED (114.98, 633.32, 1.50); EKF origin 47.3997681, 8.5335797, 1.55 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t9/senaryo.json (yaw 49.9°); gz→NED dönüşümü wgs84
- Kare: 2655 işlenen, 1719 beklenen (marker tam görüntüde), 16 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -20 ms (medyan fark 0.22 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1673 | 0 | 0.0 % |
| 25–30 | 22 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 7 | 0 | 0.0 % |
| 35–40 | 19 | 4 | 0 | 0.0 % |
| 40–50 | 18 | 8 | 1 | 12.5 % |
| 50–80 | 16 | 10 | 10 | 100.0 % |
| 80–1e+09 | 13 | 6 | 5 | 83.3 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.82, %95 1.24, en çok 1.32 (n=16)
- PnP: medyan 0.55, %95 1.14, en çok 1.30 (n=16)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 4.34, %95 5.32, en çok 5.50 (n=16)
- PnP GERÇEK pozla: medyan 0.95, %95 1.65, en çok 1.91 (n=16)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.46, %95 21.01, en çok 21.21 (n=16)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.31, %95 0.32, en çok 0.33 (n=16) m
- düşey (D): medyan 1.53, %95 1.55, en çok 1.56 (n=16) m
- |roll|: medyan 0.10, %95 0.11, en çok 0.11 (n=16)°
- |pitch|: medyan 0.13, %95 0.13, en çok 0.13 (n=16)°
- |yaw|: medyan 0.15, %95 0.16, en çok 0.16 (n=16)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 1.13 | 7.41 | 0.15 |
| 59 | 16 | 0.70 | 6.27 | 0.11 |
| 117 | 16 | 0.70 | 6.27 | 0.11 |
| 175 | 16 | 0.70 | 6.27 | 0.11 |
| 233 | 16 | 0.70 | 6.27 | 0.11 |

- Son rapor hatası: **0.70 m** (σ95 6.27 m, 16 gözlem); raporların %100'inde hata ≤ σ95
