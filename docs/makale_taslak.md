# İşbirlikçi Sabit Kanat İHA'larla Keşif ve Dalış Görevinin Gerçekçi Hata Modeliyle Simülasyon Doğrulaması

> # ⚠️ BU SÜRÜM GEÇERSİZDİR (2026-12-28)
>
> Bu dosya makalenin **v2 taslağıdır** ve içinde ölçümle **yanlışlandığı saptanmış** değerler
> vardır. Okumayın, alıntılamayın; tarihsel kayıt olarak duruyor.
>
> **Güncel makale:** `bapp` deposu, `docs/makale_v3_tam.md` (dal: `makale-dogrulama`).
> **BAP sonuç raporu:** `bapp` deposu, `docs/bap_sonuc_raporu.md`.
>
> Bu dosyadaki başlıca yanlışlar ve doğruları:
>
> | Bu dosyada | Doğrusu | Nerede |
> |---|---|---|
> | LoRa gecikmesi 49,9 ms, kayıp %2,8 | Görevde `--mod paket`, 28 B için **ToA 66,8 ms**; 49,9 ms JSON kipi tezgâhındandır | v3 III-D |
> | Rüzgâr "doğudan 4 m/s" | **ENU (−4, 0) m/s** | v3 Tablo III |
> | Kuru test 26 → 49 | **26 → 37 → 49** | v3 V-D |
> | Kamera + tespit katkısı 1,23 m | **0,69 m** + ayrı kalem **zemin düzlemi 0,63 m** | v3 Tablo VI |
> | R² = 0,89–0,94 | Kol/bileşen başına 0,834 / 0,975 / 0,896 / 0,950 | v3 VI-C |
> | İdeal kolda yaw 0,2° | **1,12°** (0,21–1,77°) | v3 IV-A |
> | σ95 kapsaması %80 | Havuzlanmış 40 koşuda **%90**, %95 GA [%77–%96] | v3 VI-L |
> | GNSS gezinmesi uygulanıyor | Benzetimde **uygulanmıyordu** (gz-sensors `_dt = 0`); yama `px4_yamalar/` | v3 IV-B |
> | ArUco/QR tavan oranı "en az 5,3" | **5,4 kat** (ölçüldü: %95 geçişi ≈161 m, tam kayıp 260 m) | v3 VI-F |
> | İdeal kolda σ95 kapsaması "2317/2610 = %88,8" | **2318/2902 = %79,9** — t6 paydadan çıkarılmış (292 rapor), oysa t6 yalnız **dalış** istatistiğinden (RTF iptali) çıkarılmalıydı; konum raporları geçerlidir | v3 VI-B |



*Taslak sürüm 2, 2026-12-24. Sayılar `docs/sonuclar/makale/kosular.csv` dosyasından yeniden hesaplandı (ideal n = 9, gerçekçi n = 10 tohum); tablo K1–K3 ve şekiller aynı pakettendir. `[TODO]` = veri veya karar eksik; uydurulmadı. Önceki sürüm (2026-12-21, n = 6, 16 Aralık koşuları) `git show 5631954:docs/makale_taslak.md` ile görülebilir.*

## Özet

Bu çalışma, bir keşif İHA'sı (Tulpar) ile bir dalış İHA'sından oluşan iki sabit kanatlı sistemin, uzak bir arama çemberinde ArUco işaretini bulup konumunu LoRa ile iletmesini ve ikinci İHA'nın bu konuma ön tanımlı bir güvenli zarfta alçalmasını Gazebo Harmonic + PX4 v1.17 SITL ortamında inceler. On senaryo iki koşulda uçuruldu: ideal (hata modeli yok) ve iyileştirilmiş gerçekçi (kamera distorsiyonu, boresight kayması, GNSS bias ve gezinmesi, magnetometre sert demiri, 4 m/s rüzgâr). İdeal simde son LoRa raporunun yatay hatası medyan 0,75 m [0,55–2,56] iken gerçekçi modda 1,83 m [0,51–5,36] bulundu; raporlanan σ95 aralığı raporların %88,8'ini (ideal) ve %79,7'sini (gerçekçi) kapsadı. Hata ayrıştırması, gerçekçi moddaki artışın kamerada değil araç pozunda yoğunlaştığını gösterdi: ray-cast hatası Gazebo gerçek poziyla 1,14 m, PX4 poziyla 1,77 m. Dalış İHA'sının son fazda kendi burun kamerasıyla hattı yanal düzeltmesi, gerçek yatay geçişi 1,46 m'den 0,40 m'ye indirerek ≤ 1,0 m hedefini karşıladı (eşli, 6 tohum); 10 tohumlu pakette gerçekçi medyan 0,14 m [0,03–2,44]. Dedektör ön ayarı keşif tespit oranını %76,2'den %93,8'e çıkardı, sahte tespit sıfır kaldı. Kalkış sonrası yaw sapmasının EKF başlık yakınsama geçicisi olduğu 11 araç-örneğinde gösterildi; sert demir artığı dışlandı. Rüzgâra duyarlı iniş, simdeki hava hızı sensörü rüzgârı yansıtmadığı için doğrulanamadı. Hata modeli parametreleri gerçek donanımda ölçülene kadar varsayımdır.

**Anahtar sözcükler:** sabit kanat İHA, PX4 SITL, Gazebo, ArUco, geo-lokalizasyon, LoRa, işbirlikçi görev, simülasyon doğrulaması

## 1. Giriş

`[TODO: yarışma/proje bağlamı ve şartname atfı]`
`[TODO: literatür — sabit kanat İHA ile işaret tespiti ve geo-lokalizasyon, çoklu İHA görev doğrulaması, PX4 SITL hata modelleme]`

Sabit kanatlı bir İHA ile uzak bir hedefi bulup ikinci bir İHA'yı o hedefe yönlendirmek, her adımı ayrı ayrı çalışsa bile uçtan uca nadiren doğrulanan bir zincirdir. Simülasyon bu zinciri ucuz biçimde kapatır, ancak ideal bir simülatör sensörleri kusursuz varsaydığı için gerçek uçuş beklentisini sistematik olarak iyimser kılar. Bu çalışma, aynı 19 fazlı görevi ideal ve parametrik hata modelli koşullarda çok tohumlu koşturarak bu iyimserliği ölçer, baskın hata terimini ayrıştırır ve kapsam içindeki bir düzeltmenin etkisini eşli deneyle gösterir.

Katkılar (yalnızca bu çalışmada ölçülenler):
1. 19 fazlı uçtan uca işbirlikçi görev zincirinin, ideal ve gerçekçi koşullarda 10'ar tohumlu SITL doğrulaması.
2. Parametrik hata modelinin (`GERCEKCI=1`) açık varsayımlarla tanımı ve etkisinin ölçülmesi.
3. Hedef konum hatasının kaynaklarına ayrıştırılması (kamera + tespit / araç pozu / tutum kestirimi), Gazebo gerçek pozu referans alınarak.
4. Dalış ıskalamasının `e − b1` modeliyle açıklanması ve dalış İHA'sının kendi kamerasıyla yanal düzeltmesinin eşli OFF/AÇIK ölçümü.
5. Simülasyonun görünmeyen sınırlarının belirlenmesi (hava hızı sensörünün rüzgâr körlüğü, `MapProjection` ölçek hatası, tohumlanmayan sensör gürültüsü).

## 2. Sistem

- **Yığın:** Ubuntu 24.04 (WSL2), ROS 2 Jazzy, Gazebo Harmonic (gz 8.15), PX4 v1.17.0 SITL, MicroXRCE-DDS Agent v2.4.3. Kurulum ayrıntısı `docs/kurulum_ubuntu2404_jazzy.md`.
- **Keşif İHA'sı (uav0) — Tulpar:** pusher, twin-boom, ters-V (Λ) kuyruk, 170 cm kanat açıklığı, 27 cm kord, ≤ 2,5 kg (modelde 2,3 kg); gerçek uçağın sim ikizi, **aero katsayıları tahmindir**. Dik aşağı bakan 6 mm global shutter kamera (Sony IMX296 temelli model). PX4 airframe `4030_gz_tulpar`. El fırlatma ile kalkar.
- **Dalış İHA'sı (uav1):** `advanced_plane` (~1 kg), pistten kalkar, LoRa'nın ilk paketiyle anında fırlar; burunda 15° aşağı bakan kamera (dalışta ArUco okuma).
- **Hedef:** 2×2 m ArUco işareti, uzak arama çemberi içinde tohumlu rastgele konum (`senaryo.py --tohum N`); merkeze uzaklığı 34,8–92,9 m. Keşif kodu gerçek konumu görmez.
- **Haberleşme:** LoRa 868 MHz röle, duty %1, 24 B `TargetReport`; gecikme Gauss 50 ± 20 ms, kayıp %3. Kuru testte 1000 → 972 paket (kayıp %2,8), röle gecikmesi ort. 49,9 ms, uçtan uca p50 93,8 / p95 161,7 ms. **İstatistiksel modeldir; gerçek radyo, menzil ve girişim yoktur.**
- **Görev (19 faz):** keşif tarama → ArUco tespit → LoRa raporu → dalış İHA'sı anında kalkış → yaklaşma ve trafik kapısı → ~7° hatla alçalma ve işaret okuma → 3B ≤ 20 m'de durma → tırmanış → iki İHA'nın eşzamanlı dönüşü ve kendi üssüne inişi. Koşu başına tam çizelge `docs/sonuclar/makale/{ideal,gercekci}/tablolar.md` Tablo 1.
- **Güvenlik zarfı:** alçalma kestirilen hedefe 3B 20 m'de durur, dip irtifa tabanı 8 m; hedefe temas yoktur. Bu çalışma temas veya çarpma davranışı içermez. İki araç arası ayrım ve direk payları Gazebo gerçek poziyla ayrıca denetlenir.

**Şekil önerisi:** mimari blok diyagramı `[TODO: çiz]`; yörüngeler `sekil1_yorungeler.png`, faz zaman çizelgesi `sekil2_zaman_cizelgesi.png`.

## 3. Yöntem

### 3.1 Hata modeli (`GERCEKCI=1`)

| Kaynak | Model | Değer (**varsayım**) |
|---|---|---|
| Kamera | Brown–Conrady distorsiyon, boresight, Gauss bulanıklık, shot/read gürültüsü | k1 −0,15, k2 0,06; 0,5°/0,5°/0,3°; σ 1 px; 8/3 DN |
| GNSS | sabit bias + Gauss–Markov gezinme (σ 0,7 m, τ 300 s) + beyaz | yatay 1,0 ± 0,5 m; 0,3 m; düşey ×1,5 |
| Magnetometre | sert demir | x/y 8 mG, z 5 mG |
| Rüzgâr | sabit | doğudan 4 m/s |
| Füzyon σ (`KESIF_SIGMA`) | ölçüm belirsizliği | GNSS 1,0 m, tutum 0,45°, yaw 1,5°, HAG 1,0 m |

Tüm değerler varsayımdır ve gerçek donanımda ölçülmemiştir; gerçekçi mod bu varsayımlara göre iyimser ya da kötümser olabilir.

### 3.2 İki koşul

- **İdeal** (`GERCEKCI=0`): sensör hata modeli yok; en iyi-durum referansı. Veri: `test/makale_2026-12-23/ideal/`.
- **İyileştirilmiş gerçekçi** (`GERCEKCI=1 IYILESTIRME=1 YANAL=1`): hata modeli + tüm iyileştirmeler — ölçülmüş boresight düzeltmesi (0,845° / 0,396° / 0°, üç kalibrasyon uçuşundan), keşif `--home-latlon` (GNSS orijin ofseti), dedektör ön ayarı `gercekci`, kalkış Hold merkezi (0, 300), tarama dönüş payı 60 m, dalışta uav1'in kendi burun kamerasıyla yanal düzeltme (§4.5) ve dalış geolocator'ında PnP. Veri: `test/makale_2026-12-23/gercekci/`.
- Her kol **10 tohum** (1–10), başsız, GPU render, RTF ort. 0,85–0,93.

### 3.3 Ölçütler

Son ve ilk LoRa raporunun yatay hatası ve σ95'i, σ95 kapsaması, keşif tespit oranı ve sahte tespit, dalış İHA'sının kendi füzyon hatası, **dalış gerçek yatay geçişi** (marker merkezine en yakın yatay mesafe), dalış durma 3B (PX4) ve gerçek dip irtifası, iki İHA min. 3B ayrımı, kalkış Hold engel payı, iniş sapması, toplam süre, RTF.

Tüm hatalar **Gazebo gerçek konumuna** göre ölçülür. Dalış ölçümleri doğrudan gz ENU metrelerinde yapılır; harita izdüşümü kullanılmaz, çünkü `MapProjection`'ın doğrudan uygulanması uzak orijinde WGS84/küre farkından ~%0,3 ölçek hatası üretir (1000 m'de ~3 m).

### 3.4 Ölçüm tuzağı (yoruma etki eder)

gz NavSat ve magnetometre gürültüsü **TOHUM ile tohumlanmıyor**: aynı tohum bile koşudan koşuya farklı GNSS biası ve rapor hatası çeker. Bu yüzden tek tohumlu önce/sonra karşılaştırması geçersizdir ve tüm kıyaslar çok tohumlu medyan üzerinden yapılır. İstatistikler betimleyicidir (medyan + [min–maks]); çıkarımsal test yapılmaz.

### 3.5 Yazılım doğrulaması (uçuş öncesi)

Uçuşlardan önce ROS'lu kuru testler koşuldu (Aşama 0, 2026-12-22): `alan_tarama` 87, `kesif_inis` 47, `senaryo` 43, `qr_pass` 26, `lora_tarama_zincir` 26, `gorev_cember_dalis` 26, `gorev_paneli` 9 doğrulama; `lora_relay_test` istatistik basar. Dalış ölçümü ve yanal düzeltme işleri `gorev_cember_dalis` testini 26 → 32 → 37 → **49** doğrulamaya çıkardı; yanal düzeltmenin kapalı yolu byte-aynı doğrulandı.

## 4. Sonuçlar

Medyan [min – maks]. İdeal n = 9: tohum 6, dalış girişinde geçici RTF düşüşüyle (5 s'de 0,439 < 0,5 eşiği) güvenlik gereği iptal olduğundan dalış istatistiğine alınmadı; bu, dalış sisteminin değil sim başarımının sonucudur (ham veri `ideal/t6_rtf_abort_haric`). Gerçekçi n = 10: 8 koşu TAMAM, t1 `KESIF INIS YOK` (17/19), t5 dalış İHA'sının son inişi tamamlanmadı (16/19); her üçünde de dalış, tespit ve konum ölçütleri geçerlidir (iniş öncesi fazlar tamam).

**Tablo 1 — Ana ölçütler** (kaynak: Tablo K1, `karsilastirma.md`)

| Ölçüt | İdeal (n = 9) | İyileştirilmiş gerçekçi (n = 10) |
|---|---|---|
| Görev tamamlanan koşu | 9/9 | 8/10 |
| Son LoRa raporu yatay hata [m] | 0,75 [0,55 – 2,56] | 1,83 [0,51 – 5,36] |
| Son LoRa raporu σ95 [m] | 1,72 [1,63 – 2,30] | 3,67 [3,32 – 4,70] |
| İlk LoRa raporu yatay hata [m] | 0,82 [0,44 – 2,58] | 2,57 [0,57 – 5,59] |
| Dalış İHA kendi füzyon hatası [m] | 0,70 [0,22 – 1,33] | 1,39 [0,59 – 2,44] |
| **Dalış gerçek yatay geçiş [m]** | 0,74 [0,14 – 1,72] | **0,14 [0,03 – 2,44]** |
| Dalış durma 3B (PX4) [m] | 19,87 [19,75 – 19,96] | 19,90 [19,75 – 19,99] |
| Dalış gerçek dip irtifa [m] | 13,73 [13,38 – 14,21] | 11,21 [9,95 – 11,59] |
| Dalışta okunan kare | 22 [15 – 27] | 19 [9 – 26] |
| Dalış hat açısı [°] | 6,7 [6,7 – 6,8] | 7,3 [7,2 – 7,9] |
| LoRa → kalkış tepkisi [s] | 1,6 [0,8 – 5,6] | 1,8 [0,7 – 2,3] |
| İki İHA min. 3B ayrım [m] | 207 [159 – 260] | 213 [132 – 275] |
| Keşif engel payı [m] | 69,6 [68,1 – 70,2] | 67,9 [60,3 – 70,3] |
| Keşif iniş sapması [m] | 9,5 [1,6 – 24,7] | 38,6 [28,0 – 109,4] |
| Dalış iniş sapması [m] | 12,0 [3,1 – 15,5] | 11,3 [0,3 – 221,5] |
| Toplam görev süresi [s] | 447 [420 – 532] | 412 [382 – 515] (n = 8) |

Tespit: ideal 226/238 kare (%95,0), gerçekçi 214/230 (%93,0); **sahte tespit her iki kolda 0** (sırasıyla 28 532 ve 30 224 kare içinde). σ95 kapsaması: ideal 2317/2610 rapor (%88,8), gerçekçi 2237/2807 (%79,7). Çarpma/ihlal: yok (20/20 koşu).

### 4.1 Hedef konum doğruluğu

Gerçekçi hata modeli son rapor hatasının medyanını 0,75 → 1,83 m'ye, yani yaklaşık 2,4 katına çıkarır; dağılımın üst ucu daha da açılır (2,56 → 5,36 m). İlk rapor hatası gerçekçi modda son rapordan belirgin biçimde yüksektir (2,57 vs 1,83 m), yani çok kareli füzyon kazanç sağlar; ideal modda ikisi zaten yakındır (0,82 vs 0,75 m).

σ95, hatayla birlikte büyür (1,72 → 3,67 m) ve kapsama gerçekçi modda %88,8'den %79,7'ye düşer. Düşüşün tamamı iki koşudan gelir: t4 ve t7, her ikisi de yalnızca 6 ve 12 gözlemle (n_obs) kilitlenmiş, hataları 5,25 ve 5,36 m ve raporların **%0'ı** σ95 içinde; kalan sekiz koşuda kapsama %99,7–100'dür (Tablo 2, `gercekci/tablolar.md`). Yani belirsizlik tahmini az gözlemli koşularda iyimserdir; gözlem sayısı yeterli olduğunda tutarlıdır.

**Şekil:** `sekil3_konum_kestirimi`, `sekil4_rapor_yakinsama`, `sekil5_dogruluk_ozeti`; karşılaştırma `kars1_dogruluk`, tohum bazında `kars3_tohum_bazinda`.

### 4.2 Hata kaynakları

**Tablo 2 — Hata kaynakları** (keşif kamerası, tespitli karelerde medyan; kaynak: Tablo K2)

| Kaynak | İdeal | İyileştirilmiş gerçekçi |
|---|---|---|
| Ray-cast hatası, Gazebo **gerçek** pozla [m] (kamera + tespit) | 0,06 | 1,14 |
| Ray-cast hatası, **PX4** pozuyla [m] (toplam) | 0,72 | 1,77 |
| PX4 yatay konum hatası [m] | 0,04 | 0,06 |
| PX4 düşey konum hatası [m] | 0,02 | 1,55 |
| PX4 roll hatası, mutlak [°] | 0,30 | 0,58 |
| PX4 pitch hatası, mutlak [°] | 0,25 | 0,26 |
| PX4 yaw hatası, mutlak [°] | 1,12 | 2,03 |
| Köşe hatası RMS [px] | 1,07 | 22,85 |

İdeal modda kamera zinciri pratik olarak hatasızdır (gerçek pozla 0,06 m) ve toplam hata (0,72 m) neredeyse tamamen araç pozundan gelir. Gerçekçi modda her iki terim de büyür: kamera + tespit 1,14 m, toplam 1,77 m. `--home-latlon` düzeltmesi sayesinde PX4'ün **yatay** konum hatası iki kolda da ihmal edilebilir (0,04 / 0,06 m; 16 Aralık'ta bu düzeltme olmadan 1,03 m ölçülmüştü, kestirilen bias ulog gerçeğiyle 5 cm içinde örtüştü). Geriye kalan fark düşey konum (1,55 m) ve yaw hatasıdır (2,03°); 22,85 px'lik köşe hatası RMS'i ise distorsiyon ve bulanıklık/gürültü modelinin doğrudan izidir.

**Şekil:** `kars2_hata_kaynaklari`.

### 4.3 Tespit

Dedektör ön ayarı `gercekci` (yok sayılan hücre kenarı 1 px, uyarlamalı eşik penceresi 7–27) tespit oranını %76,2 → %93,8'e çıkardı (16 Aralık, 6 tohum). On tohumlu pakette gerçekçi mod %93,0 (214/230), ideal %95,0 (226/238) verir; **sahte tespit her iki kolda sıfırdır** (58 756 kare). Kaçırılan kareler büyük ölçüde tek bir koşuda yoğunlaşır: gerçekçi t2, 24/38 (%63,2) — 16 kaçırılan karenin 14'ü; kalan dokuz koşunun yedisi %100, ikisi %96,6 ve %85,7'dir. Ayar ve doğrulama aynı Gazebo bulanıklık/gürültü modeliyle yapıldığından gerçek kamerada oran değişebilir.

**Şekil:** `sekil7_tespit`.

### 4.4 Dalış: durma ölçütü ve PX4–gerçek farkı

Durma ölçütü `3B = √(s² + x² + alt²)` **kestirilen** hedefe olan uzaklığı ölçer; gerçek mesafe ise gerçek marker'a olandır. İki koşuda ayrıştırılan fark iki terim taşır (Aşama 1):

- **Düşey artık:** `alt` uçağın kendi EKF orijinine göre irtifasıdır ve hedef bu çerçevede `z = 0` varsayılır. Gerçekte PX4 düşey konum hatası (+1,85 / +1,71 m) ile EKF orijininin marker üstündeki yüksekliği (+1,51 / +2,36 m) birbirine karşı çalışır; artıkları (+0,34 / −0,65 m) ölçülen irtifa farkını 0,06 m içinde verir. **İşaret hangi ofsetin baskın olduğuna bağlıdır ve aynı modda bile koşudan koşuya döner.**
- **Yatay terim:** uçak kestirilen hedefe nişan aldığından, kestirim hatasının geliş hattı boyunca bileşeni gerçek mesafeyi kestirimden ayırır (+0,14 m ile −1,41 m arasında).

Bu fark bir kontrol hatası değildir; düşey bileşeni ölçüt tanımının yan etkisi, yatay bileşeni hedef kestirim hatasının doğrudan sonucudur. Dalışın kendisi (3B ≤ 20 m'de pull-up, temas yok) bundan etkilenmez; dip irtifası ve güvenlik payları gerçek pozla ayrıca denetlenir. Ölçütü marker irtifasına göre tanımlamak hedefin yüksekliğini bilmeyi gerektirdiğinden (gerçek uçuşta arazi yüksekliği) **düzeltme yapılmamıştır**; mevcut tanım güvenlik tarafında muhafazakârdır.

### 4.5 Dalış ıskalaması: kök neden ve yanal düzeltme

16 Aralık raporunda dalışın gerçek yatay geçişi gerçekçi modda 1,21 → 2,56 m'ye çıkmıştı ve hata dalış eksenine dikti. Kök neden iki adımda kanıtlandı (Aşama 2):

1. **uav1'in kamera okuması dalış hedefini değiştirmiyordu** — okumalar dalış kilidinden (`s < −L − 30 m`) sonra geldiği için tasarım gereği hattı etkileyemiyordu (kodda üç bağımsız yerde doğrulandı).
2. **uav1'in kendi GNSS biası düzeltilmiyordu** — hedefin enlem/boylamı uav1'in ham EKF orijini üzerinden yerel NED'e çevriliyor, orijinin biası (`b1`) çevrimde hedefe geçiyordu. Keşif tarafındaki eşleniği (`--home-latlon`) 16 Aralık'ta uygulanmış, uav1'de uygulanmamıştı.

Buradan **ıskalama = e − b1** modeli çıkar (`e` = keşif rapor hatası). Model saf geometriyle 200 örnekte 0,000 m sapmayla doğrulandı; uçuşta 0,2–0,4 m kalanla tuttu. `--home-latlon` uav1'e de verildiğinde kazanç yalnızca **%10–15**'tir, çünkü baskın terim `e`'dir ve uav0 bu işin kapsamı dışıdır.

Kapsam içindeki tek kol, dalışın son fazında uav1'in kendi burun kamerasıyla hattı yanal kaydırmasıdır; bu kestirim uçağın kendi pozundan türediği için GNSS biası kapalı çevrimde sadeleşir. Eşli OFF/AÇIK ölçüm (6 tohum, gerçekçi mod, Aşama 2b):

| | medyan | dağılım (sıralı) | n |
|---|---|---|---|
| **KAPALI** (yalnız `--home-latlon`) | **1,46 m** | 0,33 / 1,45 / 1,46 / 1,73 / 3,63 | 5 |
| **AÇIK** (+ kamera yanal düzeltme) | **0,40 m** | 0,08 / 0,26 / 0,34 / 0,45 / 0,76 / 1,28 | 6 |

Ortak TAMAM tohumlarda eşli: 1,46 → 0,45 m. **≤ 1,0 m hedefi karşılandı**; AÇIK koşuların 6/6'sı ≤ 1,28 m, 5/6'sı ≤ 0,76 m, KAPALI'da 5 koşunun 3'ü > 1,0 m. Mekanizma üç gözlemle desteklenir: (a) boyuna bileşen her iki kolda ≈ 0 (medyan −0,02 / 0,03 m), yani düzeltilmesi gereken tek eksen yanal eksendir; (b) KAPALI'da ıskalama o koşunun `e`'siyle birlikte hareket ederken AÇIK'ta ondan kopar (AÇIK'ta en büyük `e` = 2,54 m olan koşu yalnız 0,45 m ıskaladı; KAPALI'da `e` = 4,44 m olan koşu 3,63 m); (c) uygulanan kayma (0,02–2,39 m) tohum numarasına değil o koşunun gerçek ihtiyacına bağlıdır. Kalıntı medyan (~0,40 m), kare başına ölçülen PnP doğruluğuyla (0,46–0,68 m) tutarlıdır: kamera kendi hatasının altına inemez.

Güvenlik yeniden denetlendi: durma 3B 19,80–19,98 m (kayma durma kararında donduruluyor), en yakın geçişte gerçek irtifa 11,33–12,68 m, iki araç ayrımı 128–272 m, uygulanan kayma hiçbir koşuda ±5 m sınırına dayanmadı, kapalı yol byte-aynı. On tohumlu pakette özellik açıkken gerçek yatay geçiş medyanı **0,14 m** [0,03–2,44]'tür.

**Şekil:** `sekil6_dalis_profilleri`.

### 4.6 Tutum takibi ve kalkış sonrası yaw sapması

Pitch/yaw **takip** hatası (setpoint − kestirim) ile **kestirim** hatası (kestirim − gerçek) ilk kez ayrı ölçüldü (Aşama 3, 11 araç-örneği, log-içi `vehicle_attitude_groundtruth` referansıyla; gz gerçeğiyle çapraz doğrulamada fark 0,02–0,13°). PX4 sabit kanat tutum denetleyicisinde **yaw takip hatası yapısal olarak ≡ 0**'dır (yaw setpoint = yaw kestirimi), dolayısıyla yaw tarafında ölçülebilen şey kestirim hatasıdır.

| | pitch TAKİP (ort / p95) | pitch KESTİRİM (ort) | yaw KESTİRİM (ort) |
|---|---|---|---|
| uav1 dalış (~25 s, 117→75 m) | 0,36° / 0,52–0,54° | 0,25–0,42° | 0,32–1,28° |
| uav0 tarama (Hold + şerit, ~100 m) | 1,78–1,83° / 4,6–4,7° | 0,62–0,88° | 1,72–3,51° |

Ölçülen pitch kestirim hatası (0,25–0,88°) projenin raporladığı 0,20° → 0,61° artışını kapsar ve nedenini açıklar: artış araçtan araca farktır; Tulpar'ın başlık/tutum kestirimi dalış İHA'sından gürültülüdür. uav0'daki büyük pitch takip p95'i (~4,6°) banklı tarama dönüşlerinde TECS talebi ile gerçekleşen arasındaki farktır (dalışta yalnız 0,5°).

Kalkış sonrası yaw sapmasının teşhisi: tepe değer uav0'da 6–11°, uav1'de 15–19° (saniye-altı) ve her koşuda EKF quaternion/yaw reset'leriyle eşzamanlı; çoğu koşuda < 1°'ye 4–16 s'de iniyor. Kararlı halde (20–120 s) uav1 ~0° (±0,7°), uav0 −4,9…+1,2°. **Sert demir artığı desteklenmiyor:** EKF mag gövde-biası tüm koşularda 2,7–8,3 mG (≈ ≤ 1° eşdeğer) ve yakınsamamış; en büyük kalıcı sapmalar en küçük mag-biaslı koşularda görülüyor (ters korelasyon); kalıcı sapma başlık-bağımsız (sinüs genliği 0,2–2°, sabit terim baskın). Füzyon sağlıklı (mag fused %99, MAG_FAULT yok, `hdg_test_ratio` 0,02–0,06). Yargı: sapma **EKF başlık yakınsama/yeniden-hizalama geçicisidir**; bazı uav0 koşularındaki artık −4…−5°'lik kalıcı kısım muhtemelen mag gürültüsü / deklinasyon settling'idir ve **belirsiz** kalmıştır.

### 4.7 Güvenlik

Kalkış Hold merkezinin (0, 300)'e taşınması keşif İHA'sının direğe yaklaşma payını 5,5–17,2 m'den 64,7–70,8 m'ye çıkarmıştı (16 Aralık, 6/6 koşu); on tohumlu pakette pay ideal 68,1–70,2 m, gerçekçi 60,3–70,3 m ile korunuyor. İki İHA arası en küçük 3B ayrım tüm koşularda ≥ 132 m (40 m kuralının çok üstünde), trafik kapısı her koşuda ya açık geçildi ya da beklenip açıldı, 20 koşuda çarpma/ihlal yok.

İniş tarafı gerçekçi modda belirgin biçimde kötüdür: keşif iniş sapması medyanı 9,5 → 38,6 m, dalış tarafında bir koşuda 221,5 m. Gerçekçi t1 ve t5 koşuları iniş fazında tamamlanamadı (§4.8).

**Şekil:** `sekil8_ayrim`, `kars4_kalkis_hold`.

### 4.8 Tamamlanamayan koşular (şeffaflık)

- **İdeal t6 — geçici RTF düşüşü.** Dalış girişinde efektif RTF 5 s'de 0,439'a düştü (eşik 0,5) → düğüm dalışı güvenlik gereği iptal etti (uçak hedeften 172 m, yalnız 0,5 m alçalmıştı). Bilinen WSLg/llvmpipe GUI/render darboğazıyla uyumludur, dalış sisteminin kusuru değildir; koşu dalış istatistiğinden çıkarıldı.
- **Gerçekçi t1 — `KESIF INIS YOK` (17/19).** PX4 sabit kanat yer algılayıcısı Tulpar'ın gövde inişinden sonra Landing/Takeoff arasında gidip geliyor, bu da iniş fazında abort'a yol açıyor.
- **Gerçekçi t5 — dalış İHA'sının son inişi tamamlanmadı (16/19).** Aynı koşuda keşif iniş sapması 109,4 m, dalış 221,5 m.

Her üç koşuda da dalış, tespit ve konum ölçütleri iniş öncesi fazlardan geçerlidir ve tablolarda yer alır.

## 5. Tartışma

- İdeal simdeki ~0,75 m hedef doğruluğu gerçek uçuş için iyimserdi; gerçekçi modeldeki ~1,8 m daha gerçekçi bir beklentidir, ancak parametreler varsayımdır.
- Hata artışının yeri ölçüldü: kamera + tespit zinciri 0,06 → 1,14 m, toplam 0,72 → 1,77 m. Yatay konum hatası `--home-latlon` ile iki kolda da ihmal edilebilir hale geldiğinden, kalan fark düşey konum ve **yaw kestirimine** (1,12 → 2,03°) kayıyor. Bu, önceki raporun "hata baskınlığı tutum kestirimine kaydı" tahminini destekliyor; Aşama 3 bu hatanın araca özgü olduğunu gösterdi (Tulpar, MAG_HDG, dalış İHA'sından gürültülü).
- Dalış ıskalaması, önceki sürümün açık sorusuydu; `e − b1` modeli ıskalamanın neden rapor hatasını izlediğini açıkladı ve kapsam içi çözümü (uav1'in kendi gözü) işaret etti. Eşli ölçüm bu çözümün ıskalamayı rapor hatasından **kopardığını** gösterdi — bu, medyanın düşmesinden daha güçlü bir kanıttır, çünkü gürültü tohumlanmadığı için medyanlar da oynar.
- σ95 iyimserliği az gözlemli koşularda ortaya çıkıyor (t4: 6 gözlem, %0 kapsama). Pratik çıkarım: kilitleme kararında gözlem sayısı bir kalite kapısı olarak kullanılmalı; mevcut dalış yanal düzeltmesi zaten n_obs ve σ eşiği kapısı taşıyor.
- PX4 rüzgâr kestirimi 0,3–1,1 m/s iken ayarlı rüzgâr 4 m/s: Gazebo hava hızı sensörü rüzgârı yansıtmıyor (hava hızı–yer hızı korelasyonu 0,95; ayarlı rüzgârla hesaplanan hava hızıyla −0,13). Rüzgâra duyarlı iniş mantığı yazıldı ama simde etkisizdir.
- Yöntem notu: gz ENU izini enlem/boylamla karşılaştırırken `MapProjection`'ın doğrudan uygulanması ~%0,3 ölçek hatası üretir; bu çalışmanın dalış ölçümleri bu nedenle izdüşümsüzdür.

## 6. Sınırlılıklar

1. **Hata modeli parametreleri varsayım**; fıçı distorsiyonu, boresight, GNSS bias/gezinme, magnetometre sert demiri ve rüzgâr gerçek donanımda ölçülmedi.
2. **Boresight ve dedektör ayarı sim kamerasıyla** yapıldı; gerçek GS kamerada (IMX296, optik, montaj) farklı çıkar.
3. **`--home-latlon` simde tam doğru** (uav1'in gerçek kalkış noktası biliniyor); gerçekte RTK/jeodezik nokta hatası hedefe doğrudan eklenir ve yanal düzeltmenin kazancını kısar.
4. **Gazebo hava hızı sensörü rüzgârı görmüyor** → PX4 rüzgâr kestirimi ~0; rüzgâra duyarlı keşif inişi **simde doğrulanamadı** (`kesif_inis.py --ruzgar 0 -4` ile elle sınanabilir).
5. **n = 10 tohum, betimleyici istatistik**; gz NavSat/magnetometre gürültüsü tohumlanmadığından koşular tekrarlanamaz, çıkarımsal test yapılmadı. Koşu başına gözlem sayısı 6–32 ile geniş bir aralıkta.
6. **Tulpar aero katsayıları tahmin**; kuyruk kordu, aileron boyutu, batarya/CG ve itki eğrisi teyitsiz.
7. **Keşif iniş kararsızlığı:** PX4 FW yer algılayıcısı gövde inişinden sonra Landing/Takeoff arasında salınıyor → bazı gerçekçi koşular 19/19'u tamamlamadan iniş fazında abort ediyor.
8. **Artık kalıcı yaw sapması belirsiz** (bazı uav0 koşularında −4…−5°); EKF yakınsama geçicisi baskın, sert demir dışlandı, kalan kısım açıklanmadı.
9. **PX4 Offboard ivme işareti deneyi yapılmadı**; dalış hat takibinde olası işaret etkisi sınanmadı.
10. **LoRa yalnızca istatistiksel model**; menzil, girişim ve gerçek paket davranışı yok.
11. **Rüzgâr tek sabit değer** (doğudan 4 m/s); değişken rüzgâr ve türbülans denenmedi.
12. **FW yaw takip hatası** tutum setpoint'inden yapısal olarak 0; gerçek başlık takibi lateral guidance (`fixed_wing_lateral_*`) ile ölçülür, bu analizde kapsanmadı.
13. **Gerçek donanım ölçümü yok:** boresight, RTK kalkış noktası, GS kamera dedektör başarımı, pitot/hava hızı düzeltmesi. Simülasyona özgü önlemler (`SIM_ONLY_PARAMS`: `ASPD_DO_CHECKS`, `NAV_DLL_ACT`, `ASPD_SCALE_APPLY`, `FW_AIRSPD_TRIM`, `FD_ESCS_EN`) gerçek uçağa taşınmayacaktır.

## 7. Sonuç ve gelecek çalışma

Gerçekçi hata modeli hedef doğruluğunu belirgin biçimde kötüleştirir (0,75 → 1,83 m medyan) ve bu kötüleşmenin yeri kamera zinciri ile araç tutum kestirimi arasında ayrıştırılabilmiştir. Dalış ıskalaması, `e − b1` modeliyle açıklanıp dalış İHA'sının kendi kamerasıyla yanal düzeltmesine bağlanarak ≤ 1,0 m hedefine indirilmiştir (eşli 1,46 → 0,40 m; 10 tohumda 0,14 m). Tespit ve kalkış güvenliği düzeltmeleri doğrulanmıştır. Açık kalan konular rüzgârlı iniş doğrulaması, artık yaw sapması ve iniş fazı kararsızlığıdır.

Öncelikli sonraki deneyler: (1) rüzgârlı iniş (sensör düzeltmesi ya da `kesif_inis.py --ruzgar 0 -4`); (2) PX4 FW yer algılayıcısının Tulpar gövde inişindeki salınımı ve iniş fazı tamamlanma oranı; (3) uav0'ın yaw kestirim hatasının azaltılması (deklinasyon/referans settling hipotezinin sınanması); (4) gerçek donanımda boresight, RTK kalkış noktası ve GS kamera dedektör doğrulaması; (5) Offboard ivme işareti deneyi.

## Kaynakça

`[TODO]`

## Ek A — Tekrarlanabilirlik

```
SEEDS="1 2 3 4 5 6 7 8 9 10" bash test/makale_2026-12-23/calistir.sh   # 20 koşu
bash test/makale_2026-12-23/paket.sh                                   # CSV + tablo + şekiller
```

Tek koşu (gerçekçi, yanal düzeltmeli):
```
GERCEKCI=1 IYILESTIRME=1 YANAL=1 GPU=1 TOHUM=N bash test/gorev_tam_2026-12-15/gorev_tam.sh <çıktı>
```

Eşli OFF/AÇIK ölçüm: `test/yanal_olcum_2026-12-23/bkosu.sh` (`SEEDS="1 2 3 4 5 6"`). Tutum analizi: `test/dalis_olcum_2026-12-22/analiz/tutum_takip.py`. Durma farkı: `test/dalis_olcum_2026-12-22/analiz/durma_fark.py`. Commit: `5631954`. `*.ulg` dosyaları diskte, commit dışıdır.

## Ek B — Parametre değişiklikleri

`docs/parametre_degisiklikleri.md` (eski → yeni → gerekçe).

## Ek C — Koşu başına tam tablolar ve şekiller

- Tablolar: `docs/sonuclar/makale/{ideal,gercekci}/tablolar.md` (Tablo 1–6), birleşik CSV `docs/sonuclar/makale/kosular.csv`.
- Karşılaştırma: `docs/sonuclar/makale/karsilastirma.md` (K1–K3), `karsilastirma.json`.
- Şekiller (300 dpi, `.png` + `.pdf`): mod başına `sekil1_yorungeler` … `sekil8_ayrim`; karşılaştırma `kars1_dogruluk`, `kars2_hata_kaynaklari`, `kars3_tohum_bazinda`, `kars4_kalkis_hold`.
- Yöntem notu `docs/sonuclar/makale/yontem.md`, açık konular `docs/sonuclar/makale/acik.md`.
- Aşama raporları: `docs/sonuclar/asama0_kuru_testler_2026-12-22.md`, `asama1_dalis_durma_olcumu_2026-12-22.md`, `asama2_dalis_yatay_sapma_2026-12-22.md`, `asama2b_dalis_yanal_duzeltme_2026-12-23.md`, `asama3_tutum_takip_2026-12-23.md`.

## Yapılacaklar (makaleden önce)

- [ ] Giriş ve literatür bölümü (`[TODO]` iki yer) — kaynakça kararı
- [ ] Mimari blok diyagramı çizimi
- [ ] Şekil dilini ve eksen etiketlerini makale biçimine uyarla (şu an Türkçe, 300 dpi hazır)
- [ ] Yazar listesi, hedef dergi/konferans, dil (TR/EN) kararı
- [ ] Muhammet'e sor: Offboard ivme işareti deneyi yapıldı mı? Dalış tarafındaki ek ayarlar nerede?
- [ ] `test/makale_2026-12-23/` ve `test/yanal_olcum_2026-12-23/` ham çıktılarının commit kararı (`*.ulg` hariç)
