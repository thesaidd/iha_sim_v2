# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t5_kapali/aruco_log_uav1

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (156.17, 512.67, 2.62); EKF origin 47.3997694, 8.5335740, 2.67 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t5_kapali/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 3135 işlenen, 1796 beklenen (marker tam görüntüde), 20 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1745 | 0 | 0.0 % |
| 25–30 | 22 | 9 | 0 | 0.0 % |
| 30–35 | 20 | 8 | 0 | 0.0 % |
| 35–40 | 19 | 6 | 0 | 0.0 % |
| 40–50 | 18 | 8 | 1 | 12.5 % |
| 50–80 | 16 | 11 | 11 | 100.0 % |
| 80–1e+09 | 14 | 9 | 8 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.52, %95 0.82, en çok 0.86 (n=20)
- PnP: medyan 0.84, %95 1.57, en çok 1.95 (n=20)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 6.55, %95 8.56, en çok 8.87 (n=20)
- PnP GERÇEK pozla: medyan 0.79, %95 1.79, en çok 2.22 (n=20)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.38, %95 20.19, en çok 20.26 (n=20)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.09, en çok 0.09 (n=20) m
- düşey (D): medyan 2.45, %95 2.47, en çok 2.47 (n=20) m
- |roll|: medyan 0.61, %95 0.64, en çok 0.65 (n=20)°
- |pitch|: medyan 0.48, %95 0.50, en çok 0.50 (n=20)°
- |yaw|: medyan 1.03, %95 1.04, en çok 1.05 (n=20)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.86 | 10.58 | 0.08 |
| 52 | 20 | 0.51 | 6.27 | 0.08 |
| 103 | 20 | 0.51 | 6.27 | 0.08 |
| 154 | 20 | 0.51 | 6.27 | 0.08 |
| 205 | 20 | 0.51 | 6.27 | 0.08 |

- Son rapor hatası: **0.51 m** (σ95 6.27 m, 20 gözlem); raporların %100'inde hata ≤ σ95
