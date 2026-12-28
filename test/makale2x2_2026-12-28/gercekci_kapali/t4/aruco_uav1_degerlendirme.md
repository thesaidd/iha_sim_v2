# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t4/aruco_log_uav1

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (197.13, 615.27, 3.99); EKF origin 47.3997669, 8.5335758, 4.04 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2818 işlenen, 1819 beklenen (marker tam görüntüde), 16 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -30 ms (medyan fark 0.31 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1779 | 0 | 0.0 % |
| 25–30 | 22 | 7 | 0 | 0.0 % |
| 30–35 | 21 | 6 | 0 | 0.0 % |
| 35–40 | 20 | 4 | 0 | 0.0 % |
| 40–50 | 19 | 7 | 0 | 0.0 % |
| 50–80 | 16 | 10 | 10 | 100.0 % |
| 80–1e+09 | 14 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.71, %95 4.96, en çok 5.06 (n=16)
- PnP: medyan 0.46, %95 0.56, en çok 0.57 (n=16)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 8.64, %95 11.07, en çok 11.23 (n=16)
- PnP GERÇEK pozla: medyan 0.57, %95 1.23, en çok 1.24 (n=16)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.04, %95 20.62, en çok 20.91 (n=16)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.48, %95 0.49, en çok 0.49 (n=16) m
- düşey (D): medyan 2.95, %95 2.97, en çok 2.97 (n=16) m
- |roll|: medyan 0.18, %95 0.18, en çok 0.19 (n=16)°
- |pitch|: medyan 0.42, %95 0.43, en çok 0.43 (n=16)°
- |yaw|: medyan 0.59, %95 0.60, en çok 0.60 (n=16)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 4.86 | 7.05 | 0.69 |
| 57 | 16 | 3.45 | 5.68 | 0.61 |
| 113 | 16 | 3.45 | 5.68 | 0.61 |
| 169 | 16 | 3.45 | 5.68 | 0.61 |
| 224 | 16 | 3.45 | 5.68 | 0.61 |

- Son rapor hatası: **3.45 m** (σ95 5.68 m, 16 gözlem); raporların %100'inde hata ≤ σ95
