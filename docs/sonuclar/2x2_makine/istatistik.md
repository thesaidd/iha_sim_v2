# 2×2 çarpanlı deney: sensör × iyileştirme

Üreten: `analiz/istatistik.py`. Dört hücrede ortak **4 tohum** (t1, t4, t5, t7) üzerinden **eşli** karşılaştırma.

Testler: **Wilcoxon işaretli sıra** (tam, iki yanlı), nokta kestirim **Hodges–Lehmann**, 
güven aralığı tohum üzerinden **bootstrap** (20 000 yineleme, yüzdelik %95).

`Δ` = açık − kapalı (negatif = iyileştirme hatayı küçülttü).

## Füzyon konum hatası (son) [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.340 | 0.750 | 2.560 |
| ideal/açık | 3.765 | 0.870 | 5.360 |
| gerçekçi/kapalı | 1.775 | 0.750 | 2.130 |
| gerçekçi/açık | 1.915 | 1.310 | 4.240 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | 1.942 | [0.120, 3.390] | 0.1250 | 4 |
| iyileştirme, gerçekçi kolda | 0.738 | [-0.820, 2.620] | 0.6250 | 4 |
| sensör, iyileştirme kapalı | 0.035 | [-0.940, 1.380] | 1.0000 | 4 |
| sensör, iyileştirme açık | -0.783 | [-3.930, 0.440] | 0.6250 | 4 |
| ETKİLEŞİM (fark farkı) | -0.750 | [-4.000, 0.300] | 0.3750 | 4 |

## Raporlanan σ95 [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.944 | 1.654 | 2.297 |
| ideal/açık | 4.222 | 3.354 | 4.702 |
| gerçekçi/kapalı | 1.993 | 1.638 | 2.309 |
| gerçekçi/açık | 3.939 | 3.465 | 4.467 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | 2.165 | [1.700, 2.529] | 0.1250 | 4 |
| iyileştirme, gerçekçi kolda | 1.968 | [1.827, 2.177] | 0.1250 | 4 |
| sensör, iyileştirme kapalı | 0.005 | [-0.019, 0.117] | 1.0000 | 4 |
| sensör, iyileştirme açık | -0.164 | [-0.615, 0.111] | 0.6250 | 4 |
| ETKİLEŞİM (fark farkı) | -0.196 | [-0.596, 0.127] | 0.6250 | 4 |

## Gözlem sayısı [adet]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 20.000 | 8.000 | 30.000 |
| ideal/açık | 9.000 | 6.000 | 28.000 |
| gerçekçi/kapalı | 21.500 | 7.000 | 37.000 |
| gerçekçi/açık | 16.500 | 5.000 | 30.000 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | -3.500 | [-24.000, 4.000] | 0.5000 | 4 |
| iyileştirme, gerçekçi kolda | -4.500 | [-19.000, 8.000] | 0.6250 | 4 |
| sensör, iyileştirme kapalı | 2.250 | [-2.000, 7.000] | 0.6250 | 4 |
| sensör, iyileştirme açık | 2.750 | [-1.000, 12.000] | 0.2500 | 4 |
| ETKİLEŞİM (fark farkı) | 1.750 | [-3.000, 5.000] | 0.3750 | 4 |

## σ95 kapsaması [oran]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.000 | 0.000 | 1.000 |
| ideal/açık | 0.498 | 0.000 | 1.000 |
| gerçekçi/kapalı | 1.000 | 0.003 | 1.000 |
| gerçekçi/açık | 1.000 | 0.997 | 1.000 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | -0.002 | [-1.000, 0.000] | 0.5000 | 2 |
| iyileştirme, gerçekçi kolda | 0.000 | [-0.003, 0.997] | 1.0000 | 2 |
| sensör, iyileştirme kapalı | 0.000 | [-0.997, 1.000] | 1.0000 | 2 |
| sensör, iyileştirme açık | 0.500 | [0.000, 1.000] | 0.5000 | 2 |
| ETKİLEŞİM (fark farkı) | 0.499 | [0.000, 1.000] | 0.5000 | 2 |

## Kilitli rapor hatası [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.340 | 0.740 | 2.560 |
| ideal/açık | 3.765 | 0.870 | 5.360 |
| gerçekçi/kapalı | 1.785 | 0.750 | 2.130 |
| gerçekçi/açık | 1.915 | 1.300 | 4.240 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | 1.945 | [0.130, 3.390] | 0.1250 | 4 |
| iyileştirme, gerçekçi kolda | 0.730 | [-0.830, 2.620] | 0.6250 | 4 |
| sensör, iyileştirme kapalı | 0.050 | [-0.940, 1.390] | 0.8750 | 4 |
| sensör, iyileştirme açık | -0.783 | [-3.930, 0.430] | 0.6250 | 4 |
| ETKİLEŞİM (fark farkı) | -0.765 | [-4.020, 0.300] | 0.3750 | 4 |

## İlk rapor hatası [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.790 | 0.640 | 2.580 |
| ideal/açık | 4.670 | 0.820 | 5.580 |
| gerçekçi/kapalı | 1.835 | 0.950 | 2.200 |
| gerçekçi/açık | 2.815 | 1.320 | 4.370 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | 3.087 | [-0.860, 3.450] | 0.2500 | 4 |
| iyileştirme, gerçekçi kolda | 1.125 | [-0.690, 3.170] | 0.6250 | 4 |
| sensör, iyileştirme kapalı | 0.115 | [-0.860, 0.520] | 0.8750 | 4 |
| sensör, iyileştirme açık | -0.900 | [-3.930, 0.690] | 0.6250 | 4 |
| ETKİLEŞİM (fark farkı) | -0.332 | [-3.980, 0.170] | 0.2500 | 4 |

## Dalış yatay sapması (gerçek) [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.020 | 0.740 | 1.720 |
| ideal/açık | 0.950 | 0.130 | 2.440 |
| gerçekçi/kapalı | 0.670 | 0.390 | 0.880 |
| gerçekçi/açık | 0.970 | 0.410 | 1.670 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | -0.125 | [-0.750, 1.280] | 1.0000 | 4 |
| iyileştirme, gerçekçi kolda | 0.352 | [-0.470, 0.930] | 0.3750 | 4 |
| sensör, iyileştirme kapalı | -0.438 | [-0.900, -0.220] | 0.1250 | 4 |
| sensör, iyileştirme açık | 0.057 | [-2.030, 1.190] | 1.0000 | 4 |
| ETKİLEŞİM (fark farkı) | 0.722 | [-1.750, 1.680] | 0.8750 | 4 |

## Durmada hedef kestirim hatası [m]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 1.340 | 0.750 | 2.570 |
| ideal/açık | 3.525 | 1.090 | 5.090 |
| gerçekçi/kapalı | 1.780 | 0.750 | 2.130 |
| gerçekçi/açık | 2.905 | 1.350 | 5.150 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | 1.807 | [0.340, 2.890] | 0.1250 | 4 |
| iyileştirme, gerçekçi kolda | 1.468 | [-0.580, 3.520] | 0.3750 | 4 |
| sensör, iyileştirme kapalı | 0.035 | [-0.940, 1.380] | 1.0000 | 4 |
| sensör, iyileştirme açık | 0.253 | [-3.400, 1.590] | 0.8750 | 4 |
| ETKİLEŞİM (fark farkı) | 0.383 | [-3.470, 1.000] | 0.8750 | 4 |

## Gerçek zaman çarpanı [—]

| hücre | medyan | min | maks |
|---|---|---|---|
| ideal/kapalı | 0.900 | 0.854 | 0.927 |
| ideal/açık | 0.906 | 0.895 | 0.924 |
| gerçekçi/kapalı | 0.893 | 0.891 | 0.894 |
| gerçekçi/açık | 0.893 | 0.824 | 0.896 |

| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |
|---|---|---|---|---|
| iyileştirme, ideal kolda | 0.007 | [-0.003, 0.041] | 0.2500 | 4 |
| iyileştirme, gerçekçi kolda | 0.001 | [-0.070, 0.003] | 1.0000 | 3 |
| sensör, iyileştirme kapalı | -0.004 | [-0.036, 0.039] | 1.0000 | 3 |
| sensör, iyileştirme açık | -0.025 | [-0.092, 0.001] | 0.2500 | 4 |
| ETKİLEŞİM (fark farkı) | -0.029 | [-0.078, 0.003] | 0.3750 | 4 |

