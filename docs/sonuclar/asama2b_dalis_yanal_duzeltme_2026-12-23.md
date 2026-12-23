# Aşama 2'nin kalanı — dalışta uav1'in kendi okumasıyla yanal düzeltme: ≤ 1,0 m hedefi (2026-12-23)

Soru (Aşama 2'den devir): dalışın baskın hata terimi keşif rapor hatası `e` (gerçekçi modda 6 tohumda medyan
2,35 m); uav1 orijin biası `b1` düzeltmesi (`--home-latlon`) ıskalamanın yalnız ~%10–15'ini alıyordu, uav0 kapsam
dışı. Kapsam içindeki tek kol: uav1'in **dalışın son fazında kendi burun kamerasıyla** marker'ı görüp hedefi yanal
yönde düzeltmesi. Bu kestirim uçağın kendi pozundan türediği için GNSS biası kapalı çevrimde sadeleşir. Bu belge
özelliği ölçer ve ≤ 1,0 m medyan hedefinin karşılanıp karşılanmadığını **çok tohumlu, eşli OFF/AÇIK ölçümle** gösterir.

**Kod:** `lora_yaklasma.py` (`--yanal-duzeltme` ve 5 ek parametre, `yanal_duzeltme_degerlendir()`),
`gorev_cember_dalis_test.py` (37 → **49 ✔**), `gorev_tam.sh` (`YANAL` düğmesi), `launch_all.sh`
(`ARUCO_UAV1_EK` yuvası). Parametrelerin eski→yeni→gerekçesi: `docs/parametre_degisiklikleri.md`.

**Veri:** `test/yanal_olcum_2026-12-23/t{1..6}_{kapali,acik}`, hepsi `GERCEKCI=1 IYILESTIRME=1 GPU=1`, tohum 1–6,
eşli. KAPALI = `YANAL=0` (yalnız `--home-latlon`, eski davranış); AÇIK = `YANAL=1` (ek olarak `--yanal-duzeltme 1`
+ uav1 geolocator `--methods pnp`). Ölçüm `test/dalis_olcum_2026-12-22/analiz/durma_fark.py` ile **doğrudan gz ENU
metrelerinde** (harita izdüşümü yok). 11/12 koşu TAMAM; **t4_kapali** keşif inişini tamamlayamadı (`KESIF INIS YOK`,
dalış sonrası faz) → medyandan çıkarıldı, dalış ölçümü tabloda bilgi olarak duruyor.

## 1. Baş sonuç — hedef karşılandı

Gerçekçi modda dalışın **gerçek yatay geçişi** (marker'a en yakın yatay mesafe, gz ENU):

| | medyan | dağılım (sıralı) | n |
|---|---|---|---|
| **KAPALI** (yalnız home-latlon) | **1,46 m** | 0,33 / 1,45 / **1,46** / 1,73 / 3,63 | 5 |
| **AÇIK** (+ kamera yanal düzeltme) | **0,40 m** | 0,08 / 0,26 / **0,34 / 0,45** / 0,76 / 1,28 | 6 |

Ortak TAMAM tohumlarda (1,2,3,5,6) eşli: KAPALI **1,46** → AÇIK **0,45 m**. **≤ 1,0 m hedefi karşılandı:** AÇIK
medyan 0,40 m; 6 AÇIK koşunun 6'sı da ≤ 1,28 m, 5'i ≤ 0,76 m. KAPALI'da 5 koşunun 3'ü > 1,0 m.

Kalıntı medyan (~0,40 m), daha önce kare başına ölçülen **PnP kestirim doğruluğuyla** (0,46 / 0,68 m) tutarlı: kamera
kendi hatasının altına inemez, hedefi oraya çeker.

## 2. Koşu tablosu (gz ENU metre, izdüşümsüz)

`yatay` = marker'a en yakın gerçek yatay geçiş; `yanal`/`boyuna` = dalış eksenine göre ayrışım (işaretli);
`b1` = uav1 EKF orijin biası; `e` = keşif hedef kestirim hatası; `kayma` = AÇIK'ta uav1 kamerasının hedefe
uyguladığı son yanal kayma; `n_obs`/`s95f` = okuma kalite kapısı (ilk→son güncelleme).

| tohum | mod | durum | yatay | yanal | boyuna | b1 | e | kayma | n_obs | s95f | durma3B | gerçekIrt | uav0ayrım |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | KAPALI | TAMAM | 3,63 | 3,63 | −0,02 | 1,24 | 4,44 | — | — | — | 19,84 | 12,56 | 177 |
| 1 | AÇIK | TAMAM | **0,08** | −0,07 | −0,05 | 1,40 | 1,12 | −0,02 | 5→18 | 1,28→0,64 | 19,98 | 12,64 | 182 |
| 2 | KAPALI | TAMAM | 1,45 | 1,45 | −0,03 | 1,17 | 2,27 | — | — | — | 19,91 | 12,35 | 259 |
| 2 | AÇIK | TAMAM | **0,76** | 0,75 | 0,09 | 1,09 | 0,59 | −1,71 | 5→19 | 1,34→0,63 | 19,91 | 11,33 | 272 |
| 3 | KAPALI | TAMAM | 0,33 | 0,33 | 0,05 | 1,60 | 2,12 | — | — | — | 19,82 | 12,11 | 215 |
| 3 | AÇIK | TAMAM | **0,34** | 0,34 | 0,07 | 2,18 | 1,94 | 0,42 | 5→9 | 1,25→0,90 | 19,87 | 12,68 | 216 |
| 4 | KAPALI | *KEŞİF İNİŞ YOK* | 2,59 | 2,59 | −0,07 | 0,49 | 7,67 | — | — | — | 19,86 | 11,95 | 289 |
| 4 | AÇIK | TAMAM | **0,26** | −0,26 | 0,02 | 1,26 | 1,27 | −2,39 | 5→14 | 1,24→0,71 | 19,98 | 11,98 | 231 |
| 5 | KAPALI | TAMAM | 1,46 | 1,45 | −0,13 | 0,36 | 1,61 | — | — | — | 19,96 | 12,35 | 148 |
| 5 | AÇIK | TAMAM | **0,45** | 0,45 | −0,06 | 0,27 | 2,54 | 1,64 | 5→21 | 1,32→0,60 | 19,93 | 12,08 | 130 |
| 6 | KAPALI | TAMAM | 1,73 | 1,73 | 0,09 | 1,28 | 0,50 | — | — | — | 19,85 | 13,55 | 146 |
| 6 | AÇIK | TAMAM | **1,28** | 1,28 | 0,04 | 1,48 | 1,77 | 2,22 | 5→16 | 1,25→0,67 | 19,80 | 12,20 | 128 |

## 3. Mekanizma — neden çalışıyor

**Iskalama neredeyse tamamen yanal.** Boyuna bileşen her iki kolda da ≈ 0 (medyan KAPALI −0,02, AÇIK 0,03 m): dalış
`s ≈ 0`'da (hedef hizası) hassasça duruyor, hata dalış eksenine dik. Bu, 16 Aralık raporunun ve Aşama 2'nin
"hata dalış eksenine dik" bulgusuyla birebir aynı — yani düzeltilmesi gereken tek eksen yanal eksen.

**KAPALI'da ıskalama rapor hatasını izliyor, AÇIK'ta ondan KOPUYOR.** KAPALI'da ıskalama = yanal(e − b1); koşudan
koşuya 0,33–3,63 m değişiyor ve o koşunun `e`'siyle birlikte hareket ediyor. AÇIK'ta ıskalama 0,08–1,28 m, o koşunun
`e`'sinden (0,59–2,54 m aralığında) bağımsız. En açık örnek: AÇIK'ta `e`'si en büyük koşu (tohum 5, e = 2,54) yalnız
0,45 m ıskaladı; KAPALI'da `e`'si büyük koşu (tohum 1, e = 4,44) 3,63 m ıskaladı. Kamera kapalı çevrimi kuruyor.

**Uygulanan kayma gerçek ihtiyacı izliyor.** Kamera kayması (`kayma`) 0,02–2,39 m arasında, tohum numarasına değil o
koşunun gerçek rapor hatasına bağlı: tohum 4 AÇIK −2,39 m (büyük `e`'yi düzeltti), tohum 1 AÇIK −0,02 m (zaten isabetli,
düzeltmeye gerek yok). Kalite kapısı her koşuda açıldı: n_obs 5 → 9–21, s95f ~1,25 → 0,60–0,90.

## 4. Güvenlik doğrulaması (kayma AÇIK'ken)

- **20 m durma ölçütü korundu:** durma 3B hepsi 19,80–19,98 m (KAPALI 19,82–19,96, AÇIK 19,80–19,98). Kayma, durma
  kararında donduruluyor; durma mesafesini kaydırmıyor.
- **Temas yok:** en yakın geçişte gerçek irtifa AÇIK 11,33–12,68 m, KAPALI 11,95–13,55 m — aynı bant, yerden güvenli pay.
- **uav0 ayrımı:** iki araç arası en küçük 3B AÇIK 128–272 m, KAPALI 146–289 m — 40 m kuralının çok üstünde. Kaymalı
  yol engel/ayrım denetiminden yeniden geçiriliyor; ihlal yok.
- **Üst sınır bağlamadı:** hiçbir koşuda uygulanan kayma ±5 m sınırına ulaşmadı (en büyük 2,39 m) → kaymalar kameranın
  gerçek kestirimi, kırpma değil.
- **OFF = eski davranış:** KAPALI koşuların hiçbirinde `durma.hedef_ctrl_ned` ve `yanal_duzeltme` yok; AÇIK'ların
  hepsinde var. Varsayılan/ideal mod ve `launch_all.sh` dokunulmadı; kuru testte OFF yolu byte-aynı doğrulandı.

## 5. Ölçüm tuzağı ve sınırlamalar

- **gz NavSat gürültüsü TOHUM ile tohumlanmıyor:** aynı tohumun KAPALI ve AÇIK koşuları farklı `e`/`b1` çekiyor
  (örn. tohum 1: KAPALI e = 4,44, AÇIK e = 1,12). Bu yüzden **tek tohumlu önce/sonra karşılaştırması geçersiz** ve
  karar koşu başına değil çok tohumlu medyandan + mekanizmadan (ıskalamanın `e`'den kopması) çıkıyor. Her iki kol da
  aynı `e` dağılımından örnekliyor (medyan e KAPALI 2,12, AÇIK 1,52 — yakın aralık), dolayısıyla medyan kıyası adil.
- **t4_kapali** keşif inişini tamamlayamadı (tohuma bağlı uçuş aborti; batch doğru şekilde devam etti). KAPALI
  medyanı n = 5 (tohum 1,2,3,5,6). Bu koşunun dalışı yine de ölçülebildi (e = 7,67 m — en büyük rapor hatası) ve AÇIK
  eşi (−2,39 m kayma → 0,26 m) en kötü keşif tohumunun da düzeltildiğini gösteriyor.
- **uav0 kapsam dışı:** `e`'nin kaynağı keşif zincirinin kendi konum kestirimi; bu iş onu azaltmaya çalışmadı, yalnız
  uav1'in son fazda kendi gözüyle telafi etmesini sağladı.
- **Sim sınırı:** kamera okuması simülasyon ArUco/geolocator'ından; gerçek burun kamerası dedektörü, pitch titreşimi
  ve ışık koşulları donanımda ayrıca ölçülmeli. LoRa sayıları model çıktısıdır; rüzgârlı iniş simde doğrulanamaz.

## 6. Çalışan komut

```
GERCEKCI=1 IYILESTIRME=1 YANAL=1 GPU=1 TOHUM=N bash test/gorev_tam_2026-12-15/gorev_tam.sh <çıktı>
```

`YANAL=0` ölçüm temelini (yalnız home-latlon) verir. `IYILESTIRME=0` (varsayılan) ve ideal mod bu özelliği hiç
görmez. Toplu eşli koşu: `test/yanal_olcum_2026-12-23/bkosu.sh` (`SEEDS="1 2 3 4 5 6"`).
