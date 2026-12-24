# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t9/aruco_log_uav1

- Gerçek hedef: ENU (-314.7316, 314.7322) → (47.4008019, 8.5419943); geolocator NED (114.90, 633.38, 0.14); EKF origin 47.3997688, 8.5335788, 0.19 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t9/senaryo.json (yaw 49.9°); gz→NED dönüşümü wgs84
- Kare: 3008 işlenen, 1913 beklenen (marker tam görüntüde), 23 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1871 | 0 | 0.0 % |
| 25–30 | 25 | 10 | 0 | 0.0 % |
| 30–35 | 23 | 5 | 0 | 0.0 % |
| 35–40 | 22 | 6 | 3 | 50.0 % |
| 40–50 | 21 | 7 | 7 | 100.0 % |
| 50–80 | 19 | 10 | 10 | 100.0 % |
| 80–1e+09 | 17 | 4 | 3 | 75.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.44, %95 2.34, en çok 2.52 (n=23)
- PnP: medyan 0.92, %95 2.15, en çok 3.10 (n=23)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.26, %95 0.33, en çok 0.38 (n=23)
- PnP GERÇEK pozla: medyan 1.28, %95 2.91, en çok 3.97 (n=23)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.92, %95 2.04, en çok 2.11 (n=23)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.05, en çok 0.05 (n=23) m
- düşey (D): medyan 0.04, %95 0.06, en çok 0.06 (n=23) m
- |roll|: medyan 0.21, %95 0.22, en çok 0.22 (n=23)°
- |pitch|: medyan 0.52, %95 0.54, en çok 0.54 (n=23)°
- |yaw|: medyan 0.43, %95 0.46, en çok 0.46 (n=23)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 2.38 | 5.02 | 0.47 |
| 58 | 23 | 1.23 | 2.01 | 0.61 |
| 116 | 23 | 1.23 | 2.01 | 0.61 |
| 174 | 23 | 1.23 | 2.01 | 0.61 |
| 231 | 23 | 1.23 | 2.01 | 0.61 |

- Son rapor hatası: **1.23 m** (σ95 2.01 m, 23 gözlem); raporların %100'inde hata ≤ σ95
