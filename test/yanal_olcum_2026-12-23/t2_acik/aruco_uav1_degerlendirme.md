# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t2_acik/aruco_log_uav1

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (247.05, 556.73, 0.46); EKF origin 47.3997778, 8.5335859, 0.51 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t2_acik/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3261 işlenen, 733 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +80 ms (medyan fark 0.39 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 23 | 673 | 0 | 0.0 % |
| 25–30 | 22 | 12 | 0 | 0.0 % |
| 30–35 | 20 | 10 | 0 | 0.0 % |
| 35–40 | 18 | 7 | 0 | 0.0 % |
| 40–50 | 17 | 8 | 2 | 25.0 % |
| 50–80 | 15 | 14 | 12 | 85.7 % |
| 80–1e+09 | 12 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 2.09, %95 3.55, en çok 3.97 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 2.00, %95 3.15, en çok 3.39 (n=23)
- PnP GERÇEK pozla: medyan 0.83, %95 2.52, en çok 3.03 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.56, %95 21.63, en çok 21.71 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.08, %95 1.10, en çok 1.10 (n=23) m
- düşey (D): medyan 1.10, %95 1.12, en çok 1.12 (n=23) m
- |roll|: medyan 0.15, %95 0.16, en çok 0.16 (n=23)°
- |pitch|: medyan 0.23, %95 0.25, en çok 0.25 (n=23)°
- |yaw|: medyan 0.87, %95 0.90, en çok 0.90 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 3.97 | 6.25 | 0.63 |
| 51 | 23 | 2.12 | 4.39 | 0.48 |
| 102 | 23 | 2.12 | 4.39 | 0.48 |
| 152 | 23 | 2.12 | 4.39 | 0.48 |
| 202 | 23 | 2.12 | 4.39 | 0.48 |

- Son rapor hatası: **2.12 m** (σ95 4.39 m, 23 gözlem); raporların %100'inde hata ≤ σ95
