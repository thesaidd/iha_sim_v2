## Tablo K1 — İdeal (GERCEKCI=0) ve İyileştirilmiş gerçekçi (IYILESTIRME=1) (medyan [min – maks])

| Ölçüt | İdeal (GERCEKCI=0) | İyileştirilmiş gerçekçi (IYILESTIRME=1) |
|---|---|---|
| Görev tamamlanan koşu | 9/9 | 8/10 |
| Son LoRa raporu yatay hata [m] | 0.75 [0.55 – 2.56] | 1.83 [0.51 – 5.36] |
| Son LoRa raporu σ95 [m] | 1.72 [1.63 – 2.30] | 3.67 [3.32 – 4.70] |
| İlk LoRa raporu yatay hata [m] | 0.82 [0.44 – 2.58] | 2.57 [0.57 – 5.59] |
| Dalış İHA kendi füzyon hatası [m] | 0.70 [0.22 – 1.33] | 1.39 [0.59 – 2.44] |
| Dalış gerçek yatay geçiş [m] | 0.74 [0.14 – 1.72] | 0.14 [0.03 – 2.44] |
| Dalış durma 3B (PX4) [m] | 19.87 [19.75 – 19.96] | 19.90 [19.75 – 19.99] |
| Dalış gerçek dip irtifa [m] | 13.73 [13.38 – 14.21] | 11.21 [9.95 – 11.59] |
| Dalışta okunan kare | 22.00 [15.00 – 27.00] | 19.00 [9.00 – 26.00] |
| LoRa → kalkış tepkisi [s] | 1.60 [0.80 – 5.60] | 1.80 [0.70 – 2.30] |
| İki İHA min. 3B ayrım [m] | 207.00 [159.00 – 260.00] | 212.95 [131.70 – 274.80] |
| Keşif iniş sapması [m] | 9.49 [1.63 – 24.65] | 38.61 [27.98 – 109.39] |
| Dalış iniş sapması [m] | 11.97 [3.11 – 15.52] | 11.28 [0.26 – 221.47] |
| Toplam görev süresi [s] | 447.40 [420.30 – 531.80] | 412.40 [382.40 – 514.90] |

**İdeal (GERCEKCI=0):** σ95 içinde kalan LoRa raporu 2317/2610 (%88.8); keşif tespit 226/238 (%95.0); sahte tespit 0; keşif kare başı ray-cast medyan 0.72 m, en çok 2.63 m (n = 225).

**İyileştirilmiş gerçekçi (IYILESTIRME=1):** σ95 içinde kalan LoRa raporu 2237/2807 (%79.7); keşif tespit 214/230 (%93.0); sahte tespit 0; keşif kare başı ray-cast medyan 1.77 m, en çok 5.67 m (n = 214).

## Tablo K2 — Hata kaynakları (keşif kamerası, tespitli karelerde medyan)

| Kaynak | İdeal (GERCEKCI=0) | İyileştirilmiş gerçekçi (IYILESTIRME=1) |
|---|---|---|
| Ray-cast hatası, Gazebo GERÇEK pozla [m] (kamera + tespit) | 0.06 | 1.14 |
| Ray-cast hatası, PX4 pozuyla [m] (toplam) | 0.72 | 1.77 |
| PX4 yatay konum hatası [m] | 0.04 | 0.06 |
| PX4 düşey konum hatası [m] | 0.02 | 1.55 |
| PX4 roll hatası, mutlak [°] | 0.30 | 0.58 |
| PX4 pitch hatası, mutlak [°] | 0.25 | 0.26 |
| PX4 yaw hatası, mutlak [°] | 1.12 | 2.03 |
| Köşe hatası RMS [px] | 1.07 | 22.85 |

## Tablo K3 — İyileştirilmiş gerçekçi (IYILESTIRME=1), koşu başına

| Koşu | Sonuç | Faz | Son rapor hata [m] | σ95 [m] | n_obs | Keşif tespit | Dalış okuma | Dalış füzyon [m] | Geçiş [m] | Dip [m] | İki İHA min [m] | Keşif / dalış iniş [m] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1 | KESIF INIS YOK | 17/19 | **2.28** | 3.35 | 28 | 28/29 | 22 | 0.68 | **0.13** | 11.59 | 189.0 | 39.99 / 9.95 |
| t2 | TAMAM | 19/19 | **2.51** | 3.40 | 24 | 24/38 | 23 | 1.61 | **0.03** | 10.91 | 274.8 | 67.08 / 13.94 |
| t3 | TAMAM | 19/19 | **1.82** | 3.54 | 32 | 32/32 | 17 | 0.77 | **0.14** | 11.58 | 206.4 | 34.73 / 18.92 |
| t4 | TAMAM | 19/19 | **5.25** | 4.70 | 6 | 6/6 | 9 | 2.44 | **2.44** | 11.08 | 219.5 | 27.98 / 0.26 |
| t5 | DALIS IHA TAMAMLANMADI | 16/19 | **0.87** | 4.18 | 6 | 6/7 | 22 | 0.59 | **0.15** | 11.50 | 133.2 | 109.39 / 221.47 |
| t6 | TAMAM | 19/19 | **1.30** | 3.42 | 32 | 32/32 | 19 | 1.75 | **0.12** | 11.30 | 131.7 | 33.71 / 12.30 |
| t7 | TAMAM | 19/19 | **5.36** | 4.26 | 12 | 12/12 | 17 | 2.12 | **1.75** | 10.66 | 240.0 | 42.18 / 5.34 |
| t8 | TAMAM | 19/19 | **1.84** | 3.88 | 25 | 25/25 | 19 | 1.16 | **0.04** | 11.52 | 191.6 | 31.08 / 1.50 |
| t9 | TAMAM | 19/19 | **1.42** | 3.80 | 28 | 28/28 | 19 | 0.84 | **0.08** | 11.13 | 248.4 | 49.40 / 12.63 |
| t10 | TAMAM | 19/19 | **0.51** | 3.32 | 21 | 21/21 | 26 | 1.73 | **0.80** | 9.95 | 254.5 | 37.23 / 10.25 |
