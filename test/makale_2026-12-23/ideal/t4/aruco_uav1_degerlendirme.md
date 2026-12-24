# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t4/aruco_log_uav1

- Gerçek hedef: ENU (-333.1098, 396.7355) → (47.4015394, 8.5417508); geolocator NED (196.85, 615.06, 0.13); EKF origin 47.3997694, 8.5335787, 0.18 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/makale_2026-12-23/ideal/t4/senaryo.json (yaw 142.6°); gz→NED dönüşümü wgs84
- Kare: 2785 işlenen, 1793 beklenen (marker tam görüntüde), 25 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme +0 ms (medyan fark 0.02 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1748 | 0 | 0.0 % |
| 25–30 | 24 | 11 | 0 | 0.0 % |
| 30–35 | 22 | 7 | 0 | 0.0 % |
| 35–40 | 21 | 5 | 4 | 80.0 % |
| 40–50 | 20 | 8 | 7 | 87.5 % |
| 50–80 | 18 | 10 | 10 | 100.0 % |
| 80–1e+09 | 16 | 4 | 4 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: medyan 1.52, %95 2.11, en çok 2.24 (n=25)
- PnP: medyan 1.39, %95 2.68, en çok 3.02 (n=25)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 0.25, %95 0.31, en çok 0.37 (n=25)
- PnP GERÇEK pozla: medyan 1.20, %95 2.99, en çok 3.44 (n=25)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 2.14, %95 2.36, en çok 2.39 (n=25)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 0.02, %95 0.03, en çok 0.03 (n=25) m
- düşey (D): medyan 0.06, %95 0.07, en çok 0.08 (n=25) m
- |roll|: medyan 0.03, %95 0.04, en çok 0.04 (n=25)°
- |pitch|: medyan 0.45, %95 0.47, en çok 0.47 (n=25)°
- |yaw|: medyan 1.41, %95 1.45, en çok 1.46 (n=25)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 5 | 2.08 | 3.93 | 0.53 |
| 61 | 25 | 1.33 | 1.93 | 0.69 |
| 121 | 25 | 1.33 | 1.93 | 0.69 |
| 181 | 25 | 1.33 | 1.93 | 0.69 |
| 241 | 25 | 1.33 | 1.93 | 0.69 |

- Son rapor hatası: **1.33 m** (σ95 1.93 m, 25 gözlem); raporların %100'inde hata ≤ σ95
