# İyileştirilmiş Gerçekçi Mod — Tam Görev, 6 Tohum ve Eski Gerçekçi Modla Karşılaştırma

*Tarih: 2026-12-16 · Gazebo Harmonic + PX4 v1.17.0 SITL + ROS 2 Jazzy · `GERCEKCI=1 IYILESTIRME=1`, tohum 1–6, başsız ·
Eski eş: [`../../gorev_tam_gercekci_2026-12-15/rapor/rapor.md`](../../gorev_tam_gercekci_2026-12-15/rapor/rapor.md) (aynı tohumlar, iyileştirmesiz)*

## Özet

Önceki gerçekçi koşunun bulgularından çıkan iyileştirmeler aynı 6 senaryoda denendi. Güvenlik düzeltmelerinin
çoğu işe yaradı. Hedef konum ve dalış doğruluğu ise **iyileşmedi**; dalış geçişi kötüleşti.

- **Görev:** 6/6 koşu 19/19 fazı tamamladı, çarpma/devrilme/ayrım ihlali yok. Eski koşuların da 6'sı 19/19'du, ama
  keşif engel payı < 40 m olduğu için değerlendirme bayrağı artık onları "ihlalli" sayıyor (Tablo 2.1, 0/6).
- **Kalkış Hold'u (0, 300)'e taşındı:** direk D'ye en küçük uzaklık **64,7–70,8 m** (eski 5,5–17,2 m). Uçuşla
  (simde) doğrulandı, 6/6.
- **Keşif iniş yönü:** PX4 rüzgâr kestirimi okundu, ama simde rüzgârı göremiyor (0,3–1,1 m/s, ayarlı 4 m/s). Seçim
  fiilen rüzgârsız yapıldı; **düzeltme simde sınanamadı** (§4.2).
- **Hedef koordinatı:** Son rapor hatası **medyan 2,35 m** (1,75–3,22), eski 1,96 m. Fark n = 6'da anlamlı değil, ama
  iyileşme de yok. σ95 4,81 m'den **3,52 m**'ye indi; 1798 raporun **%99,9'u** σ95 içinde (≥ %95 şartı sağlandı).
- **Dalış:** Gerçek yatay geçiş **medyan 2,56 m** (0,52–2,89), eski 1,21 m. Yalnız t3'te işaret üzerinden (< 1 m)
  geçildi; eski koşuda 3/6'ydı. Dip irtifa 10,6–11,9 m (taban 8 m).
- **Tespit:** Keşif kare başı tespit oranı %76,2'den **%93,8**'e çıktı (dedektör ön ayarı `gercekci`), sahte tespit 0.
- **Kalkış noktası düzeltmesi (`home_ref`) çalışıyor:** PX4 yatay konum hatası 1,03 m'den **0,06 m**'ye indi.

## 1. Değişiklikler ve açık varsayımlar

| Değişiklik | Ayar | Uçuş/sim durumu |
|---|---|---|
| Kalkış Hold merkezi | `HOLD_MERKEZ="0 300"` | Bu koşularda ilk kez; doğrulandı |
| Keşif boresight düzeltmesi | `--boresight-deg 0.845 0.396 0.000` (3 kalibrasyon uçuşu, `boresight_h2_k1_k2_rzsabit.json`) | Sim kamerasıyla ölçüldü |
| Bilinen kalkış noktasıyla GNSS ofset düzeltmesi | `--home-latlon` = senaryo orijini | Bu koşularda ilk kez; doğrulandı |
| Bias σ'ları | GNSS 1,0 m, tutum 0,45°, yaw 1,5°, HAG 1,0 m (`KESIF_SIGMA`) | Değişmedi |
| Dedektör ön ayarı | `--detector-preset gercekci` | Gazebo kareleriyle ayarlandı |
| Rüzgâra duyarlı keşif inişi | PX4 `WIND_COV` okunur | **Simde etkisiz** (§4.2) |
| Tarama dönüş payı 60, taşıma süpürme denetimi | `tarama_payi.md` | Kuru test; bu koşularda tüm uçuşta ölçülen engel payı ≥ 64,7 m (tarama dahil, §4.1); iyileştirmenin tek başına katkısı ayrıştırılmadı |
| Keşif engel payı değerlendirmede | `tam_degerlendirme.json` `ihlaller` | Çalışıyor |

Hata modeli eski gerçekçi koşuyla aynı (fıçı distorsiyonu, boresight 0,5°/0,5°/0,3°, GNSS bias + gezinme, magnetometre
sert demir, doğudan 4 m/s rüzgâr). Değerler gerçek donanımda ölçülene kadar **varsayımdır**.

## 2. Sonuçlar

### 2.1 Eski ve yeni gerçekçi karşılaştırma

| Ölçüt (medyan [min – maks]) | Eski gerçekçi | Yeni gerçekçi |
|---|---|---|
| Görev 19/19 ve ihlalsiz koşu | 0/6 (hepsi 19/19; engel payı bayrağı) | 6/6 |
| Son LoRa raporu yatay hata [m] | 1,96 [0,88 – 4,06] | 2,35 [1,75 – 3,22] |
| Son LoRa raporu σ95 [m] | 4,81 [4,50 – 5,78] | 3,52 [3,43 – 5,00] |
| σ95 içinde kalan rapor | 1992/1992 (%100) | 1796/1798 (%99,9) |
| İlk LoRa raporu yatay hata [m] | 3,23 [1,71 – 3,83] | 2,74 [1,77 – 5,34] |
| Keşif kare başı ray-cast hata [m] | 1,93 (n = 125) | 2,39 (n = 106) |
| Keşif tespit oranı (tam kadraj) | 125/164 (%76,2) | 106/113 (%93,8) |
| Dalış İHA kendi füzyon hatası [m] | 1,58 [0,67 – 2,89] | 1,47 [0,79 – 3,74] |
| Dalış gerçek yatay geçiş [m] | 1,21 [0,18 – 2,18] | **2,56 [0,52 – 2,89]** |
| Dalış gerçek dip irtifa [m] | 11,04 [10,43 – 11,48] | 11,52 [10,61 – 11,87] |
| İki İHA min. 3B ayrım [m] | 219 [79 – 376] | 148 [121 – 272] |
| Keşif İHA engel payı [m] | 10,4 [5,5 – 17,2] | **68,0 [64,7 – 70,8]** |
| Keşif iniş sapması [m] | 66,7 [38,3 – 125,8] | 21,2 [15,8 – 137,3] |
| Dalış iniş sapması [m] | 7,6 [3,8 – 12,3] | 11,7 [3,1 – 21,4] |
| Sahte tespit | 0 | 0 |

(Tespit oranı paydaları farklı kadraj sayılarıdır; karşılaştırma yönü içindir. Eski satırdaki engel payı eski
raporun Tablo 2.1'indendir.)

![Karşılaştırma 1](kars1_dogruluk.png)

*Şekil K1 — Zincirin her aşamasında yatay hata, eski (mavi) ve yeni (kırmızı) gerçekçi mod. Etiketler medyandır.*

![Karşılaştırma 3](kars3_tohum_bazinda.png)

*Şekil K3 — Tohum başına son rapor hatası ve σ95 (sol), dalış İHA'sının işaret merkezine geçişi (sağ).*

### 2.2 Koşu başına

| Koşu | Son rapor hata [m] | σ95 [m] | n_obs | Keşif tespit | Dalış okuma | Dalış füzyon [m] | Geçiş [m] | Dip [m] | İki İHA min [m] | Keşif / dalış iniş [m] |
|---|---|---|---|---|---|---|---|---|---|---|
| t1 | **1,79** | 3,49 | 20 | 20/20 | 18 | 0,95 | **1,81** | 11,68 | 162,6 | 15,8 / 12,7 |
| t2 | **2,28** | 3,44 | 18 | 18/23 | 26 | 3,71 | **2,65** | 11,35 | 271,6 | 137,3 / 3,1 |
| t3 | **1,75** | 3,43 | 23 | 23/23 | 17 | 1,12 | **0,52** | 10,61 | 209,7 | 37,5 / 21,4 |
| t4 | **3,04** | 5,00 | 3 | 3/3 | 18 | 1,83 | **2,82** | 11,87 | 120,5 | 21,8 / 10,6 |
| t5 | **3,22** | 3,62 | 25 | 25/26 | 19 | 0,79 | **2,89** | 10,84 | 132,5 | 20,5 / 7,9 |
| t6 | **2,42** | 3,55 | 17 | 17/18 | 20 | 3,74 | **2,48** | 11,85 | 129,1 | 20,2 / 17,9 |

t3 ilk koşusu `kalkis_basarisiz` ile bitti (§5); aşağıdaki t3 satırı, düzeltmeyle **yeniden koşulan** koşudur. t4'te
yalnız 3 gözlemle rapor verildi (σ95 5,00 m).

### 2.3 Hata kaynakları (keşif kamerası, tespitli karelerde medyan)

| Kaynak | Eski | Yeni |
|---|---|---|
| Ray-cast hatası, Gazebo **gerçek** pozuyla [m] (kamera + tespit) | 1,27 | 1,12 |
| Ray-cast hatası, PX4 pozuyla [m] (toplam) | 1,93 | 2,39 |
| PX4 yatay konum hatası [m] | 1,03 | **0,06** |
| PX4 düşey konum hatası [m] | 1,34 | 1,79 |
| PX4 roll / pitch hatası, mutlak [°] | 0,43 / 0,20 | 0,53 / 0,61 |
| PX4 yaw hatası, mutlak [°] | 1,01 | 1,82 |

![Karşılaştırma 2](kars2_hata_kaynaklari.png)

*Şekil K2 — Hata kaynakları, keşif İHA, 100 m.*

- **`home_ref` işe yaradı:** Kestirilen GNSS biası ile ulog'daki gerçek bias 5 cm içinde örtüşüyor (t1: (0,87; 0,58)
  m kestirildi, (0,91; 0,60) m gerçek; t2: (1,78; 1,18) / (1,76; 1,15)).
- **Boresight düzeltmesi** gerçek pozla ray-cast hatasını yalnız 1,27 → 1,12 m düşürdü. Kalan ~1,1 m için ölçüm
  yapılmadı (tahmin: boresight kestirim hatası + tespit içe bias'ı).
- **Toplam hata düşmedi.** PX4 yatay konum hatası ~1 m azaldı, ama PX4 pozuyla toplam ray-cast hatası arttı
  (1,93 → 2,39 m). Artışın yanında pitch hatası (0,20 → 0,61°; 100 m'de ≈ 0,5 m) ve yaw hatası (1,0 → 1,8°) var.
  **Pitch artışının nedenini bulamadım.** Yaw için §2.5.

### 2.4 Dalış

![Şekil 6](sekil6_dalis_profilleri.png)

Dalış geçişi medyan 1,21 → 2,56 m çıktı. Ayrıştırma (12 koşu, ulog GNSS biası ve son rapor hatasıyla):

- Geçişi **neredeyse tamamen dalış yönüne dik hata bileşeni** belirliyor: `yanal(e − b1)` ile korelasyon 0,91–0,97,
  fark ≤ ~0,2 m (`e`: son rapor hata vektörü, `b1`: dalış İHA'sının GNSS biası).
- Toplam hata düşmedi (`|e − b1|` medyan 2,63 → 2,43 m). **Yönü değişti:** eski koşularda hata ağırlıkla dalış
  ekseni boyunca (boyuna 2,2 m, yanal 1,05 m), yeni koşularda eksene dik (yanal 2,4 m, boyuna 1,0 m). Yani eski
  geçişlerin iyi görünmesi kısmen şanslı yöne dayanıyordu.
- Olası neden (tahmin, n küçük): eski `e` hep −E yönünde kaymıştı (boresight etkisi); düzeltme sonrası kayma her
  iki eksende dağınık.
- **İki uçağın GNSS biası eskiden sönüyor muydu?** Veri bunu desteklemiyor: eski koşularda `|b1 − b0|` medyanı
  1,97 m, `|b1|` medyanı 1,26 m; biaslar bağımsız toplanıyor (yalnız t2, t3'te kısmen söndü). Keşif tarafındaki
  GNSS düzeltmesi dalış geçişine ölçülebilir fayda sağlamadı.
- **Kilit zamanı ana neden değil** (yeni koşularda kilitli rapor hatası ≈ son rapor hatası).
- Dalış İHA'sının kendi marker füzyonu (15–26 kare) geçişi düzeltmiyor (tahmin; dalış kontrolünün bu füzyonu
  kullanıp kullanmadığı koddan doğrulanmadı).
- Dip irtifa 10,6–11,9 m, güvenlik tabanının (8 m) üstünde.

### 2.5 PX4 yaw hatası

Tespit karelerinde yaw hatası t5'te −4,4°, t6'da −5,7° ölçüldü, ama bu **uçuş boyu medyanı değil**: |yaw| medyanı
yeni koşularda 0,56–1,73°, eskilerde 1,08–1,82°. Hata kalkıştan sonraki ilk 1–2 dakikada yavaş ve geçici
(t6: 40–80 s'de −5…−6°, 140 s sonrası ~0°) ve ilk tespitler tam bu pencereye düştü (kalkıştan ~91–98 s). Dönüş, yatış
ve manyetometre yeniliği ile ilişkisi yok; EKF bayrakları iki koşu grubunda özdeş. Neden olarak EKF yaw yakınsaması
ile sert demir kalıntısının baş yönüyle etkileşimi düşünülüyor (**tahmin**, yeni koşu yapılmadı). Tohum başına
17–25 tespit karesi var; sonuç betimleyicidir.

## 3. Tespit

Dedektör ön ayarı `gercekci` (yok sayılan hücre kenarı 1 px, uyarlamalı eşik penceresi 7–27) tespiti %76,2 → %93,8
yaptı; sahte tespit 0. H3'ün %90 hedefi bu modelde sağlandı (n = 113 kare). **İyimser yan:** ayar ve doğrulama
Gazebo kareleri üzerinde, aynı bulanıklık/gürültü modeliyle yapıldı (`tespit/sonuc.md`); gerçek GS kamerasında
bulanıklık ve gürültü farklıysa oran değişir.

## 4. Güvenlik bulguları

![Karşılaştırma 4](kars4_kalkis_hold.png)

*Şekil K4 — Keşif İHA'nın el fırlatma sonrası ilk 100 s'si. Kırmızı kesikli çember: 140 m direklerin 40 m payı.*

### 4.1 Kalkış Hold'u — düzeldi
Hold merkezi (0, 300)'e taşındı (6/6 `MAV_RESULT_ACCEPTED`). Keşif İHA engel payı 64,7–70,8 m, ihlal yok. Değerlendirme havadaki tüm izi kapsar (kalkış, tarama, iniş), yani
tarama dönüşleri ve taşıma da dahildir. Direk bazında en küçük yüzey uzaklığı (6 koşu): direk D 64,7–75,7 m,
silo 70,0–278 m, direk G 77,3–136,5 m, direk K 81,0–137,8 m, direk B 72,3–113,6 m.

### 4.2 Keşif inişi — rüzgâr kestirimi simde çalışmıyor
PX4 rüzgâr kestirimi okundu (log: `PX4 rüzgâr kestirimi: …`), ama değer 0,3–1,1 m/s; simde ayarlı rüzgâr 4 m/s.
**Kök neden (ölçüldü):** Gazebo hava hızı sensörü rüzgârı yansıtmıyor; ulog'da hava hızı ile yer hızının
korelasyonu 0,95, ayarlı rüzgârla hesaplanan hava hızıyla −0,13. PX4 de rüzgârı ~0 kestiriyor.

Sonuç: iniş yönü fiilen rüzgârsız seçildi. 5 koşuda 35° seçildi (ayarlı rüzgârda −2,3 m/s karşı rüzgâr bileşeni,
tesadüfen uygun), t2'de **270°** seçildi (+4,0 m/s kuyruk rüzgârı) ve uçak 217 m uzun, kalkış noktasına **137 m** uzağa
indi. **Rüzgâra duyarlı seçim mantığı simde sınanmadı.** Gerçek pitot hava hızını ölçeceği için büyük olasılıkla
çalışır, ama doğrulanmadı. Simde sınamak için `kesif_inis.py --ruzgar 0 -4` ile rüzgâr elle verilebilir.

## 5. Koşu sırasında bulunan hatalar

- **Tohum 3, ilk koşu: `kalkis_basarisiz`.** `yer_gorevi.py` "araç kalkmadan disarm oldu" denetimini komuttan itibaren
  3 sn'ye bağlamıştı; arm 3,7–3,8 sn sürdüğünden ilk döngüde eski (disarmed) kip okunup uav1 yanlışlıkla disarm
  edildi (20 koşuda 1 kez). Düzeltme: süre arm kabulünden sayılıyor. Başarısız koşu `t3_basarisiz/` olarak saklı;
  t3 düzeltmeyle yeniden koşuldu. **Yeniden koşunun tek farkı bu denetimdir**, ama aynı senaryo-tohumuyla sim farklı
  gürültü üretebilir.
- **`gorev_tam.sh` `faz()` JSON kaçışı:** açıklamada tırnak (`"sonuc": …`) `olaylar.jsonl`'i bozup
  `degerlendir_tam.py`'yi çökertiyordu. Düzeltildi.
- **Koşu sırasında betik düzenleme:** Tohum 4 koşarken `gorev_tam.sh`'i yerinde düzenledim; bash betiği bayt
  konumuyla okuduğundan tohum 4'te bir satır kaydı (`line 162: /null`). Hangi komutun
  atlandığını doğrulamadım; gözlenen etki yok (Hold (0, 300) kabul edildi, tarama ve tüm 19 faz normal tamamlandı).
  Tohum 4 yine de bu uyarıyla okunmalı. t3 yeniden koşusu, betik düzeltilmiş halde koştu.

## 6. Sonuç ve geçerlilik sınırları

- **Düzeldi:** kalkış Hold güvenliği (engel payı 5,5–17,2 → 64,7–70,8 m), tespit oranı (%76 → %94), `home_ref`
  ile PX4 yatay konum hatası (1,03 → 0,06 m), σ95 gerçekçiliği (3,5 m; %99,9 kapsama).
- **Düzelmedi:** hedef konum hatası (medyan 1,96 → 2,35 m, anlamlı fark yok) ve dalış geçişi (1,21 → 2,56 m).
  Keşif tarafındaki bias düzeltmesi dalış geçişini iyileştirmedi, çünkü dalış İHA'sının kendi GNSS biası
  düzeltilmiyor ve hata dalış eksenine dik düştü.
- **Doğrulanamadı:** rüzgâra duyarlı iniş (sim sınırı), yaw hatasının fiziksel nedeni, pitch hatası artışı.
  Tarama dönüşü ve taşıma bu koşularda ≥ 40 m payı korudu (§4.1), ama eski tarama planıyla aynı tohumda
  karşılaştırmalı koşu yapılmadığından katkı ayrıştırılmadı.
- **σ95 / `KESIF_SIGMA`:** Kapsama %99,9 ≥ %95; σ95 medyanı hatanın ~1,5 katı. `KESIF_SIGMA` değişikliği **önerilmez**
  (1,0 / 0,45° / 1,5° / 1,0). t5'te hata (3,22 m) σ95'e (3,62 m) yakın; n = 6 ve kapsama dışı yalnız 2 rapor
  olduğundan daraltmak için erken.
- **İyimser yanlar:** (1) `--home-latlon` simde **tam doğru** kalkış noktasıdır; gerçekte ölçülmüş bir nokta
  (RTK/jeodezik) gerekir, hatası doğrudan hedefe eklenir. (2) Boresight sim kamerasıyla, aynı sim uçuş
  koşullarında ölçüldü; gerçek montaj kalibrasyonu farklı olur. (3) Dedektör ayarı Gazebo karelerine özgü.
  (4) Rüzgâr kestirimi gerçek uçakta büyük olasılıkla çalışır ama sim bunu doğrulamaz. (5) RTK yok; iki uçağın GNSS
  biasları bağımsız rastgele. (6) n = 6 tohum, istatistikler betimleyicidir; tespit karesi sayısı tohum başına 3–25.

## 7. Tekrarlanabilirlik

```bash
cd ~/sim/iha_sim_v2
bash test/iyilestirme_2026-12-16/calistir.sh 1 2 3 4 5 6      # ~10 dk/tohum
source /opt/ros/jazzy/setup.bash && source ~/ros2_ws/install/setup.bash
I=test/iyilestirme_2026-12-16; G=test/gorev_tam_gercekci_2026-12-15
~/bapp/.venv-ros/bin/python test/gorev_tam_rapor_2026-12-15/rapor_analiz.py $I/t{1..6} --out $I/rapor --etiket "iyileştirilmiş gerçekçi"
~/bapp/.venv-ros/bin/python $G/karsilastir.py --ideal $G/t{1..6} --gercekci $I/t{1..6} --out $I/rapor \
    --etiket-ideal "Eski gerçekçi" --etiket-gercekci "Yeni gerçekçi"
```

Dosyalar (`rapor/`): `kars1…4` (karşılaştırma), `sekil1…8` (yeni mod), `karsilastirma.md/json`, `tablolar.md`,
`kosular.csv`, `ozet.json`. Ham koşular: `../t1…t6`, başarısız ilk t3: `../t3_basarisiz`.

## 8. Bu oturumun bulguları ve devir notu (başka bir ajan/kişi için)

**Yapıldı:** 6 tohum koşuldu, analiz ve karşılaştırma üretildi, doğrulamalar (§2–§4) yapıldı, 2 düzeltme + 1 araç
iyileştirmesi push edildi (`yer_gorevi.py` kalkış denetimi, `gorev_tam.sh` `faz()` JSON kaçışı, `karsilastir.py`
`--etiket-*`). Analiz betikleri `analiz/` klasöründe (`~/bapp/.venv-ros/bin/python`, sim kökünden çalışır):

| Betik | Ne yapar |
|---|---|
| `dogrula.py <t1 t2 …>` | Koşu başına Hold, PX4 rüzgâr kestirimi, iniş yönü/sapması, engel payı, `home_ref` biası (kestirilen / ulog gerçek), σ95 kapsaması, ön ayar |
| `arsp2.py`, `loiter.py` | Sim hava hızı sensörünün rüzgârı yansıtmadığını gösterir (§4.2) |
| `yaw_ulg.py`, `yaw_zaman.py`, `yaw_tespit.py`, `yaw_ilk.py` | PX4 yaw hatasının uçuş boyu / tespit anındaki dağılımı (§2.5) |
| `dalis_neden.py` | Dalış geçişinin `yanal(e − b1)` ile ayrıştırması (§2.4) |
| `olcek.py` | GNSS enlem/boylamını gz izine karşı karşılaştırır (aşağıdaki not) |

**Tuzak (ölçüldü):** gz ENU izini enlem/boylamla karşılaştırırken `MapProjection`'ı doğrudan ENU'ya uygulamak ~%0,3
(−2,9 ‰) ölçek hatası verir (1000 m'de ~3 m), çünkü gz WGS84, `MapProjection` küre (R = 6 371 000 m) kullanır.
Dönüşümü `senaryo.enu_latlon` / `senaryo.gz_enu_ned` ile yap (`degerlendir_tam.py` böyle yapıyor). Dalış İHA'sının
doğma noktası (E −950 m) bu hatayı en çok etkileyen yerdir.

**Açık işler (öncelik sırasıyla):**
1. **Rüzgâra duyarlı keşif inişini simde sına.** Gazebo hava hızı sensörü rüzgârı vermiyor, PX4 rüzgârı ~0 görüyor.
   Seçenekler: `kesif_inis.py --ruzgar 0 -4` ile elle rüzgâr vererek tam koşu (özellikle t2: 270° seçildi, 137 m
   uzak indi) ya da sim hava hızı sensörünü rüzgârlı hıza çevirmek. Gerçek pitot'la ayrıca uçuşta doğrulanmalı.
2. **Dalış geçişini iyileştir.** Hata dalış eksenine dik düşüyor (yanal 2,4 m). Dalış İHA'sının kendi GNSS biası
   düzeltilmiyor; dalış İHA'sının marker füzyonunun dalış kontrolünü etkileyip etkilemediği koddan okunmadı
   (§2.4, tahmin).
3. **Pitch hatası artışını (0,20° → 0,61°) ve toplam ray-cast hatasındaki artışı (1,93 → 2,39 m) açıkla.**
   Neden bulunamadı.
4. **Yaw'ın kalkış sonrası ilk 1–2 dakikadaki geçici sapmasını doğrula** (EKF yaw yakınsaması / sert demir
   tahmini): uzun bekleme sonrası tarama ya da Hold değişikliği olmadan aynı tohumla tek bir sim koşusu yeterli.
5. **Tarama dönüş payı iyileştirmesinin tek başına katkısını ayrıştır** (eski tarama planıyla aynı tohum).
6. **Gerçek donanımda ölçülecekler:** boresight, gerçek kalkış noktası (RTK/jeodezik) ve hatası, dedektör ayarının
   GS kamerasında geçerliliği, gerçek pitot ile rüzgâr kestirimi.
7. `CLAUDE.md` / faz günlüğüne bu raporun bulguları henüz işlenmedi.

**Koşu süreci uyarısı:** Çok tohumlu koşu sürerken `gorev_tam.sh` gibi bash betiklerini düzenleme (bash betiği bayt
konumuyla okur; tohum 4'te bir satır kaydı, §5).
