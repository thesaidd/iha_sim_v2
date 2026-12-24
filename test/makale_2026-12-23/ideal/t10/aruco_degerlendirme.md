# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t10/aruco_log

- Gerçek hedef: ENU (-329.9388, 295.1947) → (47.4006261, 8.5417929); geolocator NED (295.22, -328.97, -0.00); EKF origin 47.3979712, 8.5461637, 0.05 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t10/senaryo.json (yaw -151.9°); gz→NED dönüşümü wgs84
- Kare: 4012 işlenen, 34 beklenen (marker tam görüntüde), 33 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.06 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 30–35 | 100 | 26 | 26 | 100.0 % |
| 35–40 | 100 | 8 | 7 | 87.5 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 0.55, %95 0.76, en çok 0.77 (n=33)
- PnP: medyan 0.51, %95 0.97, en çok 0.99 (n=33)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.05, %95 0.11, en çok 0.11 (n=33)
- PnP GERÇEK pozla: medyan 0.38, %95 0.77, en çok 0.80 (n=33)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 1.10, %95 1.98, en çok 2.07 (n=33)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.06, %95 0.08, en çok 0.08 (n=33) m
- düşey (D): medyan 0.01, %95 0.03, en çok 0.03 (n=33) m
- |roll|: medyan 0.21, %95 0.28, en çok 0.28 (n=33)°
- |pitch|: medyan 0.16, %95 0.17, en çok 0.18 (n=33)°
- |yaw|: medyan 0.25, %95 0.35, en çok 0.37 (n=33)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 8 | 0.73 | 1.98 | 0.37 |
| 72 | 33 | 0.55 | 1.63 | 0.34 |
| 143 | 33 | 0.55 | 1.63 | 0.34 |
| 214 | 33 | 0.55 | 1.63 | 0.34 |
| 284 | 33 | 0.55 | 1.63 | 0.34 |

- Son rapor hatası: **0.55 m** (σ95 1.63 m, 33 gözlem); raporların %100'inde hata ≤ σ95
