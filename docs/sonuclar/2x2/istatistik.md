# 2×2 çarpanlı deney: sensör × iyileştirme

Üreten: `analiz/istatistik.py`. Dört hücrede ortak **4 tohum** (t1, t4, t5, t7) üzerinden **eşli** karşılaştırma.

Testler: **Wilcoxon işaretli sıra** (tam, iki yanlı), nokta kestirim **Hodges–Lehmann**, 
güven aralığı tohum üzerinden **bootstrap** (20 000 yineleme, yüzdelik %95).

`Δ` = açık − kapalı (negatif = iyileştirme hatayı küçülttü).

## Füzyon konum hatası (son) [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.775 | 0.750 | 2.130 |
| ideal/açık | 1.255 | 0.530 | 1.850 |
| gerçekçi/kapalı | 2.065 | 0.770 | 4.950 |
| gerçekçi/açık | 1.915 | 1.310 | 4.240 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | -0.377 | [-1.600, 0.410] | 0.6250 | 4 |
| iyileştirme, gerçekçi kolda | 0.343 | [-3.640, 1.740] | 1.0000 | 4 |
| sensör, iyileştirme kapalı | 0.855 | [-0.580, 2.820] | 0.3750 | 4 |
| sensör, iyileştirme açık | 1.123 | [-0.030, 2.390] | 0.2500 | 4 |
| ETKİLEŞİM (fark farkı) | 0.720 | [-2.040, 1.330] | 0.8750 | 4 |

## Raporlanan σ95 [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.993 | 1.638 | 2.309 |
| ideal/açık | 3.837 | 3.343 | 4.311 |
| gerçekçi/kapalı | 5.058 | 4.518 | 5.447 |
| gerçekçi/açık | 3.939 | 3.465 | 4.467 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | 1.843 | [1.705, 2.021] | 0.1250 | 4 |
| iyileştirme, gerçekçi kolda | -1.074 | [-1.245, -0.834] | 0.1250 | 4 |
| sensör, iyileştirme kapalı | 3.038 | [2.880, 3.138] | 0.1250 | 4 |
| sensör, iyileştirme açık | 0.129 | [0.055, 0.156] | 0.1250 | 4 |
| ETKİLEŞİM (fark farkı) | -2.917 | [-3.063, -2.758] | 0.1250 | 4 |

## Gözlem sayısı [adet]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 21.500 | 7.000 | 37.000 |
| ideal/açık | 22.000 | 6.000 | 31.000 |
| gerçekçi/kapalı | 23.000 | 7.000 | 27.000 |
| gerçekçi/açık | 16.500 | 5.000 | 30.000 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | -2.500 | [-6.000, 6.000] | 0.7500 | 4 |
| iyileştirme, gerçekçi kolda | -3.000 | [-16.000, 8.000] | 0.6250 | 4 |
| sensör, iyileştirme kapalı | -2.500 | [-10.000, 13.000] | 1.0000 | 3 |
| sensör, iyileştirme açık | -1.000 | [-13.000, 2.000] | 0.6250 | 4 |
| ETKİLEŞİM (fark farkı) | -1.500 | [-14.000, 9.000] | 0.8750 | 4 |

## σ95 kapsaması [oran]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.000 | 0.003 | 1.000 |
| ideal/açık | 1.000 | 1.000 | 1.000 |
| gerçekçi/kapalı | 1.000 | 0.000 | 1.000 |
| gerçekçi/açık | 1.000 | 0.997 | 1.000 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | 0.000 | [0.000, 0.997] | 1.0000 | 1 |
| iyileştirme, gerçekçi kolda | 0.000 | [-0.003, 1.000] | 1.0000 | 2 |
| sensör, iyileştirme kapalı | 0.000 | [-0.003, 0.000] | 1.0000 | 1 |
| sensör, iyileştirme açık | 0.000 | [-0.003, 0.000] | 1.0000 | 1 |
| ETKİLEŞİM (fark farkı) | 0.000 | [-0.003, 0.003] | 1.0000 | 2 |

## Kilitli rapor hatası [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.785 | 0.750 | 2.130 |
| ideal/açık | 1.260 | 0.530 | 1.850 |
| gerçekçi/kapalı | 2.065 | 0.770 | 4.950 |
| gerçekçi/açık | 1.915 | 1.300 | 4.240 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | -0.385 | [-1.600, 0.410] | 0.6250 | 4 |
| iyileştirme, gerçekçi kolda | 0.343 | [-3.650, 1.740] | 1.0000 | 4 |
| sensör, iyileştirme kapalı | 0.850 | [-0.600, 2.820] | 0.3750 | 4 |
| sensör, iyileştirme açık | 1.118 | [-0.040, 2.390] | 0.2500 | 4 |
| ETKİLEŞİM (fark farkı) | 0.728 | [-2.050, 1.330] | 0.8750 | 4 |

## İlk rapor hatası [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.835 | 0.950 | 2.200 |
| ideal/açık | 1.295 | 0.890 | 1.960 |
| gerçekçi/kapalı | 2.340 | 1.290 | 7.410 |
| gerçekçi/açık | 2.815 | 1.320 | 4.370 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | -0.345 | [-1.310, 0.250] | 0.6250 | 4 |
| iyileştirme, gerçekçi kolda | 0.430 | [-5.900, 2.180] | 0.8750 | 4 |
| sensör, iyileştirme kapalı | 1.013 | [-0.660, 5.210] | 0.2500 | 4 |
| sensör, iyileştirme açık | 1.470 | [-0.070, 2.920] | 0.2500 | 4 |
| ETKİLEŞİM (fark farkı) | 0.790 | [-4.590, 1.930] | 0.8750 | 4 |

## Dalış yatay sapması (gerçek) [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 0.670 | 0.390 | 0.880 |
| ideal/açık | 0.405 | 0.140 | 0.660 |
| gerçekçi/kapalı | 2.065 | 0.120 | 4.860 |
| gerçekçi/açık | 0.970 | 0.410 | 1.670 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | -0.250 | [-0.740, 0.140] | 0.3750 | 4 |
| iyileştirme, gerçekçi kolda | -1.272 | [-4.240, 1.200] | 0.3750 | 4 |
| sensör, iyileştirme kapalı | 1.625 | [-0.410, 4.340] | 0.6250 | 4 |
| sensör, iyileştirme açık | 0.603 | [-0.040, 1.180] | 0.2500 | 4 |
| ETKİLEŞİM (fark farkı) | -1.022 | [-4.380, 1.270] | 0.6250 | 4 |

## Durmada hedef kestirim hatası [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.780 | 0.750 | 2.130 |
| ideal/açık | 1.260 | 0.520 | 1.860 |
| gerçekçi/kapalı | 2.065 | 0.770 | 4.960 |
| gerçekçi/açık | 2.905 | 1.350 | 5.150 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | -0.377 | [-1.610, 0.420] | 0.6250 | 4 |
| iyileştirme, gerçekçi kolda | 0.613 | [-2.280, 2.370] | 0.5000 | 3 |
| sensör, iyileştirme kapalı | 0.855 | [-0.580, 2.830] | 0.3750 | 4 |
| sensör, iyileştirme açık | 2.010 | [0.000, 3.290] | 0.2500 | 3 |
| ETKİLEŞİM (fark farkı) | 0.998 | [-0.670, 2.140] | 0.3750 | 4 |

## Gerçek zaman çarpanı [—]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 0.893 | 0.891 | 0.894 |
| ideal/açık | 0.902 | 0.893 | 0.911 |
| gerçekçi/kapalı | 0.895 | 0.888 | 0.908 |
| gerçekçi/açık | 0.893 | 0.824 | 0.896 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | 0.010 | [0.001, 0.018] | 0.1250 | 4 |
| iyileştirme, gerçekçi kolda | -0.010 | [-0.078, 0.008] | 0.6250 | 4 |
| sensör, iyileştirme kapalı | 0.004 | [-0.005, 0.016] | 0.6250 | 4 |
| sensör, iyileştirme açık | -0.017 | [-0.072, 0.001] | 0.2500 | 4 |
| ETKİLEŞİM (fark farkı) | -0.015 | [-0.080, -0.010] | 0.1250 | 4 |

