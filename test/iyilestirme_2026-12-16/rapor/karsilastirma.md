## Tablo K1 — Eski gerçekçi ve Yeni gerçekçi (medyan [min – maks])

| Ölçüt | Eski gerçekçi | Yeni gerçekçi |
|---|---|---|
| Görev tamamlanan koşu | 0/6 | 6/6 |
| Son LoRa raporu yatay hata [m] | 1.96 [0.88 – 4.06] | 2.35 [1.75 – 3.22] |
| Son LoRa raporu σ95 [m] | 4.81 [4.50 – 5.78] | 3.52 [3.43 – 5.00] |
| İlk LoRa raporu yatay hata [m] | 3.23 [1.71 – 3.83] | 2.74 [1.77 – 5.34] |
| Dalış İHA kendi füzyon hatası [m] | 1.58 [0.67 – 2.89] | 1.47 [0.79 – 3.74] |
| Dalış gerçek yatay geçiş [m] | 1.21 [0.18 – 2.18] | 2.56 [0.52 – 2.89] |
| Dalış durma 3B (PX4) [m] | 19.94 [19.89 – 19.97] | 19.89 [19.82 – 19.98] |
| Dalış gerçek dip irtifa [m] | 11.04 [10.43 – 11.48] | 11.52 [10.61 – 11.87] |
| Dalışta okunan kare | 19.00 [15.00 – 22.00] | 18.50 [17.00 – 26.00] |
| LoRa → kalkış tepkisi [s] | 0.95 [0.50 – 1.20] | 1.10 [0.60 – 1.60] |
| İki İHA min. 3B ayrım [m] | 219.45 [79.30 – 376.10] | 147.55 [120.50 – 271.60] |
| Keşif iniş sapması [m] | 66.72 [38.27 – 125.79] | 21.15 [15.82 – 137.30] |
| Dalış iniş sapması [m] | 7.55 [3.81 – 12.28] | 11.65 [3.10 – 21.39] |
| Toplam görev süresi [s] | 511.85 [472.20 – 567.50] | 448.00 [417.80 – 527.90] |

**Eski gerçekçi:** σ95 içinde kalan LoRa raporu 1992/1992 (%100.0); keşif tespit 125/164 (%76.2); sahte tespit 0; keşif kare başı ray-cast medyan 1.93 m, en çok 4.38 m (n = 125).

**Yeni gerçekçi:** σ95 içinde kalan LoRa raporu 1796/1798 (%99.9); keşif tespit 106/113 (%93.8); sahte tespit 0; keşif kare başı ray-cast medyan 2.39 m, en çok 5.34 m (n = 106).

## Tablo K2 — Hata kaynakları (keşif kamerası, tespitli karelerde medyan)

| Kaynak | Eski gerçekçi | Yeni gerçekçi |
|---|---|---|
| Ray-cast hatası, Gazebo GERÇEK pozla [m] (kamera + tespit) | 1.27 | 1.12 |
| Ray-cast hatası, PX4 pozuyla [m] (toplam) | 1.93 | 2.39 |
| PX4 yatay konum hatası [m] | 1.03 | 0.06 |
| PX4 düşey konum hatası [m] | 1.34 | 1.79 |
| PX4 roll hatası, mutlak [°] | 0.43 | 0.53 |
| PX4 pitch hatası, mutlak [°] | 0.20 | 0.61 |
| PX4 yaw hatası, mutlak [°] | 1.01 | 1.82 |
| Köşe hatası RMS [px] | 23.16 | 22.91 |

## Tablo K3 — Yeni gerçekçi, koşu başına

| Koşu | Sonuç | Faz | Son rapor hata [m] | σ95 [m] | n_obs | Keşif tespit | Dalış okuma | Dalış füzyon [m] | Geçiş [m] | Dip [m] | İki İHA min [m] | Keşif / dalış iniş [m] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1 | TAMAM | 19/19 | **1.79** | 3.49 | 20 | 20/20 | 18 | 0.95 | **1.81** | 11.68 | 162.6 | 15.82 / 12.70 |
| t2 | TAMAM | 19/19 | **2.28** | 3.44 | 18 | 18/23 | 26 | 3.71 | **2.65** | 11.35 | 271.6 | 137.30 / 3.10 |
| t3 | TAMAM | 19/19 | **1.75** | 3.43 | 23 | 23/23 | 17 | 1.12 | **0.52** | 10.61 | 209.7 | 37.54 / 21.39 |
| t4 | TAMAM | 19/19 | **3.04** | 5.00 | 3 | 3/3 | 18 | 1.83 | **2.82** | 11.87 | 120.5 | 21.80 / 10.61 |
| t5 | TAMAM | 19/19 | **3.22** | 3.62 | 25 | 25/26 | 19 | 0.79 | **2.89** | 10.84 | 132.5 | 20.50 / 7.93 |
| t6 | TAMAM | 19/19 | **2.42** | 3.55 | 17 | 17/18 | 20 | 3.74 | **2.48** | 11.85 | 129.1 | 20.16 / 17.85 |
