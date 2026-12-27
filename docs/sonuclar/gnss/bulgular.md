# GNSS hata modeli — gerçekte ne uygulanıyor? (ölçüm + kaynak kodu)

Tarih: 2026-12-28. Üreten: `analiz/gnss_gezinme.py` (PX4 .ulg) + `geo_ref.json` ↔ senaryo orijini karşılaştırması.
Veri: `rootfs/0/log/2026-12-27/22_01_46.ulg` (gerçekçi sensör, 378 s, 11 335 GPS örneği, 30 Hz) ve
`22_09_50.ulg` (ideal sensör, denetim); ayrıca `test/makale_2026-12-23` 10'ar koşu.

Makale Tablo III'te GNSS dört satırla tarif ediliyor: sabit bias 1,0 ± 0,5 m, gezinme (Gauss–Markov)
σ = 0,7 m / τ = 300 s, beyaz gürültü σ = 0,3 m, düşey = yatayın 1,5 katı. **Dördünün ikisi fiilen
çalışmıyor ya da tarif edildiği gibi çalışmıyor.** Ayrıntı aşağıda.

## 1. Gezinme (Gauss–Markov) HİÇ uygulanmıyor — kanıt iki yönlü

**Kod.** `gz-sensors8/src/NavSatSensor.cc`, `NavSatSensor::Update` gürültüyü TEK argümanla uyguluyor:

```cpp
this->SetLatitude(GZ_DTOR(iter->second->Apply(this->Latitude().Degree())));
this->SetLongitude(GZ_DTOR(iter->second->Apply(this->Longitude().Degree())));
```

`Noise::Apply`'ın imzası ise `double Apply(double _in, double _dt = 0.0);`
(yerelde doğrulandı: `/usr/include/gz/sensors8/gz/sensors/Noise.hh:95`). `GaussianNoiseModel::ApplyImpl`
dinamik bias dalını `dynamicBiasStdDev > 0 && dynamicBiasCorrTime > 0 && _dt > 0` koşuluna bağlıyor.
`_dt` her zaman 0 olduğundan **dal hiç çalışmaz**; `dynamic_bias_stddev` ve
`dynamic_bias_correlation_time` NavSat için ölü parametrelerdir. (Sabit bias, aynı fonksiyonda
`output = _in + bias + whiteNoise` ile KOŞULSUZ eklenir — yani bias yaşar, yalnız gezinmez.)

**Ölçüm.** Hata serisinden ortalama çıkarıldıktan sonra 20 s'lik hareketli ortalamanın standart sapması:

| Kol | kuzey σ [m] | doğu σ [m] | düşey σ [m] | yumuşatılmış yatay σ [m] |
|---|---|---|---|---|
| gerçekçi | 0,303 | 0,207 | 0,457 | **0,014** |
| ideal (denetim) | 0,022 | 0,015 | 0,033 | 0,005 |

Yapılandırılan gezinme çalışıyor olsaydı bu sütun **metre mertebesinde** olurdu; 0,014 m, 20 s'de
ortalanan beyaz gürültünün beklenen artığıdır (0,3/√600 ≈ 0,012 m). Gezinme yok.

**Ek bulgu — parametrenin kendisi de yanlış ölçekte.** Gauss–Markov özyinelemesinde durağan standart
sapma `dynamic_bias_stddev · √(τ/2)`'dir. Yazılan 0,7 m ile τ = 300 s, çalışsaydı **0,7·√150 ≈ 8,6 m**
durağan gezinme üretirdi — amaçlanan 0,7 m için yazılması gereken değer 0,7/√150 ≈ **0,057 m**'dir.
Yani bu satır iki kez hatalı: hiç uygulanmıyor, ve uygulansaydı 12 kat büyük olurdu.

## 2. Beyaz gürültü uygulanıyor — ve doğu bileşeni cos(enlem) ile küçülüyor (ölçüldü)

SDF'e yazılan yatay `stddev` = 2,69493e-06 **derece** (= 0,3 m / 111 320). Ölçülen kuzey σ = 0,303 m,
**tam isabet**. Doğu σ = 0,207 m; oran 0,207/0,303 = **0,683**, cos(47,398°) = **0,677**. Makalenin
Bölüm IV'te sözünü ettiği derece/metre tuzağı böylece **nicel olarak doğrulanmıştır**: gürültü ve bias
enlem–boylama derece cinsinden eklendiği için doğu yönündeki hata sistematik olarak %32 küçüktür.
Sonuç, hata bütçesinde yön asimetrisidir ve makalede raporlanmamıştır.

## 3. Sabit bias uygulanıyor, ama Tablo III'teki değerle DEĞİL

**Yöntem uyarısı (önemli).** `vehicle_gps_position − vehicle_global_position_groundtruth` serisi sabit
biası ÖLÇEMEZ: PX4'ün gerçek küresel konumu EKF orijinine göre kurulur, orijin de GPS'ten alındığı için
sabit bileşen farkta sadeleşir (ölçülen ortalama 0,00 m bu yüzdendir, bias yok diye değil).
Sabit biasın zincire GİRDİĞİ yer EKF orijinidir; doğru ölçüm `geo_ref.json` ↔ senaryodaki gerçek
kalkış noktası karşılaştırmasıdır:

| Tohum | ideal yatay [m] | gerçekçi yatay [m] | gerçekçi düşey [m] |
|---|---|---|---|
| t1 | 0.02 | 0.40 | -0.74 |
| t2 | 0.01 | 0.15 | -3.36 |
| t3 | 0.01 | 0.58 | +0.03 |
| t4 | 0.01 | 0.48 | -2.42 |
| t5 | 0.04 | 0.39 | +1.85 |
| t7 | 0.03 | 0.29 | -0.44 |
| t8 | 0.02 | 0.15 | -2.59 |
| t9 | 0.04 | 0.27 | +1.97 |
| t10 | 0.02 | 0.65 | -1.48 |
| **medyan** | **0.02** | **0.39** | **1.85** (mutlak) |

İdeal kolda orijin pratik olarak kusursuz (0,01–0,04 m). Gerçekçi kolda yatay orijin biası
0,15–0,65 m, medyan 0,39 m; düşey bileşen 0,03–3,36 m. **Tablo III 1,0 ± 0,5 m diyor; gerçekleşen
yatay değer bunun yaklaşık üçte biri.** Nedeni EKF'nin orijini tek bir GPS örneğinden değil, ön kontrolden
geçen bir pencereden kurması ve diğer sensörlerle birlikte füzyonlamasıdır. Makalede **yapılandırılan
değil ölçülen değer** raporlanmalıdır.

## 4. Bunun hata bütçesine bağlanması

Ölçülen orijin biası, `docs/sonuclar/butce/karsilastirma.md`'deki iki satırı açıklıyor:

* **Zemin düzlemi varsayımı** ideal 0,02 m → gerçekçi 0,63 m. Kaynağı ölçüldü: gerçekçi kolda EKF
  orijininin irtifası 0,03–3,36 m kayık; zincir zemini orijin irtifasında varsaydığı için hata
  `Δh·tanθ` ile yatay konuma döner. Bu terim makalenin bütçesinde hiç yok, payı kameraya yazılmıştı.
* **Yatay konum katkısı** gerçekçi kolda 0,07 m: `--home-latlon` orijin biasını gideriyor, kalan
  0,39 m'lik orijin sapması hedefe geçmiyor. Bu, makalenin iddiasını doğruluyor.

## 5. İdeal koldaki 0,45 m yatay konum katkısı bir ÖLÇÜM ARTEFAKTIDIR

Makale (Bölüm VI-C) ideal koldaki 0,45 m'yi "tohum 5'te kalkış noktası düzeltmesi açık olmadığından
EKF orijini kayık kurulmuştur" diye açıklıyor. **Ölçüm bunu desteklemiyor.**

| Kanıt | Değer |
|---|---|
| ideal t5 EKF orijin biası (`geo_ref.json` ↔ senaryo orijini) | **0,04 m** (diğer tohumlar 0,01–0,04 m) |
| ideal t5 kare başına yatay konum hatası, medyan | **1,54 m**, tamamı boylamasına (−1,54 along, +0,03 lat) |
| ideal t5 zaman hizası taraması (`aruco_degerlendir.py`) | **−110 ms**; bu gecikmeyle medyan fark 1,54 → **0,20 m** |
| diğer 19 koşu | +0 ms (en çok ±10 ms) |

Yani tohum 5'te orijin doğru; PX4 saati ile Gazebo gerçek pozu arasında **110 ms'lik bir hizasızlık**
var. ~14 m/s'de 110 ms = 1,54 m — ölçülen hatanın tamamı. Değerlendirme betiği bunu zaten tespit edip
raporlamış, makale ise orijin biası sanmış.

**Bütçeye etkisi (ideal kol):**

| Alt küme | kare | kamera | yaw | pitch | roll | düşey K | yatay K | zemin | ölçülen toplam |
|---|---|---|---|---|---|---|---|---|---|
| tümü (n=10) | 254 | 0,06 | 0,68 | 1,10 | 0,57 | 0,01 | **0,45** | 0,02 | 1,16 |
| t5 hariç (n=9) | 224 | 0,06 | 0,69 | 0,94 | 0,54 | 0,01 | **0,10** | 0,02 | 1,14 |
| t5 + t6 hariç (n=8) | 195 | 0,06 | 0,74 | 0,49 | 0,58 | 0,01 | **0,04** | 0,02 | 0,96 |

Zaman hizası bozuk iki koşu çıkarıldığında ideal kolun yatay konum katkısı 0,45 → 0,04 m'ye,
toplam hata 1,16 → 0,96 m'ye iniyor ve kalan hatanın **tamamı tutum** oluyor (yaw 0,74, roll 0,58,
pitch 0,49). Makalenin ana tezi bu temizlikle **güçleniyor**, zayıflamıyor.

**Metodolojik sonuç (makaleye yazılmaya değer).** 110 ms'lik bir saat hizasızlığı, ölçmeye
çalıştığımız büyüklükle aynı mertebede (1,5 m) yapay bir konum hatası üretiyor. Benzetimde bile
kare zamanı ↔ durum kestirimi zamanı eşlemesi bir doğruluk kalemidir; gerçek donanımda (ayrı kamera
ve otopilot saatleri) baskın kalem olabilir. Her koşu için zaman hizası taraması raporlanmalıdır.

## 6. Makaleye ne yazılmalı

1. Tablo III'ün "GNSS gezinme" satırı **kaldırılmamalı, düzeltilmeli**: "yazıldı, gz-sensors NavSat'ta
   `Apply` tek argümanla çağrıldığı için (`_dt = 0`) uygulanmadı" notuyla. Bu, makalenin (vi)
   katkısının en somut örneğidir; üstelik yazılan 0,7 m uygulansaydı durağan gezinme 8,6 m olurdu.
2. "GNSS sabit bias 1,0 ± 0,5 m" satırının yanına **ölçülen** orijin biası (medyan 0,39 m yatay,
   0,74–3,36 m düşey) konmalı; yapılandırılan ile gerçekleşen arasındaki fark açıkça yazılmalı.
3. cos(enlem) asimetrisi ölçülmüş olarak verilmeli (doğu/kuzey σ oranı 0,683 ↔ cos 47,4° = 0,677).
4. Sınırlılıklara eklenmeli: gerçekçi GNSS fiilen **sabit bias + beyaz gürültü**'dür, zamanla gezinen
   bileşen içermez; uzun görevlerde gerçek GNSS'ten iyimserdir.
5. Bölüm VI-C'deki "tohum 5 orijin" açıklaması **zaman hizası hatasıyla** değiştirilmeli; ideal kol
   bütçesi hem tümü hem temiz alt küme için verilmeli.
