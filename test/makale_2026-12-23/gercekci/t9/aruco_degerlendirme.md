# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t9/aruco_log

- Gerçek hedef: ENU (-314.7316, 314.7322) → (47.4008019, 8.5419943); geolocator NED (314.51, -313.75, 1.92); EKF origin 47.3979734, 8.5461630, 1.97 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t9/senaryo.json (yaw 49.9°); gz→NED dönüşümü wgs84
- Kare: 2963 işlenen, 28 beklenen (marker tam görüntüde), 28 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.08 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 28 | 28 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.59, %95 3.04, en çok 3.17 (n=28)
- PnP: medyan 1.81, %95 3.57, en çok 4.17 (n=28)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.20, %95 1.74, en çok 1.78 (n=28)
- PnP GERÇEK pozla: medyan 2.24, %95 2.73, en çok 3.12 (n=28)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 24.56, %95 24.76, en çok 24.83 (n=28)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.08, %95 0.10, en çok 0.10 (n=28) m
- düşey (D): medyan 1.58, %95 1.62, en çok 1.63 (n=28) m
- |roll|: medyan 0.05, %95 0.05, en çok 0.06 (n=28)°
- |pitch|: medyan 0.24, %95 0.26, en çok 0.27 (n=28)°
- |yaw|: medyan 3.64, %95 3.65, en çok 3.65 (n=28)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 3.13 | 5.05 | 0.62 |
| 68 | 28 | 1.42 | 3.80 | 0.37 |
| 136 | 28 | 1.42 | 3.80 | 0.37 |
| 204 | 28 | 1.42 | 3.80 | 0.37 |
| 271 | 28 | 1.42 | 3.80 | 0.37 |

- Son rapor hatası: **1.42 m** (σ95 3.80 m, 28 gözlem); raporların %100'inde hata ≤ σ95
