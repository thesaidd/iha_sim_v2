# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t1_kapali/aruco_log

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (380.26, -388.29, -1.55); EKF origin 47.3979689, 8.5461609, -1.50 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t1_kapali/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 3274 işlenen, 33 beklenen (marker tam görüntüde), 26 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.09 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 24 | 19 | 79.2 % |
| 35–40 | 100 | 9 | 7 | 77.8 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 3.41, %95 4.12, en çok 4.20 (n=26)
- PnP: medyan 3.64, %95 4.33, en çok 4.62 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 1.04, %95 1.25, en çok 1.27 (n=26)
- PnP GERÇEK pozla: medyan 0.92, %95 1.55, en çok 1.68 (n=26)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 21.63, %95 23.56, en çok 23.62 (n=26)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.09, %95 0.11, en çok 0.11 (n=26) m
- düşey (D): medyan 1.30, %95 1.32, en çok 1.32 (n=26) m
- |roll|: medyan 1.71, %95 1.73, en çok 1.73 (n=26)°
- |pitch|: medyan 0.66, %95 0.68, en çok 0.69 (n=26)°
- |yaw|: medyan 0.97, %95 1.01, en çok 1.01 (n=26)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 4.20 | 5.47 | 0.77 |
| 70 | 26 | 3.42 | 3.47 | 0.98 |
| 140 | 26 | 3.42 | 3.47 | 0.98 |
| 209 | 26 | 3.42 | 3.47 | 0.98 |
| 278 | 26 | 3.42 | 3.47 | 0.98 |

- Son rapor hatası: **3.42 m** (σ95 3.47 m, 26 gözlem); raporların %99'inde hata ≤ σ95
