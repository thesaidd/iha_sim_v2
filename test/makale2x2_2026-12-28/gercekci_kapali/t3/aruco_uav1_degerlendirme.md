# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t3/aruco_log_uav1

- Gerçek hedef: ENU (-373.8096, 315.3893) → (47.4008077, 8.5412117); geolocator NED (115.22, 574.43, -1.81); EKF origin 47.3997718, 8.5335794, -1.76 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t3/senaryo.json (yaw 133.2°); gz→NED dönüşümü wgs84
- Kare: 2920 işlenen, 1871 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +10 ms (medyan fark 0.12 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1821 | 0 | 0.0 % |
| 25–30 | 22 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 8 | 0 | 0.0 % |
| 35–40 | 19 | 4 | 0 | 0.0 % |
| 40–50 | 18 | 5 | 0 | 0.0 % |
| 50–80 | 16 | 13 | 12 | 92.3 % |
| 80–1e+09 | 14 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.57, %95 3.67, en çok 3.84 (n=21)
- PnP: medyan 2.51, %95 3.75, en çok 5.75 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.19, %95 3.74, en çok 3.84 (n=21)
- PnP GERÇEK pozla: medyan 0.69, %95 1.63, en çok 4.57 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.09, %95 20.91, en çok 20.93 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.21, %95 0.22, en çok 0.23 (n=21) m
- düşey (D): medyan 2.22, %95 2.24, en çok 2.25 (n=21) m
- |roll|: medyan 0.36, %95 0.36, en çok 0.36 (n=21)°
- |pitch|: medyan 0.20, %95 0.22, en çok 0.22 (n=21)°
- |yaw|: medyan 3.42, %95 3.43, en çok 3.43 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 3.55 | 7.53 | 0.47 |
| 58 | 21 | 2.49 | 6.00 | 0.42 |
| 116 | 21 | 2.49 | 6.00 | 0.42 |
| 174 | 21 | 2.49 | 6.00 | 0.42 |
| 231 | 21 | 2.49 | 6.00 | 0.42 |

- Son rapor hatası: **2.49 m** (σ95 6.00 m, 21 gözlem); raporların %100'inde hata ≤ σ95
