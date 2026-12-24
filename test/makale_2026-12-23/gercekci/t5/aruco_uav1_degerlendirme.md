# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t5/aruco_log_uav1

- Gerçek hedef: ENU (-436.157, 356.0804) → (47.4011737, 8.5403857); geolocator NED (156.08, 512.39, 0.84); EKF origin 47.3997702, 8.5335777, 0.89 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t5/senaryo.json (yaw -73.7°); gz→NED dönüşümü wgs84
- Kare: 2785 işlenen, 1449 beklenen (marker tam görüntüde), 22 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -10 ms (medyan fark 0.14 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1399 | 0 | 0.0 % |
| 25–30 | 23 | 9 | 0 | 0.0 % |
| 30–35 | 21 | 5 | 0 | 0.0 % |
| 35–40 | 20 | 7 | 0 | 0.0 % |
| 40–50 | 18 | 8 | 1 | 12.5 % |
| 50–80 | 16 | 12 | 12 | 100.0 % |
| 80–1e+09 | 14 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.57, %95 1.20, en çok 1.32 (n=22)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 2.67, %95 3.61, en çok 3.88 (n=22)
- PnP GERÇEK pozla: medyan 0.75, %95 1.51, en çok 1.70 (n=22)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 20.23, %95 20.62, en çok 21.19 (n=22)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.20, %95 0.22, en çok 0.22 (n=22) m
- düşey (D): medyan 0.59, %95 0.63, en çok 0.63 (n=22) m
- |roll|: medyan 0.59, %95 0.61, en çok 0.61 (n=22)°
- |pitch|: medyan 0.61, %95 0.64, en çok 0.64 (n=22)°
- |yaw|: medyan 0.27, %95 0.31, en çok 0.31 (n=22)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.14 | 5.05 | 0.23 |
| 51 | 22 | 0.59 | 4.35 | 0.14 |
| 102 | 22 | 0.59 | 4.35 | 0.14 |
| 153 | 22 | 0.59 | 4.35 | 0.14 |
| 203 | 22 | 0.59 | 4.35 | 0.14 |

- Son rapor hatası: **0.59 m** (σ95 4.35 m, 22 gözlem); raporların %100'inde hata ≤ σ95
