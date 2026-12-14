# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k1b/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.01, -388.49, -0.02); EKF origin 47.3979711, 8.5461637, 0.03 m; senaryo /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k1b/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3786 işlenen, 31 beklenen (marker tam görüntüde), 31 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.03 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 101 | 24 | 24 | 100.0 % |
| 35–40 | 100 | 7 | 7 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.39, %95 0.50, en çok 0.53 (n=31)
- PnP: medyan 0.40, %95 0.63, en çok 0.66 (n=31)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.10, en çok 0.11 (n=31)
- PnP GERÇEK pozla: medyan 0.37, %95 0.81, en çok 1.09 (n=31)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.05, %95 1.75, en çok 2.07 (n=31)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.03, %95 0.04, en çok 0.05 (n=31) m
- düşey (D): medyan 0.02, %95 0.03, en çok 0.03 (n=31) m
- |roll|: medyan 0.21, %95 0.22, en çok 0.22 (n=31)°
- |pitch|: medyan 0.01, %95 0.02, en çok 0.02 (n=31)°
- |yaw|: medyan 0.20, %95 0.23, en çok 0.24 (n=31)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 0.34 | 2.26 | 0.15 |
| 66 | 31 | 0.40 | 1.65 | 0.24 |
| 132 | 31 | 0.40 | 1.65 | 0.24 |
| 197 | 31 | 0.40 | 1.65 | 0.24 |
| 262 | 31 | 0.40 | 1.65 | 0.24 |

- Son rapor hatası: **0.40 m** (σ95 1.65 m, 31 gözlem); raporların %100'inde hata ≤ σ95
