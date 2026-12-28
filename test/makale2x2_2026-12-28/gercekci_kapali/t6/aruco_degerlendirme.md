# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t6/aruco_log

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (396.65, -435.60, 2.57); EKF origin 47.3979739, 8.5461569, 2.62 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/gercekci_kapali/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 2704 işlenen, 25 beklenen (marker tam görüntüde), 20 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +10 ms (medyan fark 0.28 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 25 | 20 | 80.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.07, %95 4.99, en çok 5.14 (n=20)
- PnP: medyan 2.79, %95 4.69, en çok 4.80 (n=20)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.77, %95 2.31, en çok 2.38 (n=20)
- PnP GERÇEK pozla: medyan 0.75, %95 1.43, en çok 1.51 (n=20)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.70, %95 23.27, en çok 23.53 (n=20)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.31, %95 0.36, en çok 0.37 (n=20) m
- düşey (D): medyan 2.55, %95 2.59, en çok 2.59 (n=20) m
- |roll|: medyan 0.35, %95 0.37, en çok 0.37 (n=20)°
- |pitch|: medyan 0.48, %95 0.52, en çok 0.53 (n=20)°
- |yaw|: medyan 4.48, %95 4.55, en çok 4.58 (n=20)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 2 | 5.06 | 5.58 | 0.91 |
| 77 | 20 | 2.89 | 4.61 | 0.63 |
| 153 | 20 | 2.89 | 4.61 | 0.63 |
| 229 | 20 | 2.89 | 4.61 | 0.63 |
| 304 | 20 | 2.89 | 4.61 | 0.63 |

- Son rapor hatası: **2.89 m** (σ95 4.61 m, 20 gözlem); raporların %100'inde hata ≤ σ95
