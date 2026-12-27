# Hata bütçesi — ideal (n=10 koşu)

Koşular: t1, t2, t3, t4, t5, t6_rtf_abort_haric, t7, t8, t9, t10 (10 koşu, 254 tespit karesi). 
Üreten: `analiz/butce.py`. Medyan irtifa 99.8 m, medyan |yanal ofset| 18.1 m, köşe hatası RMS 1.27 px.

## Tablo — kare başına yatay konum hatasına RMS katkı [m]

| Kaynak | RMS katkı [m] |
|---|---|
| Kamera + tespit | 0.06 |
| Yaw | 0.68 |
| Pitch | 1.10 |
| Roll | 0.57 |
| Düşey konum | 0.01 |
| Yatay konum | 0.45 |
| Zemin düzlemi varsayımı | 0.02 |
| **Bileşenlerin kareköklü toplamı** | **1.49** |
| **Ölçülen toplam hata** | **1.16** |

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
| pitch | +1.002 | 1.0000 | 0.004 |
| roll | +1.005 | 0.9999 | 0.005 |
| yaw (boylamasına) | +0.996 | 0.9999 | 0.004 |
| yaw (yanal) | +1.010 | 0.9996 | 0.007 |
| düşey konum (boyl.) | +0.998 | 0.9997 | 0.000 |
| düşey konum (yanal) | +1.000 | 1.0000 | 0.000 |
| yatay konum (boyl.) | +1.000 | 1.0000 | 0.000 |
| yatay konum (yanal) | +1.000 | 1.0000 | 0.000 |

## Geometrik model regresyonu (ölçülen toplam hataya)

* **yalnız tutum, boylamasına**: R² = 0.834, artık σ = 0.38 m, n = 254; katsayılar pitch=+0.796, yaw=+1.101
* **yalnız tutum, yanal**: R² = 0.975, artık σ = 0.08 m, n = 254; katsayılar roll=+0.988, yaw=+1.078
* **tutum + konum, boylamasına**: R² = 0.997, artık σ = 0.05 m, n = 254; katsayılar pitch=+1.007, yaw=+1.000, poz_d=+6.386, poz_yatay=+1.003
* **tutum + konum, yanal**: R² = 0.989, artık σ = 0.05 m, n = 254; katsayılar roll=+0.986, yaw=+1.027, poz_d=+3.976, poz_yatay=+1.778

Model: `e_boylamasına ~ b·h·δpitch·sec²θ_along + b·(−lat·δyaw)` (+ konum terimleri),
`e_yanal ~ b·h·δroll·sec²θ_lat + b·(along·δyaw)` (+ konum terimleri). Katsayıların 1'e
yakınlığı geometrik türetmenin doğruluğunu, R² ise modelin açıkladığı varyansı gösterir.
