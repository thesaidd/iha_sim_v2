# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t9/aruco_log

- Gerçek hedef: ENU (-314.7316, 314.7322) → (47.4008019, 8.5419943); geolocator NED (314.76, -313.82, -0.07); EKF origin 47.3979712, 8.5461639, -0.02 m; senaryo /home/bap/sim/iha_sim_v2/test/makale2x2_2026-12-28/ideal_acik/t9/senaryo.json (yaw 49.9°); gz→NED dönüşümü wgs84
- Kare: 2888 işlenen, 27 beklenen (marker tam görüntüde), 27 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 23 | 23 | 100.0 % |
| 35–40 | 100 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.64, %95 1.08, en çok 1.12 (n=27)
- PnP: medyan 0.83, %95 1.20, en çok 1.40 (n=27)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.07, %95 0.13, en çok 0.14 (n=27)
- PnP GERÇEK pozla: medyan 0.75, %95 1.08, en çok 1.23 (n=27)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.06, %95 1.78, en çok 1.89 (n=27)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.07, en çok 0.07 (n=27) m
- düşey (D): medyan 0.01, %95 0.03, en çok 0.03 (n=27) m
- |roll|: medyan 0.16, %95 0.17, en çok 0.17 (n=27)°
- |pitch|: medyan 0.42, %95 0.43, en çok 0.44 (n=27)°
- |yaw|: medyan 0.80, %95 0.82, en çok 0.83 (n=27)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 8 | 0.99 | 4.13 | 0.24 |
| 72 | 27 | 0.61 | 3.77 | 0.16 |
| 144 | 27 | 0.61 | 3.77 | 0.16 |
| 216 | 27 | 0.61 | 3.77 | 0.16 |
| 287 | 27 | 0.61 | 3.77 | 0.16 |

- Son rapor hatası: **0.61 m** (σ95 3.77 m, 27 gözlem); raporların %100'inde hata ≤ σ95
