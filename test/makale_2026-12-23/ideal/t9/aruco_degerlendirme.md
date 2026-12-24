# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t9/aruco_log

- Gerçek hedef: ENU (-314.7316, 314.7322) → (47.4008019, 8.5419943); geolocator NED (314.81, -313.79, -0.11); EKF origin 47.3979708, 8.5461635, -0.06 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t9/senaryo.json (yaw 49.9°); gz→NED dönüşümü wgs84
- Kare: 2825 işlenen, 27 beklenen (marker tam görüntüde), 26 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 16 | 16 | 100.0 % |
| 35–40 | 100 | 11 | 10 | 90.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.59, %95 1.16, en çok 1.21 (n=26)
- PnP: medyan 0.60, %95 0.96, en çok 1.03 (n=26)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.09, %95 0.15, en çok 0.15 (n=26)
- PnP GERÇEK pozla: medyan 0.90, %95 1.39, en çok 1.45 (n=26)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.18, %95 1.74, en çok 1.85 (n=26)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.04, en çok 0.04 (n=26) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.02 (n=26) m
- |roll|: medyan 0.35, %95 0.36, en çok 0.36 (n=26)°
- |pitch|: medyan 0.21, %95 0.23, en çok 0.24 (n=26)°
- |yaw|: medyan 1.40, %95 1.44, en çok 1.44 (n=26)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 0.44 | 2.44 | 0.18 |
| 72 | 26 | 0.59 | 1.80 | 0.33 |
| 143 | 26 | 0.59 | 1.80 | 0.33 |
| 214 | 26 | 0.59 | 1.80 | 0.33 |
| 284 | 26 | 0.59 | 1.80 | 0.33 |

- Son rapor hatası: **0.59 m** (σ95 1.80 m, 26 gözlem); raporların %100'inde hata ≤ σ95
