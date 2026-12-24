# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t5_acik/aruco_log_uav1

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (155.97, 512.16, -2.02); EKF origin 47.3997712, 8.5335807, -1.97 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t5_acik/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3309 işlenen, 1789 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +40 ms (medyan fark 0.41 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1737 | 0 | 0.0 % |
| 25–30 | 22 | 11 | 0 | 0.0 % |
| 30–35 | 20 | 9 | 0 | 0.0 % |
| 35–40 | 19 | 5 | 0 | 0.0 % |
| 40–50 | 18 | 6 | 2 | 33.3 % |
| 50–80 | 16 | 13 | 13 | 100.0 % |
| 80–1e+09 | 13 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.51, %95 2.18, en çok 2.98 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 4.01, %95 4.44, en çok 4.51 (n=23)
- PnP GERÇEK pozla: medyan 0.91, %95 1.68, en çok 2.67 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.64, %95 20.71, en çok 21.24 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.69, %95 0.71, en çok 0.71 (n=23) m
- düşey (D): medyan 1.89, %95 1.92, en çok 1.92 (n=23) m
- |roll|: medyan 0.46, %95 0.47, en çok 0.47 (n=23)°
- |pitch|: medyan 0.24, %95 0.31, en çok 0.31 (n=23)°
- |yaw|: medyan 0.17, %95 0.22, en çok 0.23 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 2.14 | 5.22 | 0.41 |
| 51 | 23 | 1.50 | 4.42 | 0.34 |
| 102 | 23 | 1.50 | 4.42 | 0.34 |
| 153 | 23 | 1.50 | 4.42 | 0.34 |
| 203 | 23 | 1.50 | 4.42 | 0.34 |

- Son rapor hatası: **1.50 m** (σ95 4.42 m, 23 gözlem); raporların %100'inde hata ≤ σ95
