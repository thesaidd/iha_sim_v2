# Sahte ArUco id'lerine karşı koruma

Üreten: `scripts/run_false_id.py --detector-preset gercekci` (geçiş tohumu 7, 24 geçiş, 10 Hz); süre 1319 s. Bölüm 1–2 `run_synth.py` §6 ve H3 ile AYNI tohumlu kareler (tohum 20261103). Dedektör `MarkerDetector` (aruco3 kapalı + CORNER_REFINE_SUBPIX, ön ayar `gercekci`), OpenCV 5.0. Doğru tespit = beklenen id ve 4 köşe gerçeğe < 3 px; geri kalan her tespit sahte.

## 1. OpenCV kod çözme ayarları

DICT_4X4_50'de `maxCorrectionBits` = 1; düzeltilen bit = int(1 × errorCorrectionRate). Varsayılan 0,6 → 0 bit: yalnız tam kod sözcüğü kabul ediliyor (en katı ayar). Çerçeve: int(16 × oran) hatalı çerçeve biti.

| ayar | karmaşa 8: sahteli kare | karmaşa 8: sahte | 120 karede sahte | H3 ROI sahte | tespit 100 m | tespit 110 m | tespit 120 m | tespit 130 m | tespit 140 m | tespit 150 m |
|---|---|---|---|---|---|---|---|---|---|---|
| varsayılan (0,6 / 0,35 / 5) | 3/40 | 3 | 5 | 0 | %100,0 | %100,0 | %100,0 | %99,9 | %100,0 | %99,4 |
| errorCorrectionRate 0 | 3/40 | 3 | 5 | 0 | %100,0 | %100,0 | %100,0 | %99,9 | %100,0 | %99,4 |
| errorCorrectionRate 1,0 | 11/40 | 15 | 25 | 0 | %100,0 | %100,0 | %100,0 | %99,9 | %100,0 | %100,0 |
| çerçeve hata oranı 0,15 | 3/40 | 3 | 5 | 0 | %100,0 | %100,0 | %100,0 | %99,9 | %100,0 | %99,4 |
| çerçeve hata oranı 0 | 3/40 | 3 | 5 | 0 | %100,0 | %100,0 | %100,0 | %99,9 | %99,9 | %99,0 |
| errorCorrectionRate 1,0 + çerçeve 0 | 11/40 | 15 | 25 | 0 | %100,0 | %100,0 | %100,0 | %99,9 | %99,9 | %99,6 |
| minOtsuStdDev 20 | 3/40 | 3 | 5 | 0 | %100,0 | %100,0 | %100,0 | %99,9 | %100,0 | %99,4 |

H3 sütunları: yükseklik başına 800 ROI karesi (nadir + eğik, mono + renkli).

- errorCorrectionRate 0 ile 0,6 birebir aynı; 1,0 (1 bit düzeltme) karmaşa 8'de sahteyi 3 → 15 çıkarıyor, 140–150 m tespitini %99,7 → %100,0 yükseltiyor. H3'ü bozmadan sahteyi azaltan bir errorCorrectionRate değeri YOK (varsayılan zaten en katı); varsayılan 0,6 kalıyor, `aruco.ERROR_CORRECTION_RATE` olarak açıkça yazıldı.
- Çerçeve hata oranını 0'a indirmek ne sahteyi ne H3'ü değiştiriyor: sahte desenlerin çerçevesi temiz siyah (karmaşadaki 'blok' nesnelerin yarısı siyah çerçeveli). minOtsuStdDev 20 9 sahteden birini eliyor. Sahteler OpenCV açısından kusursuz kod sözcüğü; kod çözme eşikleriyle ayrılamıyor.

## 2. Kare başına süzgeçler (aynı 120 kare, hedef marker id 0)

Hücre: sahte (süzgeçten geçen yanlış) tespitli kare / kare. Son sütun: gerçek marker'ın süzgeçten geçtiği kare.

| süzgeç | mono 0 | mono 2 | mono 8 | renkli 0 | renkli 2 | renkli 8 | gerçek marker korunan |
|---|---|---|---|---|---|---|---|
| süzgeçsiz (tüm id) | 0/20 | 1/20 | 1/20 | 0/20 | 1/20 | 2/20 | 120/120 |
| target_ids={0} | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 | 120/120 |
| target_ids={17} | 0/20 | 1/20 | 1/20 | 0/20 | 1/20 | 1/20 | 0/120 |
| {17} + biçim (oran ≤ 1,5, açı ≤ 25°) | 0/20 | 1/20 | 1/20 | 0/20 | 1/20 | 1/20 | 0/120 |
| {17} + boyut ±%20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/120 |
| {17} + boyut ±%15 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/120 |
| {0} + boyut ±%20 (gerçek marker kaybı?) | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 | 120/120 |

- Sahte tespitler (5): id 17×4, 36×1; kenar 12–26 px, kenar oranı ≤ 1,17, açı sapması ≤ 7,7°, zeminde kenar 0,74–1,52 m.
- Gerçek marker (100 m nadir): kenar oranı ≤ 1,030, açı sapması ≤ 1,5°, zeminde 1,967–1,988 m (köşelerin hafif içe biası). Biçim kontrolü sahteyi elemiyor (sahteler de kare); boyut kontrolü eliyor.
- id 17 (siyah kare + üst ortada 2×2 hücre beyaz leke) yapısal olarak en kolay taklit edilen id: tek beyaz lekeli koyu kare. Görev id'si seçerken bunun gibi az geçişli id'lerden kaçınılmalı; id 0 karmaşada hiç sahte üretmedi.

## 3. Geçiş simülasyonu: kareler arası onay

Her geçiş 51 kare (100 m, 5 s), karmaşa 8/100 m², 100 m, 10 Hz; mono/renkli dönüşümlü; hedef görüntüde ~30 kare. Marker 0'lı geçiş karelerinin 48/1224'inde sahte id var (17×45, 46×4, 37×1).

Sütunlar: doğru onay / geçiş; yanlış onay (onaylanan izin adaylarının çoğu sahte); onay gecikmesi = onay karesi − hedefin görüntüye ilk tam girdiği kare, medyan (en büyük), kare ve s; onay anında füzyon konumunun yatay hatası (medyan, m; yalnız göreli hata, poz biası yok); belirsizlik bayrağı kalkan geçiş; yönteme giren adaylar içinde sahteli kare / toplam kare; sahte izlerin son n karedeki en çok vuruşu (k'ya ne kadar yaklaştığı).

### A: marker 0, hedef 0

| yöntem | doğru onay | yanlış onay | gecikme kare | gecikme s | onay hatası m | belirsiz | sahteli kare | sahte iz en çok vuruş |
|---|---|---|---|---|---|---|---|---|
| ilk tespit | 24/24 | 0 | 0 (1) | 0,0 | – | 0 | 0/1224 | 0 |
| görüntü 3/5 | 24/24 | 0 | 2 (3) | 0,2 | – | 0 | 0/1224 | 0 |
| zemin 3/5 | 24/24 | 0 | 2 (3) | 0,2 | 1,03 | 0 | 0/1224 | 0 |
| zemin+boyut 3/5 | 24/24 | 0 | 2 (3) | 0,2 | 1,03 | 0 | 0/1224 | 0 |
| görüntü 5/10 | 24/24 | 0 | 4 (5) | 0,4 | – | 0 | 0/1224 | 0 |
| zemin 5/10 | 24/24 | 0 | 4 (5) | 0,4 | 0,69 | 0 | 0/1224 | 0 |
| zemin+boyut 5/10 | 24/24 | 0 | 4 (5) | 0,4 | 0,69 | 0 | 0/1224 | 0 |
| zemin+boyut±%10 5/10 | 24/24 | 0 | 4 (5) | 0,4 | 0,69 | 0 | 0/1224 | 0 |
| görüntü 8/15 | 24/24 | 0 | 7 (8) | 0,7 | – | 0 | 0/1224 | 0 |
| zemin 8/15 | 24/24 | 0 | 7 (8) | 0,7 | 0,56 | 0 | 0/1224 | 0 |
| zemin+boyut 8/15 | 24/24 | 0 | 7 (8) | 0,7 | 0,56 | 0 | 0/1224 | 0 |

### B: marker 17, hedef 17

| yöntem | doğru onay | yanlış onay | gecikme kare | gecikme s | onay hatası m | belirsiz | sahteli kare | sahte iz en çok vuruş |
|---|---|---|---|---|---|---|---|---|
| ilk tespit | 19/24 | 5 | 0 (1) | 0,0 | – | 0 | 44/1224 | 0 |
| görüntü 3/5 | 22/24 | 2 | 2 (3) | 0,2 | – | 3 | 44/1224 | 4 |
| zemin 3/5 | 22/24 | 2 | 2 (3) | 0,2 | 0,83 | 3 | 44/1224 | 4 |
| zemin+boyut 3/5 | 24/24 | 0 | 2 (3) | 0,2 | 0,77 | 0 | 1/1224 | 1 |
| görüntü 5/10 | 24/24 | 0 | 4 (5) | 0,4 | – | 1 | 44/1224 | 5 |
| zemin 5/10 | 24/24 | 0 | 4 (5) | 0,4 | 0,66 | 1 | 44/1224 | 5 |
| zemin+boyut 5/10 | 24/24 | 0 | 4 (5) | 0,4 | 0,66 | 0 | 1/1224 | 1 |
| zemin+boyut±%10 5/10 | 24/24 | 0 | 4 (5) | 0,4 | 0,66 | 0 | 1/1224 | 1 |
| görüntü 8/15 | 24/24 | 0 | 7 (8) | 0,7 | – | 1 | 44/1224 | 8 |
| zemin 8/15 | 24/24 | 0 | 7 (8) | 0,7 | 0,41 | 1 | 44/1224 | 8 |
| zemin+boyut 8/15 | 24/24 | 0 | 7 (8) | 0,7 | 0,41 | 0 | 1/1224 | 1 |

### C: marker 0, hedef 17 (hedef yok)

| yöntem | doğru onay | yanlış onay | gecikme kare | gecikme s | onay hatası m | belirsiz | sahteli kare | sahte iz en çok vuruş |
|---|---|---|---|---|---|---|---|---|
| ilk tespit | 0/24 | 11 | – | – | – | 0 | 43/1224 | 0 |
| görüntü 3/5 | 0/24 | 2 | – | – | – | 0 | 43/1224 | 4 |
| zemin 3/5 | 0/24 | 2 | – | – | – | 0 | 43/1224 | 4 |
| zemin+boyut 3/5 | 0/24 | 0 | – | – | – | 0 | 1/1224 | 1 |
| görüntü 5/10 | 0/24 | 1 | – | – | – | 0 | 43/1224 | 5 |
| zemin 5/10 | 0/24 | 1 | – | – | – | 0 | 43/1224 | 5 |
| zemin+boyut 5/10 | 0/24 | 0 | – | – | – | 0 | 1/1224 | 1 |
| zemin+boyut±%10 5/10 | 0/24 | 0 | – | – | – | 0 | 1/1224 | 1 |
| görüntü 8/15 | 0/24 | 1 | – | – | – | 0 | 43/1224 | 8 |
| zemin 8/15 | 0/24 | 1 | – | – | – | 0 | 43/1224 | 8 |
| zemin+boyut 8/15 | 0/24 | 0 | – | – | – | 0 | 1/1224 | 1 |

## Bulgular

- **Hedef id 0 (normal durum)**: karmaşa hiç id 0 üretmedi; `target_ids` tek başına kare başına sahteyi sıfırlıyor (bölüm 2), tüm yöntemler 24/24 geçişte doğru onay veriyor. k-of-n'in bedeli yalnız gecikme: 10 Hz'de 3/5 → 0,2 s, 5/10 → 0,4 s, 8/15 → 0,7 s.
- **Sahteler geçişte kalıcı**: tek karede rastgele görünen sahte 17, aynı zemin nesnesinden ardışık karelerde yeniden çözülüyor (sahte iz son n karenin neredeyse hepsinde vuruş alıyor). Yani sahte çoğunlukla kare kare rastgele değil, zeminde sabit bir 'ikinci marker' gibi davranıyor; zemin (Mahalanobis) ve görüntü kapısı onu kendi tutarlı izinde topluyor ama eleyemiyor. k-of-n yalnız tek tük çözülen sahteleri eliyor.
- **B (hedef id = sahte id, hedef var)**: ilk tespite güvenmek 5/24 geçişte yanlış hedef seçiyor; zemin 5/10 0, +boyut ±%20 0 yanlış onay. Kalıcı sahte gerçek hedefle birlikte k'ya ulaştığında `ambiguous` kalkıyor (0/24 geçiş): onay doğru ize kilitli kalsa da düğüm bu bayrakla uyarı vermeli / ek geçiş istemeli.
- **C (hedef id = sahte id, hedef yok)**: en kötü durum. İlk tespit 11/24, zemin 5/10 1/24, +boyut ±%20 0/24, ±%10 0/24 geçişte sahteyi onaylıyor. Boyutu ~2 m olan kalıcı sahte, gerçek marker'dan tek uçakla ayırt edilemez.

## Öneriler ve sınırlar

- Uçuşta `MarkerDetector(target_ids={görev id})` + `confirm.size_consistent` (±%20) + `GroundConfirmer(k=5, n=10)` (10 Hz'de ≥ 0,4–0,5 s gecikme); `ambiguous` bayrağı düğümde uyarı olarak yayınlanmalı. `ImageConfirmer` poz gerektirmeyen ön onay (`aruco_detector` düğümünde); zemin onayıyla aynı sonuçları verdi, kalıcı sahteyi o da ayıramaz.
- **Görev id'si seçimi asıl korumadır**: id 17 (siyah kare + kenar ortasında tek 2×2 beyaz leke) karmaşanın ürettiği sahtelerin çoğu; id 0 hiç üretilmedi. Hedef için çok geçişli (beyaz/siyah hücreleri dağınık) bir id seçilmeli, 17 gibi tek lekeli id'lerden kaçınılmalı.
- errorCorrectionRate 0,6 (0 bit) kalmalı; 1,0 sahteyi ~5 kat artırıyor, 150 m tespitine katkısı ~2 puan. Çerçeve biti oranı ve minOtsuStdDev etkisiz; OpenCV varsayılanı.
- Boyut toleransı: gerçek marker 1,97 m çıkıyor; ±%10 da gerçek marker'ı kaybetmedi ama zemin yüksekliği hatası (Δh/h) ve köşe biası nedeniyle varsayılan ±%20 bırakıldı; ±%10'un ek kazancı küçük (yukarıdaki C sayıları).
- Sentetik karmaşa ArUco'ya benzer blok desenlerini kasıtlı içeriyor (8/100 m² yoğun); gerçek arazide sıklık bilinmiyor, uçuş kayıtlarıyla doğrulanmalı. Poz hatası kare başına bağımsız çekildi (kovaryansla tutarlı, NEES ≈ 2); gerçekte yaw/GNSS biası kareler arası ilintili — ortak bias izi kaydırır, tutarlılığını bozmaz.
- Değerlendirme yalnız ray-cast gözlemiyle; PnP gözlemi de aynı `GroundConfirmer`'a verilebilir.

## Dosyalar

`false_id_filter.csv` (bölüm 1 `part=sweep`, bölüm 2 `part=filter`), `false_id_passes.csv` (geçiş × durum × yöntem).
