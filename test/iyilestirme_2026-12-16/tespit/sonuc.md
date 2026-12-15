# Gerçekçi kamerada ArUco tespit oranı — dedektör ayarı (2026-12-16, dal `iyilestirme-gercekci`)

**Sorun:** `gs_kamera --gercekci` (fıçı distorsiyon + boresight + Gauss bulanıklık σ 1 px + RGGB Bayer + shot 8 / read 3
DN + bilineer demozaik) ile keşif uçuşunda kare başı tespit %76 (ideal modda %98,6). Önceki statik ölçüm: bulanıklık
tek başına düşürmüyor, shot/read gürültüsü düşürüyor.

**Sonuç:** Kayıp, OpenCV'nin bit okumasından geliyor, kontur bulma ya da köşe inceltmeden değil. Varsayılan
`perspectiveRemoveIgnoredMarginPerCell = 0,13` ile hücre 4 px'e örneklenir ve yok sayılan kenar int(4 × 0,13) = **0 px**
olur. Yani hücre sınırındaki bulanık, demozaikli geçiş pikselleri de Otsu sayımına girer. 35 px'lik marker'da (hücre
≈ 5,8 px) gürültü bir biti çevirince `errorCorrectionRate 0,6` (DICT_4X4_50'de 0 bit düzeltme) kodu reddeder. Kenar
payını 1 px yapmak (oran 0,3, hücrenin iç 2×2 pikseli) Gazebo karelerinde tespiti **%91,6 → %100**'e çıkarıyor. Köşe
doğruluğu değişmiyor. Uyarlamalı eşik penceresini 3–23'ten 7–27'ye kaydırmak gürültüdeki yanlış dörtgenleri (köşe
hatası ≥ 3 px ile çözülen id 0) azaltıyor ve köşe RMS'ini biraz iyileştiriyor. İkisi bapp'e seçmeli
**`--detector-preset gercekci`** olarak eklendi; varsayılan değişmedi.

## Yöntem

1. **Ham kare yakalama** (`kare_yakala.py`): `kamera_test_W` (W_nadir_10 ile aynı 6 mm GS, 1456×1088, gz Gauss σ 0,012)
   `/world/default/create` ile eklendi, `set_pose` ile konumlandı, kareler `gz.transport13` ile alındı. Kareler
   gs_kamera işlemesinden ÖNCE alındı. Sim: `CAM=W10 ARUCO=1 GPU=1 ./launch_all.sh` (iha_arena_aruco, marker ENU
   (−60, −60)), iş bitince `./launch_all.sh stop`.
   - **Ayar kümesi:** h {95, 100, 105} m × yanal {0, +10, −20, +30} m × ψ {0, 20, 45}° × alt piksel kaydırma {(0, 0),
     (⅓, ½), (−⅔, ⅙)} px = **108 poz × 8 kare = 864 kare**. Marker kenarı 33,1–36,6 px.
   - **Doğrulama kümesi** (ayarda kullanılmadı): yan eğim {0, 6}° × h {98, 102} × yanal {5, 15, 25} m (+ eğim kayması)
     × ψ {10, 30, 60}°, rastgele alt piksel = **36 poz × 8 kare = 288 kare** (32,6–35,5 px).
   - Diske ±100 px ROI kaydedildi: kayıpsız npz, Bayer fazı korunsun diye başlangıç çift. Yanına beklenen köşeler ve 16
     tam ham kare PNG kondu, toplam 62 MB, `kareler/` (`.gitignore`: `test/*/*/kareler/`).
   - **Gerçek köşe = gz ideal iğne deliği:** f = 728 / tan(hfov/2), asal nokta ((W−1)/2, (H−1)/2). Sim kalibrasyonu
     (`w_nadir_10_sim.json`) asal noktayı (−0,24, −0,77) px kaçık kestiriyor. Deneme karelerinde ideal K ile tespit −
     beklenen ortalaması ≈ (0,00, 0,00) px çıktı, kalibrasyon K'siyle (−0,25, +0,77) px. Bu yüzden gerçek olarak ideal K
     kullanıldı.
2. **Çevrimdışı ayar** (`ayar.py`): her kareye gs_kamera zinciri uygulandı: bulanıklık 1,0 → RGGB → shot 8 / read 3 →
   demozaik. Gürültü tohumu kare başına 4 (tarama) ya da 8 (aday). Bütün varyantlar AYNI gürültülü ham mozaiği aldı, yani
   karşılaştırma eşleştirilmiş. ROI'de distorsiyon ihmal edildi. Tam kare denetimi `--tam`: 16 tam kare × 8 tohum,
   `gs_kamera.Geometri` ile `GERCEKCI_DISTORSIYON` ve `GERCEKCI_BORESIGHT_DEG` dahil. ROI 200 px olduğundan
   `min/maxMarkerPerimeterRate` 1456/200 ile tam kare eşdeğerine ölçeklendi. Dedektör: bapp `MarkerDetector` ayarları.
   Ölçütler:
   - doğru tespit = id 0 ve 4 köşe gerçeğe < 3 px,
   - köşe RMS = doğru tespitlerde, gerçeğe,
   - içe bias = (gerçek − ölçülen kenar)/2,
   - titreşim = aynı ham karede tohumlar arası köşe std'si, havuzlanmış,
   - sahte = target_ids'siz koşuda id ≠ 0 tespit ya da id 0 ama köşe ≥ 3 px.
3. **Sahte id** (bapp `scripts/run_false_id.py`, yeni `--detector-preset` bayrağı): varsayılan ve `gercekci` aynı tohumlu
   kareler üzerinde tam koşu yapıldı (karmaşa taraması, H3 100–150 m, 24 geçiş × 3 durum). Çıktı `sahte_id/`.
   Varsayılan koşu `bapp/results/synth/false_id_filter.md` ile birebir aynı çıktı.

## Varyant tablosu (ayar kümesi, 864 kare × 4 tohum = 3456; tam tablo `sonuc_ayar_hepsi.txt`)

| varyant | tespit | köşe RMS px | içe bias px | titreşim px | sahte |
|---|---|---|---|---|---|
| **taban (varsayılan)** | 3173/3456 %91,8 | 0,798 | 0,522 | 0,195 | 64 (hepsi id 0, yanlış dörtgen) |
| aTWin 3–23 adım 4 | %92,1 | 0,797 | 0,518 | 0,204 | 54 |
| aTWin 7–35 adım 7 | %95,4 | 0,797 | 0,519 | 0,202 | 0 |
| aTWin 3–43 adım 10 | %95,6 | 0,808 | 0,525 | 0,204 | 35 |
| aTWin 5–15 adım 5 | %83,6 | 0,785 | 0,516 | 0,188 | 0 |
| adaptiveThreshConstant 4 / 10 / 14 / 20 | %91,0 / 91,0 / 88,5 / 88,7 | 0,79–0,81 | ≈ | 0,18–0,20 | 0 |
| polygonalApproxAccuracyRate 0,05 / 0,08 | %91,8 / 91,8 | 0,798 | = | = | 66 / 69 |
| minOtsuStdDev 2 / 15, borderBitsRate 0,5, minCornerDist 0,02, minPerimRate 0,015 | %91,8 (etkisiz) | 0,798 | = | = | 64 |
| **perspectiveRemoveIgnoredMarginPerCell 0,3** (1 px) | **3456/3456 %100** | 0,789 | 0,519 | 0,185 | 0 |
| ignoredMargin 0,2 (int(0,8) = 0 px) | %91,8 (= taban) | 0,798 | | | 64 |
| pxPerCell 6 (0 px) / 6 + 0,2 (1 px) | %96,5 / %100 | 0,79 | | 0,185 | 24 / 0 |
| pxPerCell 8 (1 px) / 8 + 0,4 (3 px) | %99,9 / %100 | 0,789 | | 0,185 | 4 (id 25) / 0 |
| **marj 0,3 + aTWin 7–27/10 (= `gercekci`)** | **%100** | **0,779** | 0,513 | 0,185 | 0 |
| marj 0,3 + aTWin 7–35/7 / 9–29/10 / 7–23/8 | %100 | 0,779 | 0,513 | 0,18 | 0 |
| ön işleme Gauss σ 0,5 / 0,7 / 1,0 / 1,5 | %84,1 / 66,4 / 39,3 / 1,4 | 0,83–1,58 | 0,55–0,93 | | |
| Gauss σ 0,7 / 1,0, inceltme ham gride | %66,4 / 39,3 | 0,817 / 0,925 | | | |
| bilateral 5/25/3 / 5/50/3 | %90,4 / 78,9 | 1,00 / 1,18 | | 0,25 / 0,30 | 105 / 344 |
| median 3 (± ham inceltme) | %60,5 / 59,8 | 1,19 / 0,85 | | 0,36 / 0,24 | 161 / 184 |
| 2× büyütme lineer / kübik | %63,9 / 73,9 | 1,03 / 1,01 | | 0,39 / 0,41 | 0 |
| yeşil kanal | %91,9 | 0,814 | 0,510 | 0,256 | 13 |
| Bayer → gri (OpenCV) | %91,5 | 0,796 | | | 53 |
| demozaik EA | %92,1 | 0,860 | 0,561 | 0,214 | 88 |
| demozaik VNG | %97,6 | **0,731** | 0,469 | 0,204 | 9 |
| marj 0,3 + demozaik VNG | %100 | 0,729 | 0,468 | 0,202 | 0 |

- Bütün ön işlemeler (yumuşatma, büyütme, kanal seçimi) zararlı ya da etkisiz. Yumuşatma hücre geçişlerini
  genişletiyor, yani bit hatasının kaynağını büyütüyor.
- Demozaik dedektör seçimi değil, kameranın ISP'si yapıyor (Pi'de libcamera). VNG'nin köşe üstünlüğü (0,73 px) sim
  gs_kamera modelinin bir özelliği; bapp'e ön ayar olarak girmez.
- Taban "sahte"leri karmaşadan gelmiyor. Gerçek marker'ın yanlış dörtgenle (köşe hatası 3–5 px) id 0 olarak çözüldüğü
  karelerden geliyor, kare × tohumun %1,9'u. Bu kareler füzyona 3–5 px'lik (~0,2–0,3 m) hatalı gözlem sokardı.
  `gercekci` ile bu sayı 0.

## Önerilen ayar: `gercekci` (aday ölçümleri, 8 tohum)

| küme | ayar | tespit | köşe RMS px | içe bias px | titreşim (tohum / poz) px | yanlış dörtgen |
|---|---|---|---|---|---|---|
| ayar (108 poz, 6912) | varsayılan | %91,6 (6333) | 0,798 | 0,521 | 0,196 / 0,196 | 117 |
| | **gercekci** (bapp ön ayarı) | **%100 (6912)** | **0,778** | 0,512 | 0,184 / 0,183 | 0 |
| doğrulama (36 poz, eğim 0/6°, 2304) | varsayılan | %93,9 (2164) | 0,783 | 0,518 | 0,169 / 0,169 | 32 |
| | **gercekci** | **%100 (2304)** | **0,774** | 0,511 | 0,174 / 0,173 | 0 |
| tam kare, distorsiyon + boresight (16 × 8) | varsayılan | 107/128 (%83,6) | – | – | – | diğer id 0 |
| | **gercekci** | **128/128** | – | – | – | diğer id 0 |
| ideal (gürültüsüz, Bayer, 1728) | varsayılan / gercekci | %100 / %100 | 0,594 / 0,593 | 0,399 / 0,398 | 0 | 0 |

Taban kırılımında en zayıf poz %45 tespit gösterdi, `gercekci`'de en zayıf poz %100. Taban kaybı 105 m'de en büyük:
%86,8.

**Stres (ayar kümesi, 4 tohum):**

| shot / read / bulanıklık | varsayılan | yalnız marj 0,3 | gercekci | köşe RMS (v → g) |
|---|---|---|---|---|
| 8 / 3 / 1,0 (gercekci) | %91,8 | %100 | %100 | 0,798 → 0,779 |
| 12 / 4 / 1,0 | %90,7 | %99,9 | – | 0,853 → 0,843 (yalnız marj) |
| 8 / 3 / 1,4 | %40,5 | %99,5 | %99,9 | 1,227 → 1,085 |
| 16 / 6 / 1,2 | %73,4 | %99,1 | %99,7 | 1,182 → 1,108 |

Kenar payı asıl kazancı tek başına veriyor. Pencere kayması (7–27) ağır koşulda tespiti +0,4–0,6 puan artırıyor,
yanlış dörtgen sayısını 10 → 1 ve 21 → 8'e indiriyor, köşe RMS'ini 0,02–0,05 px düşürüyor.

**Sahte id** (`sahte_id/varsayilan` ↔ `sahte_id/gercekci`, `run_false_id.py`, OpenCV 5.0; sahte ARTMIYOR, azalıyor):

| ölçü | varsayılan | gercekci |
|---|---|---|
| karmaşa 8: sahteli kare / sahte | 7/40 / 8 | 3/40 / 3 |
| 120 tam karede sahte | 9 (id 17×8, 30×1) | 5 (id 17×4, 36×1) |
| H3 ROI sahte | 0 | 0 |
| H3 tespit 100 / 110 / 120 / 130 / 140 / 150 m | %100 / 99,9 / 99,9 / 99,8 / 99,2 / **97,5** | %100 / 100 / 100 / 99,9 / 100 / **99,4** |
| geçiş karelerinde (marker 0) sahteli kare | 185/1224 | 48/1224 |
| B (hedef 17 var): ilk tespit yanlış / zemin 5/10 yanlış / `ambiguous` | 10 / 1 / 5 | 5 / 0 / 0 |
| C (hedef yok): ilk tespit / zemin 5/10 / zemin+boyut 5/10 yanlış onay | 19 / 8 / 4 | 11 / 1 / 0 |
| bölüm 2 süzgeçsiz sahteli kare (mono 0/2/8, renkli 0/2/8) | 0/0/5, 0/1/2 | 0/1/1, 0/1/2 |

Tek tek hücrelerde küçük artış var: mono karmaşa 2'de sahteli kare 0 → 1. Toplamda sahte 2–4 kat azalıyor.
`target_ids={0}` ile iki ayarda da kare başına sahte 0, çünkü karmaşa id 0 üretmedi.

**Hız** (laptop, 1456×1088, tek iş parçacığı, gürültülü tam kare, medyan): varsayılan 8,6–9,0 ms,
`gercekci` 10,4–11,0 ms (+2 ms). Kenar payı değişikliğinin maliyeti ~0. Bedel pencere kaymasından geliyor: daha büyük
eşik penceresi daha çok kontur üretiyor. Pi 5'te oran benzer olmalı, ölçülmeli.

**Gerekçe:** `gercekci` tespiti iki kümede ve tam karede %100'e çıkarıyor. Köşe RMS'ini, içe biası ve titreşimi
bozmuyor, hafifçe iyileştiriyor. Yanlış dörtgen çözümlerini sıfırlıyor, sahte id'yi azaltıyor, 150 m tespitini
yükseltiyor. CLAUDE.md dedektör kararlarına dokunmuyor: aruco3 kapalı, CORNER_REFINE_SUBPIX, errorCorrectionRate 0,6.
Daha hafif bir alternatif yalnız `perspectiveRemoveIgnoredMarginPerCell 0,3` olurdu: hız aynı, nominal kazanç aynı,
ağır koşulda biraz zayıf. Bu alternatif ön ayar olarak eklenmedi.

## bapp değişiklikleri (varsayılan davranış AYNI)

- `bap_geo/aruco.py`:
  - `DETECTOR_PRESETS = {"gercekci": {perspectiveRemoveIgnoredMarginPerCell 0,3, adaptiveThreshWinSizeMin 7, Max 27,
    Step 10}}`, `DEFAULT_PRESET = "varsayilan"`, `PRESET_NAMES`.
  - `make_detector_params(..., preset=None)`; bilinmeyen ad → `ValueError`.
  - `MarkerDetector(..., preset=None)`, `.preset`.
- `bap_ros/aruco_geolocator_node.py`: `--detector-preset {varsayilan,gercekci}`, varsayılan `varsayilan`. `gercekci`
  seçilince açılışta günlüğe yazılır. `--log`'daki argüman dökümüne zaten giriyor.
- `scripts/run_false_id.py`: `--detector-preset` eklendi (işçi başlatıcısına geçer, rapor başlığında görünür).
- Testler:
  - yeni `tests/test_detector_preset.py` (5 test): varsayılan parametreler bayt bayt aynı; ön ayar yalnız kendi
    alanlarını değiştirir ve aruco3/SUBPIX/0,6 korunur; bilinmeyen ad reddedilir; bulanık + Bayer + gürültülü 35 px
    sentetikte 40 karede ön ayar ≥ 39 ve varsayılandan ≥ 5 fazla tespit eder; temiz karede köşe RMS'i varsayılandan
    kötü değil;
  - `tests/test_ros_adapt.py::test_node_detector_preset`.
  - `pytest -q`: **354 passed** (345 + 6 yeni + 3 başkasının `test_home_ref.py`'si).

**Sim'de kullanım:** `ARUCO_ARGS`'a ya da düğüm komut satırına `--detector-preset gercekci` eklenir. `launch_all.sh`
değiştirilmedi (kapsam dışı).

## Sınırlamalar

- **Sim gürültü modeli varsayım:** Gauss σ 1 px optik bulanıklık, shot 8 / read 3 DN, bilineer demozaik. Gerçek IMX296
  + libcamera ISP'nin demozaiği (keskinleştirme, gürültü azaltma, gama) farklı. Kenar payı etkisi hücre sınırındaki
  geçişin genişliğine bağlı, bu yüzden **GS kamerada (Pi) yeniden ölçülmeli**: aynı statik düzen, gerçek marker 100 m,
  kare başı tespit + köşe titreşimi, `--detector-preset varsayilan` ↔ `gercekci`. Ölçülmeden varsayılan yapılmamalı.
- Neden gz karelerinde düşüp bapp sentetiğinde (`bap_geo.synth`) düşmediği burada ayrıca incelenmedi. Gz render'ının
  marker dokusunu filtrelemesi (hücre geçişleri daha yumuşak) olası bir açıklama.
- Statik kamera: hareket bulanıklığı, uçuştaki gerçek yatış ve perspektif çeşitliliği yok. Eğim yalnız 0/6°, irtifa
  95–105 m. Uçuşta %76'nın ne kadarının bu ayarla kapanacağı bir `GERCEKCI=1` uçuşuyla (ör. `zincir.sh` +
  `ARUCO_ARGS`) doğrulanmalı. Bu iş kapsamında görev koşusu başlatılmadı.
- ROI değerlendirmesinde distorsiyon ihmal edildi. Tam kare denetimi 16 kareyle sınırlı ve yalnız tespit sayısına bakıyor.
- Sahte id değerlendirmesi sentetik karmaşa üzerinde (bapp `run_false_id.py`). Gerçek arazideki sahte sıklığı uçuş
  kayıtlarıyla doğrulanmalı.
- Hız laptopta ölçüldü, Pi 5'te ölçülmedi.

## Dosyalar

- `kare_yakala.py`, `kare_yakala.log`, `kare_yakala_dogrulama.log`; `kareler/` (git dışı, 62 MB: `poz_*.npz`,
  `tam_*.png`, `ozet.json`, `dogrulama/`).
- `ayar.py`. Gruplar: `esik`, `aday_bit`, `on_isleme`, `marj`, `pencere`, `demozaik`, `hepsi`, `aday`. Seçenekler:
  `--kume dogrulama`, `--tam`, `--gurultu SHOT READ BULANIKLIK`.
- Sonuçlar: `sonuc_ayar_hepsi.{json,txt}`, `sonuc_ayar_aday.json`, `sonuc_dogrulama_aday.json`, `sonuc_tam_aday.json`,
  `sonuc_ayar_marj*.json`, `sonuc_ayar_pencere*.json`.
- `sahte_id/{varsayilan,gercekci}/false_id_filter.{md,csv}`, `false_id_passes.csv`, `*.log`.
