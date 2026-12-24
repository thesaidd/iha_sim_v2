# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t10/aruco_log

- Gerçek hedef: ENU (-329.9388, 295.1947) → (47.4006261, 8.5417929); geolocator NED (294.70, -328.60, -1.53); EKF origin 47.3979759, 8.5461589, -1.48 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/gercekci/t10/senaryo.json (yaw -151.9°); gz→NED dönüşümü wgs84
- Kare: 3706 işlenen, 21 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 12 | 12 | 100.0 % |
| 35–40 | 101 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.53, %95 0.59, en çok 0.59 (n=21)
- PnP: medyan 0.72, %95 1.09, en çok 1.23 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.13, %95 1.51, en çok 1.53 (n=21)
- PnP GERÇEK pozla: medyan 0.97, %95 1.66, en çok 1.84 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 22.61, %95 23.82, en çok 23.98 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.07, en çok 0.07 (n=21) m
- düşey (D): medyan 1.66, %95 1.70, en çok 1.70 (n=21) m
- |roll|: medyan 0.17, %95 0.23, en çok 0.23 (n=21)°
- |pitch|: medyan 0.04, %95 0.09, en çok 0.10 (n=21)°
- |yaw|: medyan 0.39, %95 0.41, en çok 0.41 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 0.59 | 3.79 | 0.15 |
| 68 | 21 | 0.51 | 3.32 | 0.15 |
| 136 | 21 | 0.51 | 3.32 | 0.15 |
| 204 | 21 | 0.51 | 3.32 | 0.15 |
| 271 | 21 | 0.51 | 3.32 | 0.15 |

- Son rapor hatası: **0.51 m** (σ95 3.32 m, 21 gözlem); raporların %100'inde hata ≤ σ95
