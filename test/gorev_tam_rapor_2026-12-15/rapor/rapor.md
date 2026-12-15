# İki Sabit Kanatlı İHA ile ArUco Hedef Geo-Lokalizasyonu ve LoRa Tetiklemeli Dalış Görevi — Çoklu Tohum SITL Sonuçları

*Tarih: 2026-12-15 · Ortam: Gazebo Harmonic + PX4 v1.17.0 SITL + ROS 2 Jazzy (Ubuntu 24.04, WSL2, RTX 4050) ·
Koşular: 6 bağımsız tohum (t1 görsel modda, t2–t6 başsız) · Sim deposu `iha_sim_v2` @ f79a9e2, `bapp` @ a8121f6*

## Özet

Keşif İHA (Tulpar, 6 mm Global Shutter dik kamera) 100 m irtifada R = 100 m'lik arama çemberini tarayıp yerdeki
2×2 m ArUco işaretini (DICT_4X4_50) bulur, konumunu ray-cast + RLS füzyonuyla kestirip 24 baytlık LoRa raporu
(868 MHz, %1 görev döngüsü) olarak gönderir. Dalış İHA'sı (burunda 15° aşağı bakan 6 mm kamera) ilk rapor ulaştığı anda
kalkar, hedefe sabit açılı dalış yapar, dalışta işareti kendi kamerasıyla okur ve 3B 20 m'de çekilip üssüne iner.
Her tohumda işaret çember içinde farklı bir rastgele konum ve yönelimdedir; uçuş düğümleri yalnız çember merkezi ve
yarıçapını bilir.

**Sonuç (n = 6):** 6/6 koşu 19/19 görev fazını eksiksiz ve çarpışmasız tamamladı; dalış İHA engel payı ve iki İHA ayrımı
40 m kuralının her koşuda üstünde kaldı (keşif İHA'nın engel payı 39–52 m; bkz. gerçekçi rapor §4).
Gönderilen son hedef koordinatının gerçek işaret merkezine yatay hatası **ortalama 0,54 m** (medyan 0,48 m, en çok 0,86 m).
1 773 LoRa raporunun **%100'ünde** gerçek hata, raporlanan σ95 içinde kaldı. Dalış İHA'sı gerçek işaret merkezinin
**ortalama 0,33 m** (medyan 0,22 m, en çok 0,97 m) yanından geçti. Pull-up dip irtifası 13,5–14,2 m oldu
(güvenlik tabanı 8 m). Keşif kamerası, işaretin tam kadrajda olduğu karelerin %98,6'sında (143/145) tespit yaptı;
iki kamerada toplam 40 487 karede hiç sahte tespit olmadı.
Bu sonuçlar ideal sensörlü simülasyona aittir; sınırlamalar §5'te. Aynı 6 tohumun gerçekçi hata modeliyle
(`GERCEKCI=1`) sonuçları ve karşılaştırma: [`../../gorev_tam_gercekci_2026-12-15/rapor/rapor.md`](../../gorev_tam_gercekci_2026-12-15/rapor/rapor.md).

---

## 1. Deney düzeni

| Öğe | Değer |
|---|---|
| Keşif İHA (uav0) | Tulpar (pusher, ters-V), el fırlatma, 100 m tarama, 160 m dönüş; RPi GS IMX296 + 6 mm (f ≈ 1739 px, 1456×1088), dik aşağı |
| Dalış İHA (uav1) | PX4 `advanced_plane`, pistten kalkış (üs N 200 / E −950 m), 6 mm GS burunda 15° aşağı |
| Hedef | 2,00 m ArUco DICT_4X4_50 id 0, `senaryo.py --tohum N` ile çember içinde düzgün alan dağılımı + rastgele yaw |
| Görev bilgisi | Yalnız çember merkezi (47,401208516°; 8,5413805414°) ve R = 100 m. Gerçek konum yalnız değerlendirmede okunur |
| Geo-lokalizasyon | `bapp` `aruco_geolocator_node`: ArUco (subpix) → ray-cast → RLS füzyonu, σ95 ortak bias terimleriyle |
| Haberleşme | `lora_tx_node` 24 bayt `TargetReport` (CRC-16) → `lora_relay.py --mod paket` (SX1262 SF7/125 kHz ToA, ETSI g1 %1) |
| Denetim | Yalnız PX4 Offboard `TrajectorySetpoint` + yerleşik AUTO modlar (özel L1/TECS yok) |
| Gerçek veri | Gazebo model pozu (`gz_gercek_poz.py`, WGS84 → PX4 NED), tüm hata ölçümleri buna göre |
| Hata modeli | `GERCEKCI=0`: distorsiyon, boresight, GNSS/magnetometre biası ve rüzgâr **kapalı** |

Ölçütler: yatay hata = kestirilen enlem/boylamın gerçek işaret merkezine, işaret merkezli PX4 `map_projection`
düzleminde uzaklığı; *geçiş* = dalış İHA'sının gerçek işaret merkezine en küçük yatay uzaklığı; *dip irtifa* =
hedefe 250 m yataydan yakınken en düşük gerçek yer irtifası; *iki İHA ayrımı* = ikisi de havadayken eşzamanlı en küçük
gerçek 3B uzaklık.

## 2. Sonuçlar

### 2.1 Görev başarısı

![Şekil 1](sekil1_yorungeler.png)

*Şekil 1 — Altı tohumun kuşbakışı gerçek yörüngeleri. Mavi: keşif İHA, turuncu: dalış İHA, kırmızı kesikli: arama
çemberi, yeşil kare: gerçek işaret, siyah/gri: 140 m direkler ve binalar.*

| Koşu | Tohum | Sonuç | Faz | İlk tespit [s] | LoRa → kalkış [s] | Trafik kapısı | Toplam [s] | RTF | Çarpma/ihlal |
|---|---|---|---|---|---|---|---|---|---|
| t1 | 1 | TAMAM | 19/19 | 319,0 | 1,4 | bekledi, açıldı | 629 | 0,90 | yok |
| t2 | 2 | TAMAM | 19/19 | 178,1 | 1,5 | bekledi, açıldı | 477 | 0,95 | yok |
| t3 | 3 | TAMAM | 19/19 | 253,9 | 1,1 | bekledi, açıldı | 595 | 0,89 | yok |
| t4 | 4 | TAMAM | 19/19 | 194,3 | 1,1 | bekledi, açıldı | 504 | 0,89 | yok |
| t5 | 5 | TAMAM | 19/19 | 232,2 | 0,7 | açık | 481 | 0,94 | yok |
| t6 | 6 | TAMAM | 19/19 | 231,0 | 0,7 | açık | 478 | 0,93 | yok |

*Tablo 1 — Koşu başına görev sonucu. Zamanlar duvar saatiyle hazırlıktan itibaren (sim RTF ≈ 0,9). "Trafik kapısı":
dalış İHA'sı dalış kapısına vardığında keşif İHA koridorda ise 60 m bekleme çemberinde beklemiştir.*

![Şekil 2](sekil2_zaman_cizelgesi.png)

*Şekil 2 — 19 fazlı görev çizelgesinin iki İHA için eşzamanlı zaman çizgisi. Yıldız: ilk ArUco tespiti; nokta: dalışta ilk okuma.*

Dalış İHA'sı ilk LoRa raporundan ortalama **1,08 s** (0,7–1,5 s) sonra kalkış komutu aldı. Görev 477–629 s sürdü;
farkın büyük kısmı, işaretin çemberdeki konumuna bağlı tespit zamanından (178–319 s) gelir.

### 2.2 Hedef koordinatı doğruluğu

| Koşu | Gerçek enlem | Gerçek boylam | Kestirilen enlem | Kestirilen boylam | ΔN [m] | ΔE [m] | Hata [m] | σ95 [m] | n_obs | σ95 içinde |
|---|---|---|---|---|---|---|---|---|---|---|
| t1 | 47,4013885 | 8,5410019 | 47,4013887 | 8,5410076 | +0,02 | +0,43 | **0,44** | 1,68 | 21 | 313/313 |
| t2 | 47,4019994 | 8,5409831 | 47,4019984 | 8,5409729 | −0,11 | −0,77 | **0,77** | 1,64 | 31 | 301/301 |
| t3 | 47,4008077 | 8,5412117 | 47,4008141 | 8,5412051 | +0,70 | −0,49 | **0,86** | 1,68 | 34 | 344/344 |
| t4 | 47,4015394 | 8,5417508 | 47,4015370 | 8,5417470 | −0,27 | −0,28 | **0,39** | 1,68 | 31 | 313/313 |
| t5 | 47,4011737 | 8,5403857 | 47,4011783 | 8,5403871 | +0,51 | +0,11 | **0,52** | 1,74 | 22 | 252/252 |
| t6 | 47,4015409 | 8,5403692 | 47,4015427 | 8,5403666 | +0,20 | −0,19 | **0,28** | 3,00 | 4 | 250/250 |

*Tablo 2 — Gerçek ve LoRa ile gönderilen son kestirim (WGS84). n_obs: füzyondaki kare sayısı.*

![Şekil 3](sekil3_konum_kestirimi.png)

*Şekil 3 — İşaret merkezli ±4 m yakın plan. Gri: keşif kamerası kare başı ray-cast; açık turuncu: dalış kamerası kare
başı ray-cast; mavi yıldız: dalış hedefi olarak kilitlenen son LoRa raporu ve σ95 çemberi; turuncu artı: dalış İHA'sının
kendi füzyonu. Yeşil kare: 2×2 m işaretin gerçek ayak izi.*

Altı koşunun altısında da gönderilen hedef, 2×2 m işaretin kendi ayak izinin içine düştü. t3'te ΔN = +0,70 m ile
kenara yaklaştı.

![Şekil 4](sekil4_rapor_yakinsama.png)

*Şekil 4 — Sol: füzyondaki gözlem sayısına göre gerçek hata (düz) ve raporlanan σ95 (noktalı). Sağ: son rapor hatası,
σ95 ve σ95 içinde kalan rapor oranı.*

![Şekil 5](sekil5_dogruluk_ozeti.png)

*Şekil 5 — Zincirin her aşamasında yatay hata (6 tohum). Kare başı ray-cast n = 143, diğerleri koşu başına bir değer.*

### 2.3 Tespit performansı

| Koşu | Keşif tespit / beklenen | Keşif sahte | Kare başı ray-cast medyan [m] | Dalış okuma [kare] | Okuma maks. [px] | İlk okuma 3B [m] | Dalış sahte |
|---|---|---|---|---|---|---|---|
| t1 | 21/22 (%95,5) | 0/2790 | 0,41 | 14 | 90 | 63,6 | 0 |
| t2 | 31/31 (%100) | 0/3538 | 0,80 | 27 | 103 | 74,6 | 0 |
| t3 | 34/35 (%97,1) | 0/3795 | 0,87 | 21 | 99 | 68,4 | 0 |
| t4 | 31/31 (%100) | 0/3291 | 0,40 | 24 | 80 | 70,1 | 0 |
| t5 | 22/22 (%100) | 0/3564 | 0,50 | 23 | 95 | 73,6 | 0 |
| t6 | 4/4 (%100) | 0/3379 | 0,28 | 21 | 80 | 67,6 | 0 |

*Tablo 3 — "Beklenen": işaretin dört köşesi de görüntü içindeyken. 100 m'de işaret kenarı 33–35 px.*

![Şekil 7](sekil7_tespit.png)

*Şekil 7 — Sol: dalış kamerasında okunan karelerde işaret kenarı ile 3B uzaklık (noktalı: dik bakışta f·L/d üst sınırı;
15° eğik bakışta perspektif kısalması nedeniyle ölçüm altında kalır). Sağ: keşif kamerasında kare başı tespit oranı ve
H3 hedefi (%90).*

Toplam keşif tespit oranı %98,6 (143/145) ile H3 hipotezinin (100 m'de kare başına %90+) bu koşullarda sağlandığını
gösterir. Dalış kamerası işareti 64–75 m uzaklıktan (~25 px) okumaya başladı ve dalış başına 14–27 kare okudu
(medyan 22). Tohum 1 ayrıntısına göre okuma, işaret kenarı 40 px'i geçince %100'e çıkar (§3).

### 2.4 Dalış doğruluğu

| Koşu | Kilitli hedef hatası [m] | Hatanın yanal bileşeni [m] | Gerçek yatay geçiş [m] | Durma 3B (PX4) [m] | Gerçek dip irtifa [m] | Dalışta yanal maks. [m] |
|---|---|---|---|---|---|---|
| t1 | 0,43 | +0,14 | **0,16** | 19,99 | 14,16 | 0,2 |
| t2 | 0,78 | −0,28 | **0,41** | 19,84 | 13,66 | 0,2 |
| t3 | 0,86 | −0,81 | **0,97** | 19,87 | 14,04 | 0,2 |
| t4 | 0,39 | +0,15 | **0,11** | 19,83 | 13,97 | 0,1 |
| t5 | 0,52 | −0,44 | **0,28** | 19,99 | 13,68 | 0,2 |
| t6 | 0,27 | −0,26 | **0,06** | 19,82 | 13,50 | 0,2 |

*Tablo 4 — Yanal bileşen: kilitlenen hedef hatasının dalış hattına dik bileşeni.*

![Şekil 6](sekil6_dalis_profilleri.png)

*Şekil 6 — Üst: dalış hattı ekseninde irtifa profilleri (s = 0 gerçek işaret hizası), okuma kareleri ve pull-up dip
noktaları. Alt: gerçek işaret merkezine göre yanal sapma.*

Dalış İHA'sı kilitlediği hedefi hat boyunca en çok 0,2 m yanal sapmayla izledi. Bu yüzden gerçek geçiş hatası
neredeyse yalnız hedef kestiriminin hatta dik bileşeninden gelir; boyuna bileşen, uçak hedef hizasından geçtiği için
geçişi etkilemez. t3'teki 0,97 m'lik geçiş, kestirim hatasının neredeyse tamamen yanal (−0,81 m) olmasından kaynaklanır.

### 2.5 Güvenlik

| Koşu | İki İHA min. 3B [m] | Keşif engel min. [m] | Dalış engel min. [m] | Keşif iniş sapması [m] | Dalış iniş sapması [m] |
|---|---|---|---|---|---|
| t1 | 136,6 | 39,2 | 286,7 | 4,25 | 10,57 |
| t2 | 97,7 | 51,6 | 355,0 | 6,41 | 9,54 |
| t3 | 481,0 | 51,2 | 218,8 | 4,29 | 12,81 |
| t4 | 142,8 | 49,8 | 264,3 | 4,65 | 4,51 |
| t5 | 338,9 | 51,3 | 305,0 | 10,90 | 12,63 |
| t6 | 344,1 | 49,9 | 341,0 | 3,02 | 5,91 |

*Tablo 5 — Gazebo gerçeğinden güvenlik ölçütleri. Ayrım kuralı ≥ 40 m. İniş sapması: kalkış noktasına uzaklık.
Keşif engel payı t1'de 39,2 m (direk K) ile kuralın hemen altında; diğerlerinde kalkış Hold'unda direk D'ye
~50 m. Değerlendirme bayrağı keşif engel payını içermez.*

![Şekil 8](sekil8_ayrim.png)

*Şekil 8 — İki İHA havadayken eşzamanlı gerçek 3B uzaklık (log ölçek). En küçük değer 97,7 m (t2), kural 40 m.*

Dört koşuda dalış İHA'sı dalış kapısına vardığında keşif İHA hâlâ koridorun yakınındaydı. Canlı trafik kapısı dalışı
bekletti ve koridor açılınca dalış başladı. En küçük ayrım 97,7 m ile kuralın 2,4 katı oldu.

### 2.6 Tohumlar arası istatistik (n = 6)

| Ölçüt | Ortalama | Std | Medyan | Min | Maks |
|---|---|---|---|---|---|
| Son LoRa raporu yatay hata [m] | 0,54 | 0,23 | 0,48 | 0,28 | 0,86 |
| Son LoRa raporu σ95 [m] | 1,90 | 0,54 | 1,68 | 1,64 | 3,00 |
| İlk LoRa raporu yatay hata [m] | 0,53 | 0,27 | 0,48 | 0,28 | 0,91 |
| Dalış İHA kendi füzyon hatası [m] | 0,54 | 0,38 | 0,47 | 0,16 | 1,00 |
| Dalış gerçek yatay geçiş [m] | 0,33 | 0,34 | 0,22 | 0,06 | 0,97 |
| Dalış durma 3B (PX4) [m] | 19,89 | 0,08 | 19,86 | 19,82 | 19,99 |
| Dalış gerçek dip irtifa [m] | 13,84 | 0,26 | 13,82 | 13,50 | 14,16 |
| Dalışta okunan kare | 21,7 | 4,4 | 22 | 14 | 27 |
| İlk tespit zamanı [s] | 234,8 | 49,7 | 231,6 | 178,1 | 319,0 |
| LoRa → kalkış tepkisi [s] | 1,08 | 0,34 | 1,10 | 0,70 | 1,50 |
| İki İHA min. 3B ayrım [m] | 256,9 | 153,2 | 240,9 | 97,7 | 481,0 |
| Keşif iniş sapması [m] | 5,59 | 2,82 | 4,47 | 3,02 | 10,90 |
| Dalış iniş sapması [m] | 9,33 | 3,45 | 10,05 | 4,51 | 12,81 |
| Toplam görev süresi [s] | 527,4 | 67,1 | 492,6 | 477,0 | 628,9 |

*Tablo 6 — Faz bazında zamanlar `tablolar.md` Tablo 6'da, tüm sayısal alanlar `kosular.csv` ve `ozet.json`'da.*

## 3. Tohum 1 ayrıntısı (görsel koşu)

![Şekil 9](sekil9_t1_ayrinti.png)

*Şekil 9 — Tohum 1: kuşbakışı yörünge, bekleme çemberi H ve üsler (sol); eşzamanlı irtifa profili ve dalışta okuma
anları (sağ üst); dalış hattı kesiti, okuma penceresi ve pull-up dip noktası (sağ alt).*

Bu koşu Gazebo penceresi ve canlı görev paneli açıkken yapıldı (RTF 0,90). İşaret çember merkezine 34,8 m uzakta,
−85° yönelimdeydi. Keşif İHA işareti 319. saniyede, üç hatlı planın 3. hattında buldu.

| Ölçüt | Keşif kamerası (100 m, dik) | Dalış kamerası (15° eğik) |
|---|---|---|
| Tespit / beklenen | 21/22 (30–35 px'te %91,7; 35–40 px'te %100) | 14 kare; ≥ 40 px'te 13/13 (%100), < 35 px'te 0/6 |
| Sahte tespit | 0/2790 kare | 0/1952 kare |
| Kare başı ray-cast hatası (PX4 pozu) | medyan 0,41 m, en çok 0,75 m | medyan 1,15 m, en çok 1,68 m |
| Aynı, Gazebo gerçek pozuyla | medyan 0,05 m | medyan 0,28 m |
| PX4 tutum hatası (medyan) | roll 0,17°, pitch 0,20°, yaw 0,62° | roll 0,02°, pitch 0,32°, yaw 0,78° |
| Füzyon sonucu | 0,44 m (σ95 1,68 m, 21 gözlem) | 1,00 m |

Gerçek pozla hesaplanan ray-cast hatasının çok küçük olması (0,05 / 0,28 m), tespit ve kamera modelinin doğru
çalıştığını gösterir. Kalan hatanın ana kaynağı PX4 EKF tutum kestirimidir (özellikle yaw).

## 4. Bulgular ve tartışma

1. **Hedef hatası ortalamayla küçülmüyor.** Şekil 4'te gerçek hata gözlem sayısı arttıkça azalmıyor, hafifçe artıyor
   (ör. t1: 2 gözlemde 0,29 m → 21 gözlemde 0,44 m). Bir geçiş boyunca PX4 tutum hatası yavaş değiştiği için kareler
   arasında ilişkilidir; ortalama alma bu ortak biası söndürmez. σ95 ise ortak bias terimleri sayesinde 1,6–1,7 m'de
   tabanlanır ve gerçek hatanın üstünde kalır (hata/σ95 ≤ 0,7). Bu, belirsizliğin tutarlı ama simde temkinli olduğunu
   gösterir. Daire deseniyle farklı yönlerden gözlem (H2) bu biası azaltmanın doğrudan yoludur.
2. **Dalış doğruluğunu hedefin yanal hatası belirliyor.** Dalış İHA'sı Offboard ile hedefi ≤ 0,2 m sapmayla izlediğinden
   gerçek geçiş ≈ kestirim hatasının hatta dik bileşeni (Tablo 4). Dalış yönü, rapordaki kovaryans elipsinin dar
   ekseni yönünde seçilirse geçiş hatası daha da düşer.
3. **Dönüşte, kadraj kenarında tespit (t6).** t6'da işaret, hat 2'ye giriş dönüşünün sonunda, 10–20° yatışta ve
   66 m yanal uzaklıkta görüldü. Yalnız 4 kare (25 px) elde edildi; çıkış hemen başladığı için yeni gözlem gelmedi.
   Hata yine 0,28 m oldu ve filtre az gözlemi doğru yansıtarak σ95'i 3,0 m'ye büyüttü. Az gözlemle elde edilen
   kestirimin σ95'i büyük olsa da dalış başarılı oldu (geçiş 0,06 m).
4. **Eğik kamera tutuma daha duyarlı.** Dalış kamerasının kendi füzyon hatası (0,16–1,00 m) keşiften büyük değil
   ama daha değişken. Tohum 1'de gerçek pozla 0,28 m, PX4 pozuyla 1,15 m. 30–65 m eğik mesafede 0,3° pitch ve
   0,8° yaw hatası metre düzeyinde kaymaya yol açar. Kare başı kestirimler Şekil 3'te dalış yönünde bir çizgi
   boyunca diziliyor; bu, uzaklık değiştikçe değişen tutum/zaman kaynaklı bir boyuna hataya işaret eder. Dalış
   kamerası şimdilik yalnız doğrulama (okuma) amaçlıdır, yönlendirmede kullanılmaz.
5. **Tespit güvenilirliği.** 100 m'de 33–35 px'lik işaret, tam kadrajdayken %98,6 oranında tespit edildi; iki kamerada
   40 487 karede sıfır sahte tespit. Kaçırılan 2 kare (t1, t3) ~34 px beklenen boyuttaydı.

## 5. Geçerlilik sınırları

- **İdeal sensörler.** Koşular `GERCEKCI=0` ile yapıldı: lens distorsiyonu, boresight hatası, hareket bulanıklığı,
  GNSS biası/gezinmesi, magnetometre biası ve rüzgâr yok. Bu nedenle mutlak hatalar (≈ 0,5 m) gerçek uçuş için
  **iyimser bir alt sınırdır**. RTK'sız GNSS biası tek başına 1–2,5 m'dir ve ortalama almayla düşmez. Aynı zincirin
  `GERCEKCI=1` ile koşturuldu: hedef hatası medyan 1,96 m, geçiş 1,21 m (gerçekçi rapor).
- **Örneklem.** n = 6 tohum; istatistikler betimleyicidir, güven aralığı vermek için örneklem küçüktür.
- **Düz zemin ve bilinen irtifa.** Ray-cast düz zemin varsayar; sim zemini düzdür.
- **Zaman.** Faz zamanları duvar saatiyledir (RTF 0,89–0,95), sim zamanı ~%5–10 daha kısadır.
- **Gerçek veri.** Tüm hatalar Gazebo model pozuna göredir. Gazebo WGS84 ile PX4 küresel projeksiyonu arasındaki
  %0,29'luk ölçek farkı, değerlendirmede enlem/boylam üzerinden tam dönüşümle giderildi.

## 6. Tekrarlanabilirlik

```bash
cd ~/sim/iha_sim_v2
# tohum 1, görsel (Gazebo + canlı görev paneli)
GOR=1 GPU=1 TOHUM=1 bash test/gorev_tam_2026-12-15/gorev_tam.sh test/gorev_tam_2026-12-15/t1_gorsel
# tohum 2–6, başsız, ardışık
bash test/gorev_tam_rapor_2026-12-15/calistir.sh 2 3 4 5 6
# tablolar + şekiller
source /opt/ros/jazzy/setup.bash && source ~/ros2_ws/install/setup.bash
R=test/gorev_tam_rapor_2026-12-15
~/bapp/.venv-ros/bin/python $R/rapor_analiz.py $R/t1 $R/t2 $R/t3 $R/t4 $R/t5 $R/t6 --out $R/rapor
```

Dosyalar (`rapor/`): `sekil1…9` (PNG 300 dpi + PDF vektör), `tablolar.md`, `kosular.csv` (koşu başına tüm ölçütler),
`ozet.json`. Ham veriler her `tN/` klasöründe (`aruco_log*/`, `olaylar.jsonl`, `tam_degerlendirme.json`,
`uavN.ulg`).
