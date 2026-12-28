# Hata bütçesi — makale Tablo VI'nın bağımsız yeniden üretimi

Üreten: `analiz/butce.py` (2026-12-28). Veri: `test/makale_2026-12-23/{ideal,gercekci}` (10'ar tohum).
Kare sayısı: ideal 254, gerçekçi 211 (makale: 254 / 214).

**İki doğrulama geçti.** (1) Gerçek poz + ideal köşeler, işaret düzleminde kesiştirildiğinde hata
0.0000 / 0.0000 m — sayısal tutarlılık tam.
(2) Bu betiğin yeniden hesapladığı toplam ile UÇUŞTA kaydedilen ray-cast arasındaki RMS fark
0.0009 / 0.0009 m — yani betik uçuş kod yolunu birebir yeniden üretiyor.

## Tablo VI (yeni) — kare başına yatay konum hatasına RMS katkı [m]

| Kaynak | İdeal (makale) | İdeal (ölçülen) | Gerçekçi (makale) | Gerçekçi (ölçülen) |
|---|---|---|---|---|
| Kamera + tespit | 0.07 | 0.06 | 1.23 | 0.69 |
| Yaw | 0.68 | 0.68 | 1.72 | 1.73 |
| Pitch | 1.10 | 1.10 | 1.26 | 1.29 |
| Roll | 0.57 | 0.57 | 1.10 | 1.13 |
| Düşey konum | 0.01 | 0.01 | 0.59 | 0.59 |
| Yatay konum | 0.45 | 0.45 | 0.07 | 0.07 |
| Zemin düzlemi varsayımı | — | 0.02 | — | 0.63 |
| **Kareköklü toplam** | 1,48 | **1.49** | 2,76 | **2.68** |
| **Ölçülen toplam** | 1,16 | **1.16** | 2,41 | **2.42** |

## Bulgular

**1. İdeal kol birebir doğrulandı.** Altı satırın altısı da makaledeki değerle aynı (0,06≈0,07; 0,68; 1,10;
0,57; 0,01; 0,45) ve kare sayısı 254 ile tam eşleşiyor. Tablo VI uydurma değil; yalnız üreten betiği yoktu.

**2. Gerçekçi kolda bir yanlış atıf var.** Beş satır doğru (yaw 1,73≈1,72; pitch 1,29≈1,26; roll 1,13≈1,10;
düşey 0,59; yatay 0,07), ama **kamera + tespit 1,23 değil 0,69 m**. Aradaki fark, makalenin bütçesinde hiç
bulunmayan yedinci bir kaynaktır: **zemin düzlemi varsayımı, 0,63 m**. Zincir zemini EKF orijininin
irtifasında kabul eder; gerçekçi kolda GNSS düşey biası (yatayın 1,5 katı) orijin irtifasını kaydırdığı için
varsayılan düzlem ~1,5 m yanlıştır ve yatay hataya `Δh·tanθ` olarak döner. İdeal kolda aynı terim 0,02 m.
Yani makale, GNSS düşey biasının yol açtığı hatayı kameraya yazmıştı.

**3. Kamera terimi düzeltilince sonuç güçleniyor.** Gerçekçi kolda kamera + tespit 0,69 m ile yaw'ın (1,73)
beşte ikisi; üstelik bu 0,69 m'nin baskın kısmı dedektör gürültüsü değil, **kalan boresight hatasıdır**
(fiziksel 0,5°/0,5°/0,3°, kalibrasyonla düzeltilen 0,845°/0,396°/0°). Makalenin 'kamerayı iyileştirmek tek
başına yetmez' tezi, kendi tablosunun gösterdiğinden daha güçlüdür.

**4. Geometrik model doğrulandı.** Her kaynak kendi duyarlılık formülüne karşı tek tek uydurulduğunda
katsayılar iki kolda da +0,99…+1,03 ve R² ≥ 0,997. Bu, makalenin 'katsayılar birime yakın' ifadesinin
doğru kanıtıdır (çok değişkenli uyum bir geçiş içinde eşdoğrusaldır, katsayıları oradan okumak yanıltıcı).

## R² — model tanımı netleştirildi

Makale Öz'de 'yalnızca tutum hatalarından kurulan geometrik model', Bölüm VI-C'de 'tutum **ve konum**' diyor.
İkisi de hesaplandı:

| Model | Yön | İdeal R² | Gerçekçi R² |
|---|---|---|---|
| yalnız tutum | boylamasına | 0.834 | 0.896 |
| yalnız tutum | yanal | 0.975 | 0.950 |
| tutum + konum | boylamasına | 0.997 | 0.931 |
| tutum + konum | yanal | 0.989 | 0.962 |

Makalede bildirilen: ideal 0,998 / 0,985, gerçekçi 0,889 / 0,939. Ölçülen gerçekçi değerler
(0.896 / 0.950) makaledekine yakın; ideal koldaki fark model tanımından gelir.
Makalede **tek bir tanım** seçilmeli ve 'yalnız tutum' kullanılacaksa Bölüm VI-C düzeltilmelidir.
