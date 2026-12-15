# ArUco simülasyon değerlendirmesi — /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t2/aruco_log

- Gerçek hedef: ENU (-391.0539, 447.8763) → (47.4019994, 8.5409831); geolocator NED (447.95, -389.92, -0.03); EKF origin 47.3979710, 8.5461639, 0.02 m; senaryo /home/bap/sim/iha_sim_v2/test/gorev_tam_rapor_2026-12-15/t2/senaryo.json (yaw 20.4°); gz→NED dönüşümü wgs84
- Kare: 3538 işlenen, 31 beklenen (marker tam görüntüde), 31 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 21 | 21 | 100.0 % |
| 35–40 | 100 | 10 | 10 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.80, %95 0.90, en çok 0.91 (n=31)
- PnP: medyan 0.82, %95 1.05, en çok 1.13 (n=31)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.06, %95 0.10, en çok 0.10 (n=31)
- PnP GERÇEK pozla: medyan 0.38, %95 0.81, en çok 0.99 (n=31)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.18, %95 1.71, en çok 1.84 (n=31)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.08, en çok 0.09 (n=31) m
- düşey (D): medyan 0.01, %95 0.02, en çok 0.04 (n=31) m
- |roll|: medyan 0.24, %95 0.26, en çok 0.26 (n=31)°
- |pitch|: medyan 0.36, %95 0.37, en çok 0.37 (n=31)°
- |yaw|: medyan 0.88, %95 0.91, en çok 0.91 (n=31)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 0.73 | 2.14 | 0.34 |
| 76 | 31 | 0.77 | 1.64 | 0.47 |
| 151 | 31 | 0.77 | 1.64 | 0.47 |
| 226 | 31 | 0.77 | 1.64 | 0.47 |
| 301 | 31 | 0.77 | 1.64 | 0.47 |

- Son rapor hatası: **0.77 m** (σ95 1.64 m, 31 gözlem); raporların %100'inde hata ≤ σ95
