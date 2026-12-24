# Makale Uçuşları Raporu — İdeal 10 + Gerçekçi 10 Tohum ve 16 Aralık Setiyle Karşılaştırma

*Rapor tarihi: 2026-12-24 · Uçuşlar: 2026-12-23 16:38 – 2026-12-24 02:13, Yusuf'un bilgisayarı · Gazebo Harmonic + PX4
v1.17.0 SITL + ROS 2 Jazzy · başsız, GPU ·
Karşılaştırılan set: [16 Aralık, Muhammet'in bilgisayarı, 6 tohum](../../../test/iyilestirme_2026-12-16/rapor/rapor.md)*

## Özet

- **Makaledeki 10 gerçekçi uçuşun tamamı bu settendir.** 16 Aralık'ın 6 uçuşu bu 10'un içinde değildir; ideal
  (`GERCEKCI=0`) uçuşlar da ayrı tutulmuştur. İki setin sayıları bu yüzden aynı değildir.
- **Dalış geçişi belirgin iyileşti:** gerçekçi modda medyan 2,56 m → **0,14 m**. İki set arasında dalış koduna yanal
  düzeltme ve dalış İHA'sı için kalkış noktası düzeltmesi eklendi (§1).
- **Hedef koordinatı iyileşti denemez:** son rapor hatası aynı 6 tohumda 2,35 m → 2,05 m, 10 tohumda 1,83 m. Keşif
  ayarları aynı; fark uçuştan uçuşa değişen gürültünün içinde kalıyor.
- **σ95 kapsaması düştü:** %99,9 → **%79,7**. Kaybın neredeyse tamamı iki uçuştan (tohum 4 ve 7) geliyor; bu
  uçuşlarda hata 5 m'yi geçti. ≥ %95 şartı bu sette **sağlanmıyor**.
- **Tamamlanma düştü:** gerçekçi 8/10, ideal 9/10 (16 Aralık: 6/6). Üç eksik uçuşun ikisi benzetim hızının (RTF)
  düşmesinden, biri keşif İHA'sının yer algılamasından (§5).
- Çarpma, devrilme, engel payı ihlali ve sahte tespit yok.

## 1. İki set arasında ne farklı?

| | 16 Aralık (Muhammet) | 23–24 Aralık (bu set) |
|---|---|---|
| Uçuş | 6 gerçekçi (tohum 1–6) | 10 ideal + 10 gerçekçi (tohum 1–10) |
| Mod | `GERCEKCI=1 IYILESTIRME=1` | aynı + `YANAL=1`; ideal kol `GERCEKCI=0`, iyileştirmeler kapalı |
| Keşif ayarları (boresight, `--home-latlon`, bias σ'ları, dedektör ön ayarı) | — | **aynı** (`ayarlar_gorev.json` ile karşılaştırıldı) |
| Dalış İHA'sı kalkış noktası düzeltmesi | yok | **var** (`777c4ee`) |
| Dalışta kendi kamerasıyla yanal düzeltme, PnP | yok | **var** (`8353dfc`) |
| Marker konumu | tohuma bağlı | tohum 1–6'da aynı konumlar |
| GNSS / manyetometre gürültüsü | tohuma bağlı **değil** | tohuma bağlı **değil** |

**Aynı tohum neden aynı sonucu vermiyor?** Tohum yalnız marker'ın yerini belirler. GNSS sapması her uçuşta yeniden
çekilir. Örneğin tohum 1'de keşif İHA'sının ölçülen kuzey sapması altı gerçekçi uçuşta +0,87, +0,91, −0,60, +1,84,
−0,35 ve +0,95 m çıktı. Bu yüzden tohum tohum değil, medyanlar karşılaştırılmalıdır.

**Doğrulanamayan nokta:** Bu bilgisayardaki `~/bapp` (ArUco konum kestirimi) 22 Aralık'ta zip olarak indirilmiş, git
bilgisi yok. 16 Aralık'ta kullanılan sürümle aynı olup olmadığı denetlenemedi.

## 2. Gerçekçi mod karşılaştırması

Medyan [min – maks]. Orta sütun, 16 Aralık'la aynı 6 marker konumunu kullanır; en adil karşılaştırma odur.

| Ölçüt | 16 Aralık, tohum 1–6 | Bu set, tohum 1–6 | Bu set, tohum 1–10 (makale) |
|---|---|---|---|
| 19/19 fazı bitiren uçuş | 6/6 | 4/6 | 8/10 |
| Son LoRa raporu yatay hata [m] | 2,35 [1,75 – 3,22] | 2,05 [0,87 – 5,25] | 1,83 [0,51 – 5,36] |
| Son LoRa raporu σ95 [m] | 3,52 [3,43 – 5,00] | 3,48 [3,35 – 4,70] | 3,67 [3,32 – 4,70] |
| σ95 içinde kalan rapor | 1796/1798 (%99,9) | 1417/1706 (%83,1) | 2237/2807 (%79,7) |
| Son raporu σ95 içinde olan uçuş | 6/6 | 5/6 | 8/10 |
| Keşif tespit oranı | 106/113 (%93,8) | 128/144 (%88,9) | 214/230 (%93,0) |
| **Dalış gerçek yatay geçiş [m]** | **2,56 [0,52 – 2,89]** | **0,14 [0,03 – 2,44]** | **0,14 [0,03 – 2,44]** |
| Geçişi 1 m'nin altında olan uçuş | 1/6 | 5/6 | 8/10 |
| Dalış gerçek dip irtifa [m] | 11,52 [10,61 – 11,87] | 11,40 [10,91 – 11,59] | 11,21 [9,95 – 11,59] |
| İki İHA min. 3B ayrım [m] | 148 [121 – 272] | 198 [132 – 275] | 213 [132 – 275] |
| Keşif İHA engel payı [m] | 68,0 [64,7 – 70,8] | 65,8 [60,3 – 70,3] | 67,9 [60,3 – 70,3] |
| Keşif iniş sapması [m] | 21,2 [15,8 – 137,3] | 37,4 [28,0 – 109,4] | 38,6 [28,0 – 109,4] |
| Sahte tespit | 0 | 0 | 0 |

### 2.1 Uçuş başına

"Kayma": dalış sırasında kameranın hedefe uyguladığı yanal düzeltme.

| Tohum | Sonuç | Son rapor hata [m] | σ95 [m] | n_obs | Keşif tespit | Dalış okuma | Kayma [m] | Geçiş [m] | Dip [m] | Keşif iniş [m] | 16 Aralık: hata / geçiş [m] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | keşif inişi yok, 17/19 | 2,28 | 3,35 | 28 | 28/29 | 22 | −0,06 | **0,13** | 11,59 | 40,0 | 1,79 / 1,81 |
| 2 | TAMAM | 2,51 | 3,40 | 24 | 24/38 | 23 | +2,64 | **0,03** | 10,91 | 67,1 | 2,28 / 2,65 |
| 3 | TAMAM | 1,82 | 3,54 | 32 | 32/32 | 17 | −2,31 | **0,14** | 11,58 | 34,7 | 1,75 / 0,52 |
| 4 | TAMAM | **5,25** | 4,70 | 6 | 6/6 | 9 | 0 (uygulanmadı) | **2,44** | 11,08 | 28,0 | 3,04 / 2,82 |
| 5 | dalış İHA dönüşte Hold, 16/19 | 0,87 | 4,18 | 6 | 6/7 | 22 | −0,46 | **0,15** | 11,50 | 109,4 | 3,22 / 2,89 |
| 6 | TAMAM | 1,30 | 3,42 | 32 | 32/32 | 19 | −0,16 | **0,12** | 11,30 | 33,7 | 2,42 / 2,48 |
| 7 | TAMAM | **5,36** | 4,26 | 12 | 12/12 | 17 | +2,34 | **1,75** | 10,66 | 42,2 | — |
| 8 | TAMAM | 1,84 | 3,88 | 25 | 25/25 | 19 | −2,35 | **0,04** | 11,52 | 31,1 | — |
| 9 | TAMAM | 1,42 | 3,80 | 28 | 28/28 | 19 | −1,57 | **0,08** | 11,13 | 49,4 | — |
| 10 | TAMAM | 0,51 | 3,32 | 21 | 21/21 | 26 | −0,38 | **0,80** | 9,95 | 37,2 | — |

![Tohum bazında](kars3_tohum_bazinda.png)

*Bu setin iki kolu: ideal ve iyileştirilmiş gerçekçi, tohum başına.*

## 3. İdeal mod karşılaştırması

16 Aralık'ta ideal uçuş yapılmadı; karşılık
[15 Aralık ideal setidir](../../../test/gorev_tam_rapor_2026-12-15/rapor/rapor.md) (6 tohum, Muhammet'in bilgisayarı).

| Ölçüt (medyan [min – maks]) | 15 Aralık ideal, tohum 1–6 | Bu set ideal (n = 9) |
|---|---|---|
| Son LoRa raporu yatay hata [m] | 0,48 [0,28 – 0,86] | 0,75 [0,55 – 2,56] |
| σ95 içinde kalan rapor | 1773/1773 (%100) | 2317/2610 (%88,8) |
| Dalış gerçek yatay geçiş [m] | 0,22 [0,06 – 0,97] | 0,74 [0,14 – 1,72] |
| Keşif tespit oranı | 143/145 (%98,6) | 226/238 (%95,0) |

- **İdeal sonuçlar bu sette daha kötü.** Kalkış bekleme noktası 16 Aralık'ta (0, 300)'e taşındı ve ilk tespit medyanı
  232 s'den 156 s'ye indi. Kalkış sonrası yön (yaw) hatasının henüz sönmediği döneme denk gelmesi olası bir nedendir;
  **sınanmadı**.
- **İdeal kolda n = 9:** tohum 6'nın dalışı iptal olduğu için çıkarıldı. Keşif raporu geçerliydi (hata 1,91 m,
  σ95 1,68 m). O raporlar katılırsa ideal kapsama %88,8 değil **%79,9** olur (2318/2902).
- **İdeal geçişin (0,74 m) gerçekçiden (0,14 m) kötü olması hata değil:** yanal düzeltme yalnız gerçekçi kolda
  açıktı. İki kolun yazılım ayarı aynı olmadığından fark yalnız sensör hatasına bağlanamaz.

## 4. Neden böyle çıktı?

### 4.1 Dalış geçişi
16 Aralık raporu, geçişin dalış eksenine dik hatadan kaynaklandığını bulmuştu. Dalış İHA'sı artık son bölümde
marker'ı kendi burun kamerasıyla görüp hedefi yana kaydırıyor. Etki, yalnız bu özellik açılıp kapatılarak aynı 6
tohumda ayrıca ölçüldü ([ayrıntı](../asama2b_dalis_yanal_duzeltme_2026-12-23.md)): kapalı **1,46 m** (n = 5; keşif
inişi bitmeyen tohum 4 dahil edilirse 1,59 m), açık **0,40 m** (n = 6).

Düzeltmenin yetmediği iki uçuş:
- **Tohum 4 (2,44 m):** yalnız 9 kare okundu, kalite eşiğini geçen okuma oluşmadı; düzeltme hiç uygulanmadı.
- **Tohum 7 (1,75 m):** +2,34 m düzeltme uygulandı ama yetmedi. Keşif raporu hatası zaten 5,36 m'ydi.

### 4.2 σ95 kapsaması
Tohum 4 ve 7'de raporların **hiçbiri** σ95 içinde değil (0/288 ve 0/281). Diğer 8 uçuşta 2237/2238 rapor içeride.
İki uçuşta hata doğu yönünde yaklaşık −5,2 m ve gözlem sayısı az (6 ve 12). Marker tarama şeridinin kenarında
görülünce yön hatası konuma daha çok yansıyor. 16 Aralık raporu σ ayarlarının değiştirilmemesini önermişti; bu setle
o karar **yeniden değerlendirilmeli**.

### 4.3 Keşif inişi
PX4 rüzgârı yine görmedi (ayarlı 4 m/s, kestirim ~1 m/s). Tohum 2 ve 5'te 270° iniş yönü seçildi ve en uzak iki iniş
bunlar oldu (67 ve 109 m). 16 Aralık'taki 137 m'lik iniş de aynı yöndeydi. Bu sorun açık.

## 5. Tamamlanmayan uçuşlar

| Uçuş | Ne oldu? | İstatistikte mi? |
|---|---|---|
| Gerçekçi tohum 1 | Keşif İHA'sı indi, ama PX4 "indi / kalktı" arasında gidip geldi ve motor kapatılmadı | Evet; dalış bu hatadan önce tamamlanmıştı |
| Gerçekçi tohum 5 | Dönüşte RTF 0,465'e düştü (eşik 0,5), dalış İHA'sı Hold'a alındı | Evet; dalış tamamlanmıştı. Dalış iniş sapması (221 m) gerçek bir iniş değildir |
| İdeal tohum 6 | Dalış girişinde RTF 0,439'a düştü, dalış hedefe 172 m kala iptal edildi | Hayır; veri [`t6_rtf_abort_haric`](../../../test/makale_2026-12-23/ideal/t6_rtf_abort_haric) altında |

RTF düşüşleri bu bilgisayara özgü görünüyor: 16 Aralık uçuşlarında en düşük RTF 0,79'du. 16 Aralık'ın 6/6'sı da ilk
denemede değildi: tohum 3 kalkışta başarısız olmuş, düzeltmeden sonra yeniden koşulmuştu.

Ayrıca 23 Aralık gecesi 14 uçuş simülasyon açılmadan `BASLATMA BASARISIZ` verdi. Nedeni ROS'un kabukta önceden
yüklenmesiydi. Hiçbiri havalanmadı; aynı tohumlar (4–10) yeniden koşuldu. Kayıt:
[`calistir.log`](../../../test/makale_2026-12-23/calistir.log).

## 6. Sınırlar

- n küçük (6, 9, 10); sonuçlar betimleyicidir, istatistiksel anlamlılık testi yapılmadı.
- İki set farklı bilgisayarda ve farklı kod sürümüyle koştu. Dalıştaki kazanç için asıl kanıt §4.1'deki aç/kapa
  ölçümüdür, setler arası fark değil.
- Hata modeli değerleri varsayımdır. Kuzey ve doğu GNSS sapmaları bağımsız değildir: Gazebo ikisine aynı değeri
  uygular, sapma hep kuzeydoğu–güneybatı doğrultusundadır (`gercekci_model.py`).
- `--home-latlon` simde kusursuz doğru bir kalkış noktasıdır; gerçekte ölçüm hatası eklenir.
- Diğer açık konular: [`acik.md`](acik.md).

## 7. Veriler ve yeniden üretim

| İçerik | Yer |
|---|---|
| Ham uçuş çıktıları | [`test/makale_2026-12-23/`](../../../test/makale_2026-12-23) (`ideal/`, `gercekci/`) |
| Uçuş başına tüm ölçütler | [`kosular.csv`](kosular.csv) |
| İdeal – gerçekçi tabloları | [`karsilastirma.md`](karsilastirma.md) |
| Ayrıntılı tablolar | [`gercekci/tablolar.md`](gercekci/tablolar.md), [`ideal/tablolar.md`](ideal/tablolar.md) |
| Yöntem | [`yontem.md`](yontem.md) |

PX4 uçuş kayıtları (`*.ulg`) git'te yoktur; bu setinkiler yalnız Yusuf'un bilgisayarındadır.

```bash
cd ~/sim/iha_sim_v2          # ROS'u önceden source ETME
SEEDS="1 2 3 4 5 6 7 8 9 10" bash test/makale_2026-12-23/calistir.sh   # 20 uçuş, ~3 saat
bash test/makale_2026-12-23/paket.sh                                   # CSV, tablolar, şekiller
```
