# GNSS hata serisi — gercekci

Üreten: `analiz/gnss_gezinme.py` (pencere 20 s). Ölçülen büyüklük:
`vehicle_gps_position` (NavSat'ın PX4'e verdiği konum) − `vehicle_global_position_groundtruth`.

| Kayıt | süre [s] | yatay sabit bias [m] | kuzey σ [m] | doğu σ [m] | **yumuşatılmış yatay σ [m]** | yumuşatılmış tepe K/D [m] | EKF yatay medyan [m] |
|---|---|---|---|---|---|---|---|
| 22_01_46.ulg | 378 | 0.00 | 0.30 | 0.21 | **0.009** | 0.042 / 0.031 | 0.60 |

**Okuma kılavuzu.** Yumuşatılmış σ sütunu ayırt edicidir: ortalama (sabit bias) çıkarıldıktan
sonra kalan serinin 20 s'lik hareketli ortalamasının standart sapması.
σ = 0,7 m, τ = 300 s'lik bir Gauss-Markov gezinmesi çalışıyor olsaydı bu sütun 0,1 m'nin çok
üstünde (durağan değer σ·√(τ/2) mertebesinde) olurdu. Yalnız beyaz gürültü varsa, σ_beyaz'ın
pencere örnek sayısının kareköküne bölümü kadar (0,1 m'nin çok altında) kalır.
