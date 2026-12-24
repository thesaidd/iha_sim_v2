# ArUco simülasyon değerlendirmesi — /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t6_acik/aruco_log_uav1

- Gerçek hedef: ENU (-437.3975, 396.907) → (47.4015409, 8.5403692); geolocator NED (198.32, 511.77, 1.58); EKF origin 47.3997576, 8.5335695, 1.63 m; senaryo /home/yusuf24/sim/iha_sim_v2/test/yanal_olcum_2026-12-23/t6_acik/senaryo.json (yaw 174.6°); gz→NED dönüşümü wgs84
- Kare: 3046 işlenen, 1708 beklenen (marker tam görüntüde), 18 tespitli; sahte tespit (beklenmezken): 0
- Zaman hizası: PX4–gerçek yatay konum farkını en küçükleyen gecikme -90 ms (medyan fark 0.71 m); 0 ms civarı → kare/PX4 saatleri aynı

## Tespit oranı (beklenen karelerde)

| kenar px | irtifa m | beklenen | tespit | oran |
|---|---|---|---|---|
| 0–25 | 0 | 1659 | 0 | 0.0 % |
| 25–30 | 22 | 8 | 0 | 0.0 % |
| 30–35 | 20 | 8 | 0 | 0.0 % |
| 35–40 | 19 | 7 | 0 | 0.0 % |
| 40–50 | 17 | 8 | 0 | 0.0 % |
| 50–80 | 15 | 10 | 10 | 100.0 % |
| 80–1e+09 | 14 | 8 | 8 | 100.0 % |

## Kare başına hata (yatay, m)

- ray-cast: —
- PnP: medyan 0.89, %95 1.17, en çok 1.21 (n=18)
- ray-cast GERÇEK pozla (tespit+kamera modeli): medyan 3.87, %95 5.17, en çok 5.38 (n=18)
- PnP GERÇEK pozla: medyan 0.58, %95 1.25, en çok 1.54 (n=18)
- köşe hatası (gerçek izdüşüme göre, RMS px): medyan 19.10, %95 19.91, en çok 20.10 (n=18)

## PX4 poz hatası (tespitli karelerde)

- yatay konum: medyan 1.39, %95 1.43, en çok 1.43 (n=18) m
- düşey (D): medyan 1.66, %95 1.69, en çok 1.69 (n=18) m
- |roll|: medyan 0.05, %95 0.07, en çok 0.07 (n=18)°
- |pitch|: medyan 0.32, %95 0.33, en çok 0.34 (n=18)°
- |yaw|: medyan 0.06, %95 0.08, en çok 0.08 (n=18)°

## LoRa raporları (füzyon tahmini, gönderilen)

| # | n_obs | hata m | σ95 m | hata/σ95 |
|---|---|---|---|---|
| 1 | 1 | 0.48 | 5.52 | 0.09 |
| 51 | 18 | 0.88 | 4.23 | 0.21 |
| 102 | 18 | 0.88 | 4.23 | 0.21 |
| 153 | 18 | 0.88 | 4.23 | 0.21 |
| 203 | 18 | 0.88 | 4.23 | 0.21 |

- Son rapor hatası: **0.88 m** (σ95 4.23 m, 18 gözlem); raporların %100'inde hata ≤ σ95
