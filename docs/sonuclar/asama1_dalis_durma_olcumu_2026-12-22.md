# Aşama 1 — Dalış durma mesafesinin gerçek pozla ölçümü ve PX4–gerçek farkının nedeni (2026-12-22)

Kod: `lora_yaklasma.py` (durma kaydına sim zaman damgası + ham veri), `test/gorev_tam_2026-12-15/degerlendir_tam.py`
(`dalis_durma_gercek`), kuru test `gorev_cember_dalis_test.py` (26 → 32 ✔).
Veri: `test/dalis_olcum_2026-12-22/t1` — tohum 1, `GERCEKCI=1 IYILESTIRME=1`, 19/19 faz, ihlal yok, RTF ort 0,919.

## 1. Ne eklendi

Düğüm durma kararını yalnız PX4 kestirimiyle kaydediyordu (`durma.3b_m`). Artık **karar anının** sim zaman damgası
(`t_sim`; PX4 timestamp = gz sim saati), PX4'ün o andaki kendi konumu, hedef aldığı kestirim ve EKF referansı da
kaydediliyor. Değerlendirici bu anı `gercek_poz.csv`'den okuyup gerçek mesafeyi **doğrudan gz ENU metrelerinde**
hesaplıyor; harita izdüşümü kullanılmıyor (küre/WGS84 ölçek farkı uzak orijinde yapay metre üretir).

Fark, ikisi de gerçek pozla ölçülen iki kaynağa ayrıştırılıyor: uav1'in kendi konum hatası ve hedef kestirim hatası.
Ölçümün kendisi sentetik izde bilinen ofsetlerle doğrulandı (kuru testte 6 doğrulama): kusursuz girdide fark ve
ayrıştırma 0,00–0,02 m, verilen 2,0 / 1,0 / 3,0 m ofsetler 0,05 m içinde geri ölçülüyor.

Eski koşularda `t_sim` olmadığı için ölçüm yapılamıyor; değerlendirici çökmeden not düşüyor.

## 2. Ölçüm (tohum 1, iki koşu)

`t1` düzeltmesiz, `t1_homeref` Aşama 2'nin uav1 origin düzeltmesiyle; ikisi de tohum 1, gerçekçi+iyileştirilmiş mod,
19/19 faz, ihlal yok.

| Büyüklük | t1 PX4 | t1 gerçek | t1 fark | t1_homeref PX4 | t1_homeref gerçek | fark |
|---|---|---|---|---|---|---|
| Durma 3B [m] | 19,91 | 19,63 | **+0,28** | 19,87 | 21,42 | **−1,55** |
| Durma yatay [m] | 15,87 | 15,73 | +0,14 | 15,65 | 17,06 | −1,41 |
| Durma irtifası [m] | 12,02 | 11,74 | +0,28 | 12,24 | 12,95 | −0,71 |

uav1 konum hatası t1 2,01 m (düşey 1,85) / t1_homeref 1,76 m (düşey 1,71); hedef kestirim hatası 1,33 / 2,16 m;
gerçek en yakın yatay geçiş 0,71 / 1,75 m.

## 3. Farkın iki bileşeni (ikisi de iki koşuda ölçüldü)

Durma ölçütü `3B = √(s² + x² + alt²)` ile **kestirilen** hedefe olan uzaklığı ölçer; gerçek mesafe ise **gerçek**
marker'a olandır. Fark bu yüzden iki ayrı terim taşır.

**(a) Düşey artık.** `alt` uçağın kendi EKF orijinine göre irtifasıdır ve hedef bu çerçevede `z = 0` varsayılır
(`mesafe_3b(..., tz=0.0)`), yani ölçüt hedefi orijinin irtifasında kabul eder. Gerçekte iki büyük ofset vardır ve
irtifa farkı bunların artığıdır:

| | PX4 düşey konum hatası | EKF orijini marker üstü | artık | ölçülen irtifa farkı |
|---|---|---|---|---|
| t1 | +1,85 m | +1,51 m | **+0,34 m** | +0,28 m |
| t1_homeref | +1,71 m | +2,36 m | **−0,65 m** | −0,71 m |

İki koşuda da artık, ölçülen irtifa farkını 0,06 m içinde veriyor. **İşaret hangi ofsetin baskın olduğuna bağlı ve
aynı modda bile koşudan koşuya dönüyor** (orijinin marker üstündeki yüksekliği 1,51 → 2,36 m değişti: gerçekçi modun
düşey GNSS/baro biası koşu başına yeniden çekiliyor).

**(b) Yatay terim.** Uçak kestirilen hedefe nişan aldığından, kestirim hatasının **geliş hattı boyunca** bileşeni
gerçek mesafeyi kestirimden ayırır: t1'de hata neredeyse dikti (yatay fark +0,14 m), t1_homeref'te hattın üstünde
bileşeni vardı (−1,41 m). Bu terim bir ölçüm kusuru değil, hedef kestirim hatasının (e) doğrudan sonucudur.

## 4. Sonuç ve sınırlar

- Fark bir kontrol hatası değil: düşey bileşeni **ölçüt tanımının yan etkisi** (hedef EKF orijininin irtifasında
  varsayılıyor), yatay bileşeni **hedef kestirim hatasının** doğrudan sonucu. Dalışın kendisi (3B ≤ 20 m'de pull-up, temas yok) bundan etkilenmiyor; dip irtifası ve güvenlik
  payları gerçek pozla ayrıca denetleniyor (bu koşuda ihlal yok).
- Düzeltme **yapılmadı**: ölçütü marker irtifasına göre tanımlamak hedefin yüksekliğini bilmeyi gerektirir
  (gerçek uçuşta arazi yüksekliği); şu anki tanım güvenlik tarafında muhafazakâr kalıyor. Karar kullanıcıda.
- n = 2 koşu (aynı tohum). Yatay geçiş 0,71 ve 1,75 m; 6 tohumluk medyan 2,56 m. Gürültü gerçeklemesi tohuma bağlı
  olmadığından (gz NavSat gürültüsü TOHUM ile tohumlanmıyor) aynı tohumdaki iki koşu bile farklı GNSS biası çeker;
  medyan ancak çok tohumlu kümeden çıkar (Aşama 4'ün 10'ar tohumu bunun içindir).
- İlk yazımda bu belge farkı tek terimle (düşey artık) açıklıyordu; o yorum t1'de tuttu çünkü hedef kestirim hatası
  neredeyse dikti. İkinci koşu yatay terimi görünür kıldı; yukarıdaki (a)+(b) ayrımı iki koşuda da doğrulandı.
