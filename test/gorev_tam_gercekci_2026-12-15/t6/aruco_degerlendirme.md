# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t6/aruco_log

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (397.85, -435.00, -2.93); EKF origin 47.3979631, 8.5461489, -2.88 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_gercekci_2026-12-15/t6/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 2904 işlenen, 12 beklenen (marker tam görüntüde), 6 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -30 ms (medyan fark 1.30 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 156 | 5 | 0 | 0.0 % |
| 25–30 | 100 | 1 | 0 | 0.0 % |
| 30–35 | 99 | 6 | 6 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.89, %95 1.91, en çok 1.92 (n=6)
- PnP: medyan 2.63, %95 4.66, en çok 5.04 (n=6)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.57, %95 1.70, en çok 1.72 (n=6)
- PnP GERÇEK pozla: medyan 1.94, %95 4.42, en çok 4.92 (n=6)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 18.68, %95 19.29, en çok 19.38 (n=6)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.37, %95 1.38, en çok 1.38 (n=6) m
- düşey (D): medyan 2.41, %95 2.41, en çok 2.41 (n=6) m
- |roll|: medyan 0.01, %95 0.02, en çok 0.02 (n=6)°
- |pitch|: medyan 0.05, %95 0.08, en çok 0.09 (n=6)°
- |yaw|: medyan 0.34, %95 0.36, en çok 0.36 (n=6)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 4 | 1.89 | 5.86 | 0.32 |
| 68 | 6 | 1.89 | 5.78 | 0.33 |
| 135 | 6 | 1.89 | 5.78 | 0.33 |
| 202 | 6 | 1.89 | 5.78 | 0.33 |
| 268 | 6 | 1.89 | 5.78 | 0.33 |

- Son rapor hatası: **1.89 m** (σ95 5.78 m, 6 gözlem); raporların %100'inde hata ≤ σ95
