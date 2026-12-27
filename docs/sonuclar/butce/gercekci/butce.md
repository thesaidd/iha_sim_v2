# Hata bütçesi — iyileştirilmiş gerçekçi (n=10 koşu)

Koşular: t1, t2, t3, t4, t5, t6, t7, t8, t9, t10 (10 koşu, 211 tespit karesi). 
Üreten: `analiz/butce.py`. Medyan irtifa 100.0 m, medyan |yanal ofset| 16.1 m, köşe hatası RMS 11.53 px.

## Tablo — kare başına yatay konum hatasına RMS katkı [m]

| Kaynak | RMS katkı [m] |
|---|---|
| Kamera + tespit | 0.69 |
| Yaw | 1.73 |
| Pitch | 1.29 |
| Roll | 1.13 |
| Düşey konum | 0.59 |
| Yatay konum | 0.07 |
| Zemin düzlemi varsayımı | 0.63 |
| **Bileşenlerin kareköklü toplamı** | **2.68** |
| **Ölçülen toplam hata** | **2.42** |

Doğrulama — sayısal tutarlılık (gerçek poz + ideal köşeler, işaret düzleminde kesişim): 0.0000 m, sıfır olmalı.
Doğrulama — bu betiğin yeniden hesapladığı toplam ile UÇUŞTA kaydedilen ray-cast arasındaki RMS fark: 0.0009 m, sıfır olmalı (aynı kod yolu).

Her satır, O KAYNAK TEK BAŞINA açılıp ışın-zemin kesişiminin yeniden koşulmasıyla ölçülmüştür
(gerçek poz Gazebo'dan). Bileşenler bağımsız değildir ve kesişim doğrusal olmadığından
kareköklü toplam ölçülen toplamla birebir eşit değildir.

## Geometrik duyarlılıkların tek tek sınanması

Her kaynak OAT ile yalıtılmış hatasına karşı KENDİ formülüyle uydurulur; katsayı 1'e yakınsa
geometrik türetme doğrudur. (Çok değişkenli uyumda h, along, lat bir geçiş içinde neredeyse
sabit olduğundan terimler eşdoğrusaldır; bu tablo o sorundan bağışıktır.)

| Kaynak | katsayı | R² | artık σ [m] |
|---|---|---|---|
| pitch | +1.018 | 0.9995 | 0.025 |
| roll | +1.027 | 0.9994 | 0.023 |
| yaw (boylamasına) | +0.989 | 0.9994 | 0.029 |
| yaw (yanal) | +1.027 | 0.9979 | 0.049 |
| düşey konum (boyl.) | +0.994 | 0.9998 | 0.004 |
| düşey konum (yanal) | +1.000 | 1.0000 | 0.000 |
| yatay konum (boyl.) | +1.000 | 1.0000 | 0.000 |
| yatay konum (yanal) | +1.000 | 1.0000 | 0.000 |

## Geometrik model regresyonu (ölçülen toplam hataya)

* **yalnız tutum, boylamasına**: R² = 0.896, artık σ = 0.35 m, n = 211; katsayılar pitch=+0.765, yaw=+1.079
* **yalnız tutum, yanal**: R² = 0.950, artık σ = 0.17 m, n = 211; katsayılar roll=+1.136, yaw=+1.166
* **tutum + konum, boylamasına**: R² = 0.931, artık σ = 0.35 m, n = 211; katsayılar pitch=+0.900, yaw=+1.154, poz_d=-0.761, poz_yatay=+7.803
* **tutum + konum, yanal**: R² = 0.962, artık σ = 0.16 m, n = 211; katsayılar roll=+1.116, yaw=+1.111, poz_d=+0.082, poz_yatay=+1.666

Model: `e_boylamasına ~ b·h·δpitch·sec²θ_along + b·(−lat·δyaw)` (+ konum terimleri),
`e_yanal ~ b·h·δroll·sec²θ_lat + b·(along·δyaw)` (+ konum terimleri). Katsayıların 1'e
yakınlığı geometrik türetmenin doğruluğunu, R² ise modelin açıkladığı varyansı gösterir.
