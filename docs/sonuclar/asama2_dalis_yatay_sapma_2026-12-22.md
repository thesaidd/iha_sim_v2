# Aşama 2 — Dalış yatay sapmasının kök nedeni, uygulanan düzeltme ve ≤ 1,0 m hedefinin durumu (2026-12-22)

Soru (16 Aralık raporu): gerçekçi modda dalışın gerçek yatay geçişi 1,21 → 2,56 m'ye çıktı, hata dalış eksenine dik.
Raporun tahmini: uav1'in kendi GNSS biası düzeltilmiyor. Bu belge tahmini kanıtlar, düzeltmeyi uygular ve hedefin
(medyan ≤ 1,0 m) bu düzeltmeyle neden karşılanmadığını ölçümle gösterir.

Kod: `lora_yaklasma.py` (`--home-latlon`, `--home-pencere`), `test/gorev_tam_2026-12-15/gorev_tam.sh` (IYILESTIRME=1).
Kuru test: `gorev_cember_dalis_test.py` 32 → **37 ✔**. Veri: `test/dalis_olcum_2026-12-22/t1` (düzeltmesiz) ve
`t1_homeref` (düzeltmeli), ikisi de tohum 1, `GERCEKCI=1 IYILESTIRME=1`, 19/19 faz, ihlal yok.

## 1. Kök neden — kanıtlandı

**(a) uav1'in kamera okuması dalış hedefini DEĞİŞTİRMİYOR.** Üç bağımsız yer bunu gösteriyor: `launch_all.sh:507`
yorumu ("Okuma dalış hedefini DEĞİŞTİRMEZ (hedef = LoRa raporu)"), düğümdeki `on_okuma` (yalnız kare başına kayıt
tutar; `self.hedef`'e hiç dokunmaz) ve hedef güncelleme kapısı `hedef_guncelle_uygun` (dalış kilidi `s < −L − 30 m`
geçildikten sonra yeni hedef reddedilir). Okumalar dalışın içinde, yani kilitten **sonra** geliyor → tasarım gereği
hattı değiştiremezler.

**(b) uav1'in kendi GNSS biası düzeltilmiyordu.** Hedefin enlem/boylamı `rep.to_local_ned(p.ref_lat, p.ref_lon, …)`
ile uav1'in **ham EKF orijini** üzerinden yerel NED'e çevriliyordu. PX4'ün yerel konumu orijine göre biassızdır, ama
orijinin kendisi ilk GNSS konumundan kurulur (`origin = gerçek + b1`) → bias çevrimde hedefe geçer. Keşif tarafında
bunun eşleniği (`--home-latlon` / `home_ref`) 16 Aralık'ta uygulanmıştı; uav1'de yoktu (`ARUCO_EK_ARGS` yalnız keşif
geolocator'ına veriliyor).

**Sonuç: gerçek ıskalama = e − b1** (e = keşif rapor hatası, b1 = uav1 orijin biası). Saf geometriyle 200 örnekte
sayısal olarak doğrulandı: model ile hesaplanan ıskalama arasındaki en büyük sapma **0,000 m** (kuru testte kalıcı
doğrulama). Uçuşta: t1'de b1 = 1,19 m, e = 1,33 m, model |e − b1| = 0,50 m, ölçülen ıskalama 0,71 m;
t1_homeref'te b1 = 0,28 m, e = 2,16 m, model 1,90 m, ölçülen 1,75 m. İki koşuda da ıskalama neredeyse tamamen
**yanal** (t1 −0,71 / boyuna +0,05; t1_homeref +1,75 / boyuna +0,12) — 16 Aralık raporunun "hata dalış eksenine dik"
bulgusuyla aynı. Model ile ölçülen arasındaki 0,2–0,4 m'lik kalan fark GNSS gezinmesi, hat takip hatası ve en yakın
geçişin durma kararından ~1,2 s sonra olmasından.

## 2. Uygulanan düzeltme

`lora_yaklasma.py --home-latlon LAT LON` (yalnız `--girdi paket`): uav1'in **ölçülmüş** kalkış noktası verilir; araç
yerde dururken raporlanan küresel konumla farkından b1 kestirilir (`bap_geo.home_ref.HomeOriginCorrector`) ve
**yalnız hedefin enlem/boylamını yerel NED'e çevirirken** giderilir. PX4'e verilen görev noktaları (DO_REPOSITION,
iniş deseni) HAM orijinle çevrilmeye devam eder — PX4 enlem/boylamı kendi biaslı GNSS'iyle yorumlar.

**Kestirim kalkışa kadar yenileniyor** (`--home-pencere`, varsayılan 10 s pencere). Tek seferlik kestirim bu görevde
yetmiyor: ilk ölçümde (açılıştan 3 s sonra) bias 0,06 m çıktı, dalış anındaki gerçek orijin biası ise 0,28 m'ydi.
Nedeni ikili — PX4 EKF orijini açılıştan sonra yeniden kurulabiliyor ve gürültü modelinin gezinen bileşeni
(Gauss–Markov, σ 0,7 m, τ 300 s) uav1'in pistte LoRa paketini beklediği ~3 dakikada değişiyor. Araç yerde durdukça
pencere yenilenir, kalkışta son kestirim donar.

Görev betiğinde `IYILESTIRME=1` iken uav1'in kalkış noktası `UAV1_POSE`'dan (gz ENU −950, 200) `senaryo.enu_latlon`
ile hesaplanıp düğüme verilir. **Varsayılan ve ideal mod değişmedi:** seçenek verilmezse eski davranış birebir aynı.

**Doğrulamalar (kuru test, 5 yeni):** modelin 200 örnekte tutması; düzeltmenin medyan ıskalamayı küçültmesi
(2,37 → 2,05 m); **biassız durumda hiçbir şeyi değiştirmemesi** (1,12 → 1,12 m, yani gereksiz kazanç eklenmiyor);
kalkış noktası 100 m yanlış verilirse düzeltmenin reddedilmesi; havadayken (15 m/s) kestirimin başlamaması.
Regresyon: `lora_dalis`, `lora_tarama_zincir` 26, `yer_gorevi` 83, `lora_yaklasma` ✔.

## 3. Hedefin (medyan ≤ 1,0 m) durumu — KARŞILANMADI

Düzeltme doğru ve ölçülebilir, ama **tek başına hedefe yetmiyor**; sebebi büyüklük sıralaması:

- b1'in kaldırılması ıskalamayı |e − b1|'den |e|'ye indirir. b1 ve e bağımsız olduğundan bu RMS'te
  √(e² + b1²) → e demektir: ölçülen e medyanı 2,35 m ve b1 ~1,2 m ile **yaklaşık %10–15'lik** bir kazanç.
  Kuru testin sentetik kümesinde 2,37 → 2,05 m.
- Baskın terim **e**, yani keşif raporunun hatası (6 tohumda medyan 2,35 m). Hata rastgele yönlü olduğundan dalış
  eksenine dik bileşeni ~0,7·|e| ≈ 1,6 m; ölçülen 6 tohumluk medyan 2,56 m. **uav0'a dokunulmayacağı için e bu
  çalışmanın kapsamı dışında.**
- İki koşunun karşılaştırması bu yüzden tek başına sonuç vermez: gz NavSat gürültüsü TOHUM ile tohumlanmadığından
  aynı tohumda bile b1 koşudan koşuya değişiyor (1,19 → 0,28 m) ve e ile birlikte ıskalamayı düzeltmenin etkisinden
  daha çok oynatıyor (0,71 → 1,75 m). Düzeltmenin etkisi ancak çok tohumlu kümede ya da yukarıdaki gibi ölçülmüş
  b1/e ayrışımıyla görülür.

**Ölçmediğimiz şey:** düzeltmeli çok tohumlu medyan. Aşama 4'ün 10 gerçekçi tohumu bunu verecek; bu belge
düzeltmenin etkisini yalnız model + sentetik küme + 2 koşunun b1/e ayrışımıyla savunuyor.

## 4. Hedefe ulaşabilecek tek kapsam-içi kol: uav1'in kendi okuması

Dalışta uav1 marker'ı kendi kamerasıyla görüyor (her iki koşuda 19 kare, 3B 54 → 21 m). Bu kestirim uav1'in **kendi**
pozundan türediği için GNSS biası kapalı çevrimde söner; ıskalama uçağın kendi algılama hatasına iner. Ölçülen
kalite (aynı tohum, iki koşu):

| | son füzyon hatası | kare başına ray-cast (medyan) | kare başına PnP (medyan) |
|---|---|---|---|
| t1 | 0,61 m | 0,59 m | 0,46 m |
| t1_homeref | 1,99 m | 2,12 m | 0,68 m |

Yani şu anki füzyon (ray-cast ağırlıklı) **güvenilir biçimde ≤ 1,0 m değil**; PnP iki koşuda da 0,46–0,68 m.
Hedefin karşılanması için gereken değişiklik: dalışın son ~3 saniyesinde (okuma 3B ~54 m'de başlıyor, durma kararı
~2,9 s sonra) hattın yanal olarak kaydırılması. Geometri uygun: 1,75 m'lik yanal kayma 3 s'de ~0,4 m/s² (≈ 2,3°
yatış) gerektirir.

**Bu bir kontrol + güvenlik değişikliğidir, yapılmadı.** Dokunduğu yerler: dalış kilidi (şu an kilitten sonra hedef
değişmez), engel/ayrım paylarının yeniden denetimi, okuma kalitesi kapısı (n_obs ve σ eşiği), kaymanın üst sınırı ve
durma kararında dondurulması. Ayrıca uav1 geolocator'ının PnP'yi tercih etmesi gerekir. Karar kullanıcıda.

## 5. Özet

| | durum |
|---|---|
| uav1 okumasının kontrolde kullanılmadığı | kanıtlandı (kod, 3 bağımsız yer) |
| uav1 GNSS biasının düzeltilmediği | kanıtlandı (kod + model 0,000 m + 2 uçuş) |
| ıskalama = e − b1 modeli | 200 örnekte 0,000 m; uçuşta 0,2–0,4 m kalanla tutuyor |
| b1 düzeltmesi | uygulandı, kuru testle ve uçuşta doğrulandı; varsayılan/ideal mod değişmedi |
| medyan yatay geçiş ≤ 1,0 m | **karşılanmadı**; b1 kolu ~%10–15 veriyor, baskın terim e (kapsam dışı) |
| hedefe giden kapsam-içi yol | uav1'in kendi okumasıyla son faz yanal düzeltmesi — onay bekliyor |
