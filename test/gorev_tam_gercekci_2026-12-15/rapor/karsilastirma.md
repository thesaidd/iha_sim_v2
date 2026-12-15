## Tablo K1 — İdeal ve gerçekçi hata modeli (medyan [min – maks])

| Ölçüt | İdeal (GERCEKCI=0) | Gerçekçi (GERCEKCI=1) |
|---|---|---|
| Görev tamamlanan koşu | 6/6 | 6/6 |
| Son LoRa raporu yatay hata [m] | 0.48 [0.28 – 0.86] | 1.96 [0.88 – 4.06] |
| Son LoRa raporu σ95 [m] | 1.68 [1.64 – 3.00] | 4.81 [4.50 – 5.78] |
| İlk LoRa raporu yatay hata [m] | 0.48 [0.28 – 0.91] | 3.23 [1.71 – 3.83] |
| Dalış İHA kendi füzyon hatası [m] | 0.47 [0.16 – 1.00] | 1.58 [0.67 – 2.89] |
| Dalış gerçek yatay geçiş [m] | 0.22 [0.06 – 0.97] | 1.21 [0.18 – 2.18] |
| Dalış durma 3B (PX4) [m] | 19.86 [19.82 – 19.99] | 19.94 [19.89 – 19.97] |
| Dalış gerçek dip irtifa [m] | 13.82 [13.50 – 14.16] | 11.04 [10.43 – 11.48] |
| Dalışta okunan kare | 22.00 [14.00 – 27.00] | 19.00 [15.00 – 22.00] |
| LoRa → kalkış tepkisi [s] | 1.10 [0.70 – 1.50] | 0.95 [0.50 – 1.20] |
| İki İHA min. 3B ayrım [m] | 240.85 [97.70 – 481.00] | 219.45 [79.30 – 376.10] |
| Keşif iniş sapması [m] | 4.47 [3.02 – 10.90] | 66.72 [38.27 – 125.79] |
| Dalış iniş sapması [m] | 10.05 [4.51 – 12.81] | 7.55 [3.81 – 12.28] |
| Toplam görev süresi [s] | 492.60 [477.00 – 628.90] | 511.85 [472.20 – 567.50] |

**İdeal (GERCEKCI=0):** σ95 içinde kalan LoRa raporu 1773/1773 (%100.0); keşif tespit 143/145 (%98.6); sahte tespit 0; keşif kare başı ray-cast medyan 0.65 m, en çok 0.93 m (n = 143).

**Gerçekçi (GERCEKCI=1):** σ95 içinde kalan LoRa raporu 1992/1992 (%100.0); keşif tespit 125/164 (%76.2); sahte tespit 0; keşif kare başı ray-cast medyan 1.93 m, en çok 4.38 m (n = 125).

## Tablo K2 — Hata kaynakları (keşif kamerası, tespitli karelerde medyan)

| Kaynak | İdeal | Gerçekçi |
|---|---|---|
| Ray-cast hatası, Gazebo GERÇEK pozla [m] (kamera + tespit) | 0.06 | 1.27 |
| Ray-cast hatası, PX4 pozuyla [m] (toplam) | 0.65 | 1.93 |
| PX4 yatay konum hatası [m] | 0.05 | 1.03 |
| PX4 düşey konum hatası [m] | 0.02 | 1.34 |
| PX4 roll hatası, mutlak [°] | 0.19 | 0.43 |
| PX4 pitch hatası, mutlak [°] | 0.21 | 0.20 |
| PX4 yaw hatası, mutlak [°] | 0.50 | 1.01 |
| Köşe hatası RMS [px] | 1.10 | 23.16 |

## Tablo K3 — Gerçekçi mod, koşu başına

| Koşu | Sonuç | Faz | Son rapor hata [m] | σ95 [m] | n_obs | Keşif tespit | Dalış okuma | Dalış füzyon [m] | Geçiş [m] | Dip [m] | İki İHA min [m] | Keşif / dalış iniş [m] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1 | TAMAM | 19/19 | **2.03** | 4.80 | 21 | 21/26 | 20 | 1.66 | **0.42** | 11.41 | 239.5 | 59.77 / 5.53 |
| t2 | TAMAM | 19/19 | **3.36** | 4.50 | 21 | 21/29 | 22 | 2.89 | **1.72** | 11.09 | 376.1 | 113.75 / 11.56 |
| t3 | TAMAM | 19/19 | **1.33** | 4.67 | 31 | 31/33 | 20 | 1.51 | **1.67** | 10.75 | 199.4 | 38.27 / 3.81 |
| t4 | TAMAM | 19/19 | **0.88** | 4.83 | 24 | 24/34 | 15 | 1.31 | **2.18** | 11.48 | 79.3 | 63.18 / 4.81 |
| t5 | TAMAM | 19/19 | **4.06** | 5.04 | 22 | 22/30 | 18 | 0.67 | **0.76** | 10.99 | 101.5 | 70.27 / 9.57 |
| t6 | TAMAM | 19/19 | **1.89** | 5.78 | 6 | 6/12 | 17 | 1.88 | **0.18** | 10.43 | 250.2 | 125.79 / 12.28 |
