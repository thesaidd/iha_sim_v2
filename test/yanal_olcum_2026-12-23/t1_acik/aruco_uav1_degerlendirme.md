# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t1_acik/aruco_log_uav1

- Gerçek hedef: ENU (-389.6413, 379.9559) → (47.4013885, 8.5410019); geolocator NED (178.93, 557.88, 2.24); EKF origin 47.3997796, 8.5335895, 2.29 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t1_acik/senaryo.json (yaw -85.0°); gz→NED dönüşümü wgs84
- Kare: 2989 işlenen, 1866 beklenen (marker tam görüntüde), 21 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +100 ms (medyan fark 0.85 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1814 | 0 | 0.0 % |
| 25–30 | 23 | 10 | 0 | 0.0 % |
| 30–35 | 20 | 8 | 0 | 0.0 % |
| 35–40 | 19 | 5 | 0 | 0.0 % |
| 40–50 | 18 | 8 | 0 | 0.0 % |
| 50–80 | 16 | 12 | 12 | 100.0 % |
| 80–1e+09 | 14 | 9 | 9 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 1.94, %95 2.52, en çok 2.67 (n=21)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 5.36, %95 7.18, en çok 7.34 (n=21)
- PnP GERÇEK pozla: medyan 0.61, %95 1.47, en çok 1.55 (n=21)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.87, %95 20.58, en çok 20.63 (n=21)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.58, %95 1.59, en çok 1.59 (n=21) m
- düşey (D): medyan 1.73, %95 1.76, en çok 1.76 (n=21) m
- |roll|: medyan 0.51, %95 0.51, en çok 0.51 (n=21)°
- |pitch|: medyan 0.15, %95 0.15, en çok 0.16 (n=21)°
- |yaw|: medyan 0.36, %95 0.37, en çok 0.37 (n=21)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 6 | 2.47 | 4.75 | 0.52 |
| 55 | 21 | 2.04 | 4.29 | 0.48 |
| 109 | 21 | 2.04 | 4.29 | 0.48 |
| 163 | 21 | 2.04 | 4.29 | 0.48 |
| 217 | 21 | 2.04 | 4.29 | 0.48 |

- Son rapor hatası: **2.04 m** (σ95 4.29 m, 21 gözlem); raporların %100'inde hata ≤ σ95
