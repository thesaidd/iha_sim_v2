# Keşif uçuşları — uzak arama çemberi, tohumlu rastgele ArUco (2026-12-14/15)

Keşif İHA'nın (uav0, Tulpar, RPi Global Shutter + 6 mm, dik aşağı) yalnız **arama çemberinin merkezi (enlem/boylam) ve
yarıçapı** verilerek kalkış noktasından ~500 m ötedeki çembere gidip çim biçme deseniyle taraması, yerdeki 2 m ArUco
işaretini bulup konumunu kestirmesi, LoRa ile raporlaması, çemberden ayrılıp kalkış noktasına dönerek inmesi.
Gazebo Harmonic + PX4 v1.17 SITL + ROS 2 Jazzy, nominal ortam (`GERCEKCI=0`: rüzgâr yok, GNSS/EKF gürültüsü sim
varsayılanı). İkinci İHA (uav1) üste yerde durdu, bu çalışmada **uçmadı**.

![Beş koşunun kuşbakışı izi](iz_toplu.png)

*Şekil 1 — Son kodla beş koşu (k1b–k5b), Gazebo gerçek pozu, PX4 NED (uav0 home) [m]. Gri: el fırlatma + bekleme,
mavi: transit, yeşil: tarama, turuncu: tespit sonrası çıkış, mor: dönüş + iniş; kesikli kırmızı: arama çemberi (R 100 m);
siyah noktalar: 140 m direkler; gri diskler: binalar. Koşu başına ayrıntılı figür: `k*/iz.png`.*

## 1. Kurulum

| | |
|---|---|
| Arama çemberi | merkez 47.401208516, 8.541380541 (NED 360, −360; kalkışa 509 m, kerteriz 315°), R 100 m |
| Keşife verilen bilgi | yalnız `--merkez-lat --merkez-lon --daire` (orkestratör `senaryo.json`'un `gorev` bölümünden geçirir); keşif NED'e kendi EKF referansıyla çevirir (PX4 map_projection) |
| Marker | DICT_4X4_50 id 0, siyah kenar 2,00 m (+1 modül beyaz), çember içinde **tohumlu rastgele** konum (r = (R−5)·√u, düzgün alan) ve yaw (`senaryo.py --tohum N`); gerçek konum yalnız değerlendirmede kullanılır |
| Tarama | 100 m, şerit W 71 m (marker ≥ 34 px, kenar eşiği 15 px), 3 hat (±64,5 m, 0), uzatma 60 m, atlamalı sıra |
| Tespit + konum | bapp `aruco_geolocator`: ray-cast (piksel → PX4 attitude → zemin düzlemi), RLS füzyon, σ'ya ortak bias tabanı; PnP yalnız tanı |
| LoRa | 24 bayt TargetReport, SF7/125 kHz, 868 MHz g1 duty %1 (`lora_relay --mod paket`) |
| Çıkış | tespitte hat marker kestiriminin 60 m ötesine kadar sürer, sonra üs yönüne yay + düz bacak → Hold (marker'dan ≥ 250 m) |
| Dönüş + iniş | `kesif_inis --tirmanis seyir --yon-tercihi kisa`: üsse giderken 160 m'ye tırmanış → LOITER_TO_ALT → LAND, zorla disarm yalnız yerde + duruyorsa |

Tek komut (görsel: Gazebo penceresi uav0'ı izler + görev paneli; sonunda sim açık kalır):
```
cd ~/sim/iha_sim_v2
GOR=1 GPU=1 TOHUM=1 bash test/kesif_cember_2026-12-14/kesif.sh test/kesif_cember_2026-12-14/k1b
python3 test/kesif_cember_2026-12-14/ozet.py k1b k2b k3b k4b k5b          # tablolar (test klasöründen)
~/bapp/.venv-ros/bin/python test/kesif_cember_2026-12-14/iz_ciz.py <koşular> --toplu iz_toplu.png
```

**Değerlendirme gerçeği:** marker ve uçak gerçek konumu Gazebo'dan; gz ENU → PX4 NED dönüşümü **WGS84** (gz NavSat
enlem/boylamı → PX4 map_projection; bkz. §5.1). Hatalar geolocator'ın NED'inde (EKF referansı), yatay.

## 2. Sonuçlar — son kod, beş tohum (k1b–k5b)

### 2.1 Tespit

| koşu | tohum | marker–merkez m | sonuç | kare iletimi | tespit hattı (uçuş sırası) | tespit/beklenen kare (≥ 15 px) | tüm beklenen | sahte tespit | kenar px (medyan) |
|---|---|---|---|---|---|---|---|---|---|
| k1b | 1 | 34,8 | TAMAM | %83 | 3 | 31/31 | 31/31 | 0/3786 | 33,6 |
| k2b | 2 | 92,9 | TAMAM | %96 | 2 | 36/36 | 36/45 | 0/3890 | 34,5 |
| k3b | 3 | 46,3 | TAMAM | %89 | 2 | 32/33 | 32/33 | 0/3281 | 33,8 |
| k4b | 4 | 46,2 | TAMAM | %87 | 1 | 28/29 | 28/29 | 0/3332 | 33,9 |
| k5b | 5 | 75,0 | TAMAM | %84 | 2 | 21/21 | 21/25 | 0/3258 | 32,9 |

- "Beklenen kare": gerçek pozla izdüşümde marker tamamen görüntüde. Tarama geçişinde (marker ≥ 15 px)
  **148/150 (%98,7)**; sahte tespit **0/17 547** kare.
- Tüm beklenen karelerdeki 15 "kaçırılan" kare (k2b 9, k5b 4, k3b/k4b 1'er) dönüş tırmanışında **~155 m irtifa ve
  ~36° yatışta, marker ≈ 10 px** iken görüldü — tasarım eşiğinin (15 px) altında; CLAUDE.md'deki 19–28 px'te %0
  bulgusuyla tutarlı.
- Kare iletimi = geolocator'ın aldığı / `gs_kamera`'nın ürettiği kare; geçerlilik eşiği %75 (bkz. §4.2).

### 2.2 Konum doğruluğu

| koşu | ray-cast kare medyanı m (PX4 poz) | ray-cast gerçek pozla m | PnP medyan m (tanı) | PX4 \|roll\|/\|pitch\|/\|yaw\| hatası ° | **son rapor hatası m** | σ95 m | n_obs | hata/σ95 | raporların hata ≤ σ95 oranı |
|---|---|---|---|---|---|---|---|---|---|
| k1b | 0,39 | 0,05 | 0,40 | 0,21/0,01/0,20 | **0,40** | 1,65 | 31 | 0,24 | %100 |
| k2b | 0,54 | 0,05 | 0,71 | 0,26/0,05/0,44 | **0,54** | 1,65 | 36 | 0,33 | %100 |
| k3b | 0,64 | 0,07 | 0,90 | 0,24/0,10/0,44 | **0,61** | 1,70 | 32 | 0,36 | %100 |
| k4b | 0,96 | 0,05 | 1,03 | 0,08/0,44/0,56 | **0,97** | 1,68 | 28 | 0,58 | %100 |
| k5b | 1,02 | 0,05 | 1,12 | 0,11/0,42/0,58 | **1,04** | 1,74 | 21 | 0,60 | %100 |

- **Son LoRa raporu hatası: medyan 0,61 m, en çok 1,04 m (n = 5).** σ95 medyan 1,68 m; tüm koşularda gönderilen
  raporların **%100'ü** σ95 içinde.
- **Hata bütçesi:** aynı kareler GERÇEK pozla işlendiğinde ray-cast hatası 0,05 m (tespit + kamera modeli + köşe
  gürültüsü). Kalan ~0,4–1,0 m tamamen **PX4 attitude kestirimi** kaynaklı: 100 m'de 0,44° pitch ≈ 0,77 m.
  Tek geçişte attitude hatası kareler arasında ilişkili olduğundan füzyon (n_obs 21–36) onu küçültmüyor: son rapor
  hatası ≈ kare medyanı. Bu, "ortalama almak ortak biası düşürmez" ön görüsünü doğruluyor (H2: farklı yönlü
  geçişler / daire deseni bu bileşeni söndürmeli).
- σ95 temkinli (hata/σ95 0,24–0,60): σ'ya eklenen ortak bias tabanı (GNSS 0,3 m, att 0,3°, yaw 0,5°; sim değerleri)
  bu nominal ortamda gerçekleşen hatadan büyük. Gerçekçi ortamda bu oran büyümeli.
- PnP (tanı) ray-cast'ten iyi değil (medyan 0,40–1,12 m): 34 px'lik marker'da PnP'nin yönelim belirsizliği büyük.

### 2.3 Görev akışı ve süreler

| koşu | tarama başı s | tespit s | tespitten 250 m ayrılma s | iniş yönü ° | iniş–kalkış noktası m | disarm | toplam s | RTF |
|---|---|---|---|---|---|---|---|---|
| k1b | 56 | 298 | 34,8 | 35 | 1,7 | normal | 556 | 1,00 |
| k2b | 56 | 227 | 18,5 | 270 | 3,6 | normal | 454 | 1,00 |
| k3b | 51 | 230 | 22,4 | 270 | 13,1 | normal | 428 | 1,00 |
| k4b | 56 | 176 | 34,8 | 35 | 7,2 | normal | 427 | 1,00 |
| k5b | 56 | 228 | 18,1 | 35 | 3,3 | normal | 458 | 1,00 |

- Görev başarısı **5/5**: hepsinde tespit, rapor, çemberden ayrılma, iniş ve **normal** disarm (zorla disarm 0,
  devrilme 0). Toplam süre medyan 454 s (7,6 dk, başlatma hariç ~1,5 dk).
- Tarama fazı başından tespite 120–242 s; bunun 100–105 s'si transit + ilk hatta hizalama (bekleme Hold'unda rota
  kapısı dahil), kalanı tarama (ilk hattan tespite 20–138 s). Tespit 1.–3. hatta.
- Çemberden ayrılma (marker kestiriminden 250 m): medyan 22,4 s, en çok 34,8 s (çıkış dönüşü ~150° olduğunda).
- İniş kalkış noktasına medyan 3,6 m, en çok 13,1 m. 35° iniş yönü ilk kez uçuldu (3/3 başarılı); boyuna taşma
  (flare + gövde kayması) önceki ölçümlerle aynı mertebede.

## 3. Güvenlik bulgusu — tarama dönüşünde direk payı tükendi (k1b)

Gerçek izden (Gazebo) direklere en yakın yatay mesafe, direk tepesi + 15 m'nin altındaki irtifalarda:

| koşu | k1 | k2 | k3 | k4 | k5 | **k1b** | k2b | k3b | k4b | k5b |
|---|---|---|---|---|---|---|---|---|---|---|
| merkeze en yakın m (direk) | 53,1 D | 53,3 D | 53,0 D | 50,9 B | 52,7 D | **40,9 K** | 53,6 D | 53,7 D | 52,0 D | 51,4 D |

k1b'de hat 2 → 3 U dönüşünde (NED 155, −38; 100 m irtifa) uçak **K direğine 40,9 m** yaklaştı. Planlayıcı kuralı
dönüşler için plan ≥ 55 m (40 + 15 iz payı), gerçek ≥ 40 m; planda 55,4 m'ydi (keşif ajanı kuru planda "sınıra dayalı"
uyarısı vermişti), uçuşta dönüş ~14,5 m taştı ve **payın tamamı kullanıldı** (sınırın 0,9 m üstü). Rüzgârsız simde
tükenen pay gerçek uçuşta yetmez. **Öneri:** dönüş iz payını hat iz payına (25 m) eşitlemek ya da bu çember
merkezinde doğu uç uzatmasını kısaltmak; değişiklikten sonra tarama yeniden uçulmalı. (Bu düzeltme bu çalışmada
yapılmadı.)

## 4. Geliştirme koşuları (k1–k5) ve bulunan hatalar

İlk beş koşu da 5/5 TAMAM bitti, ama iki altyapı/planlama hatası ortaya çıktı; ikisi düzeltildi ve beş tohum son
kodla yeniden uçuldu (§2). İlk koşuların verisi klasörlerinde duruyor (`ozet_gelistirme.md`).

| koşu | kare iletimi | geçerli | tespit (≥ 15 px) | son rapor hata m | σ95 m | n_obs | not |
|---|---|---|---|---|---|---|---|
| k1 | %83 | evet | 8/8 | 0,96 | 2,31 | 8 | marker şerit kenarında, 8 gözlem |
| k2 | %90 | evet | 25/25 | 0,73 | 1,69 | 25 | |
| k3 | %64 | hayır | 15/15 | 0,25 | 1,82 | 15 | kare kaybı |
| k4 | %42 | hayır | 10/10 | 0,38 | 1,91 | 10 | kare kaybı + transitte ~1,3 km dolambaç |
| k5 | %22 | hayır | 1/1 | 2,32 | 6,04 | 1 | kare kaybı: tek gözlem, 22,8° yatışta |

### 4.1 Uzak çembere transitte dolambaç (k4) — düzeltildi
`alan_tarama --koridor-yok` yalnız tarama hatlarına uygulanıyordu; çembere transit (`qr_pass.transit` / `plan_via`)
eski düzenin "doğu kalkış koridorunu" (E 0–300, |N| < 40; öteki araç orijin pistindeyken) hâlâ denetliyordu. Kalkış
Hold'unun bazı noktalarından kuzeyden dolanan tüm kısa ara noktalar bu koridora takıldı ve tek açık aday (−78, −443)
oldu: k4 B direğinin yanından ~1,3 km dolandı (tespit 90 s gecikti). Düzeltme: `qr_pass.KORIDOR_AKTIF` bayrağı,
`alan_tarama --koridor-yok` onu kapatır; `kesif.sh` bayrağı verir (öteki araç uzak üste). Kuru test (`qr_pass_test`
§10): koridor açıkken 432 başlangıcın 4'ünde > 900 m dolambaç (k4 yeniden üretildi), kapalıyken 432/432 başarılı,
en uzun komut yolu 696 m. Uçuşta k4b: transit 476 m planlandı, tespit 176 s'de (k4: 276 s).

### 4.2 Biriken panel süreçleri → DDS kare kaybı (k3–k5) — düzeltildi
Görsel modda koşu sonunda panel (`gorev_paneli.py`) ve `gorev_durum.py` açık bırakılıyor, `launch_all.sh stop`
bunları kapatmıyordu; her yeni koşu bir panel daha ekledi ve hepsi 1456×1088 bgr8 (4,7 MB) görüntü konusuna abone
oldu. `gs_kamera` her koşuda ~6 Hz üretirken geolocator'a iletim %83 → %90 → %64 → %42 → **%22**'ye düştü
(geolocator "düşen 0" — kayıp DDS taşımasında). k5'te marker yalnız 1 karede (22,8° yatışta, 21 px) görüldü →
2,32 m. Düzeltme: `kesif.sh` başında eski panel/durum/kamera süreçleri kapatılır; son set iletimi %83–%96.
Geçerlilik ölçütü (`ozet.py`): iletim ≥ %75, altı özete girmez.

## 5. Diğer bulgular

### 5.1 gz ENU ≠ PX4 NED (çerçeve hatası, önceki sonuçları etkiler)
gz NavSat enlem/boylamı WGS84 teğet düzleminden hesaplar, PX4 küresel (R = 6 371 km) map_projection kullanır →
doğu ölçeği %0,29 farklı. Gz ENU (x −360, y 360) PX4'te (360,05, −358,94), fark 1,06 m; üs (−950, 200) için 2,8 m.
Eski değerlendiriciler ENU metresini NED metresi sayıyordu. `senaryo.py` artık PX4 NED'de örnekler, gz konumunu
WGS84 ile bulur; değerlendiriciler `--senaryo` ile WGS84 kullanır (`aruco_degerlendir --gz-donusum wgs84`).
**Önceki yayın sayısı düzeltmesi:** görev demosu g3 son rapor hatası **1,23 → 1,39 m** (yayımlanan 0,16 m iyimser);
gerçek pozla ray-cast 0,05 → 0,09 m. Kalıcı küçük etki: bapp metrik kamera kolunu NED'e eklerken ofsetin %0,29'u
kadar hata (30 cm kolda < 1 mm; ihmal edilebilir).

### 5.2 Yalıtım (bilimsel geçerlilik)
Keşif kodu marker gerçeğine erişmez: `gorev_alani.senaryo_gorev_oku` yalnız `gorev` bölümünü döndürür; kuru testler
`gercek` bölümü eksik/bozuk/farklıyken planın birebir aynı olduğunu doğrular; keşif modüllerinde `gercek`, `.sdf`,
`gz_gercek_poz` erişimi yok. Orkestratör keşife yalnız lat/lon/R'yi komut satırından geçirir.

## 6. Sınırlar (dürüst)
- **n = 5**, tek çember merkezi, tek irtifa (100 m), tek ışık/zemin; marker konumu rastgele ama çember sabit.
- **Nominal ortam:** rüzgâr yok, PX4 yatay konum hatası 0,04 m, attitude hatası ≤ 0,6°. Gerçek GNSS (RTK'sız 1–2,5 m)
  ve rüzgârda mutlak hata büyük olasılıkla 1–3 m (bkz. `test/aruco_tulpar_2026-11-24`, GERCEKCI=1). Bu set
  GERCEKCI=1 ile tekrarlanmadı.
- Tarama tek geçiş; attitude biası söndürülmedi (H2 deneyi yok).
- Tulpar gövde inişi gz'de düz zemin + kutu çarpışma; gerçek iniş/disarm ayrıca doğrulanmalı.
- §3'teki dönüş–direk payı sorunu açık.
- Görsel mod (Gazebo GUI + panel, GPU=1) açıkken RTF 1,00 tuttu; penceresiz koşu yapılmadı.

## 7. Dosyalar
- `kesif.sh` (orkestratör), `ozet.py` (tablolar), `iz_ciz.py` (figürler), `ozet_son.md/json`, `ozet_gelistirme.md`
- Koşu klasörleri `k1..k5`, `k1b..k5b`: `senaryo.json`, `olaylar.jsonl`, `tarama.log`, `tarama_iz.csv`,
  `tarama_sonuc.jsonl`, `kesif_inis.{log,json}`, `aruco_log/` (kareler, raporlar, gerçek poz, kare değerlendirmesi),
  `degerlendirme.{txt,json}`, `aruco_degerlendirme.md`, `iz.png`, `rtf.txt` (`uav0.ulg` depoya girmez)
