# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t2/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (447.95, -389.90, -0.06); EKF origin 47.3979710, 8.5461637, -0.01 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3186 işlenen, 32 beklenen (marker tam görüntüde), 29 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 156 | 3 | 0 | 0.0 % |
| 30–35 | 100 | 4 | 4 | 100.0 % |
| 35–40 | 100 | 25 | 25 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.59, %95 0.64, en çok 0.67 (n=29)
- PnP: medyan 0.64, %95 0.85, en çok 0.91 (n=29)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.10, en çok 0.12 (n=29)
- PnP GERÇEK pozla: medyan 0.48, %95 0.90, en çok 0.99 (n=29)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.00, %95 1.72, en çok 1.93 (n=29)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.04, en çok 0.04 (n=29) m
- düşey (D): medyan 0.03, %95 0.03, en çok 0.04 (n=29) m
- |roll|: medyan 0.06, %95 0.08, en çok 0.09 (n=29)°
- |pitch|: medyan 0.31, %95 0.34, en çok 0.34 (n=29)°
- |yaw|: medyan 0.21, %95 0.28, en çok 0.28 (n=29)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.50 | 3.94 | 0.13 |
| 69 | 29 | 0.59 | 1.66 | 0.35 |
| 138 | 29 | 0.59 | 1.66 | 0.35 |
| 206 | 29 | 0.59 | 1.66 | 0.35 |
| 274 | 29 | 0.59 | 1.66 | 0.35 |

- Son rapor hatası: **0.59 m** (σ95 1.66 m, 29 gözlem); raporların %100'inde hata ≤ σ95
