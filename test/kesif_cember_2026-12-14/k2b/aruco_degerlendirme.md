# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k2b/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (447.94, -389.90, 0.01); EKF origin 47.3979711, 8.5461637, 0.06 m; senaryo /home/bap/sim/iha_sim_v2/test/kesif_cember_2026-12-14/k2b/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3890 işlenen, 45 beklenen (marker tam görüntüde), 36 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.04 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 156 | 9 | 0 | 0.0 % |
| 30–35 | 101 | 11 | 11 | 100.0 % |
| 35–40 | 100 | 25 | 25 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.54, %95 0.75, en çok 0.78 (n=36)
- PnP: medyan 0.71, %95 1.03, en çok 1.10 (n=35)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.09, en çok 0.11 (n=36)
- PnP GERÇEK pozla: medyan 0.52, %95 1.01, en çok 1.62 (n=36)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.12, %95 1.88, en çok 2.97 (n=36)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.04, %95 0.06, en çok 0.06 (n=36) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.02 (n=36) m
- |roll|: medyan 0.26, %95 0.27, en çok 0.27 (n=36)°
- |pitch|: medyan 0.05, %95 0.07, en çok 0.07 (n=36)°
- |yaw|: medyan 0.44, %95 0.45, en çok 0.45 (n=36)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 3 | 0.77 | 2.62 | 0.29 |
| 58 | 36 | 0.54 | 1.65 | 0.33 |
| 116 | 36 | 0.54 | 1.65 | 0.33 |
| 173 | 36 | 0.54 | 1.65 | 0.33 |
| 230 | 36 | 0.54 | 1.65 | 0.33 |

- Son rapor hatası: **0.54 m** (σ95 1.65 m, 36 gözlem); raporların %100'inde hata ≤ σ95
