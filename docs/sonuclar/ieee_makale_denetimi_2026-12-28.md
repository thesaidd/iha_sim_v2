# `docs/makale/makale.docx` (IEEE sürümü) sayısal denetimi — 2026-12-28

**Denetlenen:** `main` dalındaki `docs/makale/makale.docx` (commit `b8e3669`, 2026-12-24,
15 sayfa, 7831 kelime, 9 tablo, 14 şekil).
**Denetleyen:** `bapp` deposu, `scripts/tutarlilik_denetle.py`, Word metni çıkarılarak.
**Sonuç:** **6 sayısal hata, 5 terim notu.** Makalenin yapısı, yöntemi ve istatistik disiplini
sağlamdır; hatalar belirli kalemlerdedir ve hepsi düzeltilebilir.

## Önce: bu makale bir şeyi bizden daha doğru yapmış

σ95 kapsaması **%79,9 (2318/2902)** yazılmış. Bu **doğrudur**. Depodaki üretilmiş tablo
(`docs/sonuclar/makale/karsilastirma.md`) ise ideal kol için `2317/2610 = %88,8` der; aradaki
fark tam olarak t6'nın 292 raporudur ve nedeni `test/makale_2026-12-23/paket.sh` içindeki
`'.*/t[0-9]+$'` süzgecinin, adı değiştirilmiş `t6_rtf_abort_haric` dizinini atlamasıdır
(bk. commit `5ade16b`). Yani IEEE makalesi ham veriden yeniden hesaplamış ve üretilmiş tablonun
hatasına düşmemiştir.

## Düzeltilmesi gereken altı kalem

| # | Makalede | Doğrusu | Kaynak |
|---|---|---|---|
| 1 | Hata bütçesi: kamera + tespit **1,23 m** (gerçekçi) | **0,69 m**, artı ayrı bir yedinci kalem: **zemin düzlemi varsayımı 0,63 m** | `docs/sonuclar/butce/karsilastirma.md` |
| 2 | "İdeal benzetimde … **yaw hatası 0,2°** mertebesindedir" | **1,12°** (ideal), 2,03° (gerçekçi) | `docs/sonuclar/makale/karsilastirma.md` Tablo K2 |
| 3 | LoRa röle gecikmesi **49,9 ms** (§III) | Görev `--mod paket` kullanır; 28 baytlık hava paketi için SF7/BW125'te **ToA 66,8 ms**. 49,9 ms JSON kipi tezgâhındandır | `bap_geo/lora.py`, tezgâh kaydı |
| 4 | Aynı 49,9 ms, §VI'da tekrar | aynı | aynı |
| 5 | Geometrik model uyumu **R² = 0,89–0,94** (öz) | Kol ve bileşen başına **0,834 / 0,975 / 0,896 / 0,950** (yalnız tutumdan kurulu model) | `analiz/istatistik.py` çıktısı |
| 6 | Aynı R² aralığı, katkılar listesinde tekrar | aynı | aynı |

### 1 numara neden önemli

Bu bir yuvarlama değil, bir **yanlış atıftır**. Zincir zemini EKF orijininin irtifasında düz kabul
eder; gerçekçi kolda GNSS düşey biası (yatayın 1,5 katı) orijin irtifasını ~1,5 m kaydırdığı için
varsayılan düzlem yanlıştır ve hata yatayda `Δh·tanθ` olarak döner. Bütçede yedinci bir kalem
olmadığı için bu, kameraya yazılmış. İdeal kolda aynı terim 0,02 m'dir.

Düzeltme makalenin **tezini güçlendirir**: kamera + tespit 0,69 m ile sapma hatasının (1,73 m)
beşte ikisidir, yani "kamerayı iyileştirmek tek başına yetmez" savı, tablonun gösterdiğinden
daha güçlüdür.

Ayrıştırma `analiz/butce.py` ile bağımsız üretildi ve iki sayısal denetimden geçti:
(a) gerçek poz + ideal köşeler işaret düzleminde kesiştirildiğinde hata 0,0000 m;
(b) betiğin yeniden hesapladığı toplam ile uçuşta kaydedilen ray-cast arasındaki RMS fark 0,0009 m
— yani betik uçuş kod yolunu birebir yeniden üretiyor.

## Terim notları (hata değil)

- "yanal açıklık" (3 yer) — `bapp` metinlerinde "yatay ofset" kullanılıyor; iki depo arasında
  tek terim seçmek okuru rahatlatır.
- "doğudan 4 m/s" (2 yer) — **doğrudur**; `launch_all.sh:64` ENU `-4 0` için birebir
  "DOĞUDAN 4 m/s" yazar. Yalnız vektörün kendisini de vermek belirsizliği kaldırır.

## İki makale sorunu

Şu anda üç metin var: bu IEEE sürümü (`main`), `docs/makale_taslak.md` (v2, **geçersiz
işaretlendi**) ve `bapp` deposundaki `docs/makale_v3_tam.md`. Üçü aynı veriyi anlatıyor ve
hepsi farklı yerlerde doğru/yanlış. Karar gerekiyor: hangisi tek metin olacak?

Bir öneri: IEEE sürümünün **biçimi ve üretim betikleri** (14 şekil 450 dpi, Word COM ile PDF,
22 Crossref kaynağı) korunsun; **sayıları** v3'ten alınsın. v3'ün ürettiği ek bölümler
(ArUco tespit tavanı, hedef tipi karşılaştırması, yineleme kohortu, 2×2 çarpanlı tasarım)
IEEE biçimine taşınsın.
