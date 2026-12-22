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

## 2. Tohum 1 ölçümü

| Büyüklük | PX4 kestirimi | Gazebo gerçeği | Fark |
|---|---|---|---|
| Durma 3B [m] | 19,91 | **19,63** | **+0,28** |
| Durma yatay [m] | 15,86 | 15,74 | +0,12 |
| Durma irtifası (hedefe göre) [m] | 12,02 | 11,74 | +0,28 |

Ayrıştırma (durma anı, t_sim 189,568): uav1 konum hatası 2,01 m (yatay 0,80, **düşey 1,85**), hedef kestirim
hatası 1,33 m. Gerçek en yakın yatay geçiş 0,71 m (durmadan 1,2 sn sonra, irtifa 10,8 m).

## 3. ~0,3 m farkın nedeni (ölçüldü, tam kapanıyor)

Durma ölçütü `3B = √(s² + x² + alt²)` ile hesaplanıyor; burada `alt` uçağın **kendi EKF orijinine** göre
irtifasıdır ve hedef bu çerçevede `z = 0` varsayılır (`mesafe_3b(..., tz=0.0)`). Yani ölçüt, hedefin EKF orijiniyle
aynı irtifada olduğunu kabul eder. Gerçekte iki ofset vardır ve fark bunların **artığıdır**:

```
PX4 düşey konum hatası (gerçeğe göre)      : +1,794 m
EKF orijininin marker üstündeki yüksekliği : +1,510 m
                                             ---------
dikey fark (= 3B farkın tamamına yakını)   : +0,284 m
```

Ölçülen ara değerler: uav1'in gerçek doğma irtifası 0,125 m, marker 0,050 m, PX4'ün EKF orijini gz ENU'da 1,560 m
(yani gerçek doğma noktasının 1,435 m üstünde — gerçekçi modun düşey GNSS/baro biası), durma anında gerçek irtifa
11,786 m. Yatay bileşen farka +0,12 m katıyor.

**İşaretin moda göre dönmesi:** Bu mekanizma iki büyük ofsetin farkı olduğundan işaret hangisinin baskın olduğuna
bağlıdır. Gerçekçi modda PX4 düşey hatası (+1,79 m) baskın → **PX4 kestirimi gerçekten büyük** (bu koşu: +0,28 m).
İdeal modda PX4 düşey hatası küçüktür (~0,2 m) ve EKF orijini gerçek doğma irtifasına yakın oturur (~0,1–0,5 m) →
artık ters işaretli olur; 2026-11-22 Tulpar geçişlerinde gerçek durma 20,07–20,25 m iken düğüm 19,87–19,92 m
bildirmişti (gerçek **büyük**, ~0,3 m). Aynı mekanizma, ters işaret. İdeal moddaki bu açıklama **çıkarımdır**:
bu oturumda ideal modda yeni koşu yapılmadı, eski koşuların `.ulg`/`t_sim` verisi bu makinede yok.

## 4. Sonuç ve sınırlar

- Fark bir kontrol hatası değil, **ölçüt tanımının yan etkisi**: durma ölçütü hedefi EKF orijininin irtifasında
  varsayıyor. Dalışın kendisi (3B ≤ 20 m'de pull-up, temas yok) bundan etkilenmiyor; dip irtifası ve güvenlik
  payları gerçek pozla ayrıca denetleniyor (bu koşuda ihlal yok).
- Düzeltme **yapılmadı**: ölçütü marker irtifasına göre tanımlamak hedefin yüksekliğini bilmeyi gerektirir
  (gerçek uçuşta arazi yüksekliği); şu anki tanım güvenlik tarafında muhafazakâr kalıyor. Karar kullanıcıda.
- n = 1 tohum. Bu koşunun yatay geçişi (0,71 m) 6 tohumluk medyandan (2,56 m) iyi; tohumlar arası değişkenlik
  yüksek olduğundan tek koşudan medyan çıkarılmaz (Aşama 4'ün 10'ar tohumu bunun içindir).
