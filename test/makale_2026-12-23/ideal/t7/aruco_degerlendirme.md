# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t7/aruco_log

- Gerçek hedef: ENU (-317.0244, 391.4851) → (47.4014922, 8.5419639); geolocator NED (391.57, -316.09, -0.05); EKF origin 47.3979708, 8.5461637, -0.00 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t7/senaryo.json (yaw -125.7°); gz→NED dönüşümü wgs84
- Kare: 2835 işlenen, 9 beklenen (marker tam görüntüde), 8 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.02 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 99 | 9 | 8 | 88.9 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 2.56, %95 2.63, en çok 2.63 (n=8)
- PnP: medyan 2.63, %95 2.77, en çok 2.82 (n=8)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.03, %95 0.05, en çok 0.05 (n=8)
- PnP GERÇEK pozla: medyan 1.15, %95 1.36, en çok 1.45 (n=8)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 0.77, %95 0.89, en çok 0.95 (n=8)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.02, %95 0.03, en çok 0.03 (n=8) m
- düşey (D): medyan 0.03, %95 0.04, en çok 0.04 (n=8) m
- |roll|: medyan 0.51, %95 0.51, en çok 0.51 (n=8)°
- |pitch|: medyan 0.61, %95 0.61, en çok 0.62 (n=8)°
- |yaw|: medyan 1.77, %95 1.80, en çok 1.80 (n=8)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 2.58 | 2.45 | 1.05 |
| 74 | 8 | 2.56 | 2.30 | 1.12 |
| 147 | 8 | 2.56 | 2.30 | 1.12 |
| 220 | 8 | 2.56 | 2.30 | 1.12 |
| 293 | 8 | 2.56 | 2.30 | 1.12 |

- Son rapor hatası: **2.56 m** (σ95 2.30 m, 8 gözlem); raporların %0'inde hata ≤ σ95
