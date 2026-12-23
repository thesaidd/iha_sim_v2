# Parametre değişiklikleri (dalış iyileştirme çalışması, 2026-12-21 →)

Her satır: **eski → yeni → gerekçe**. Başlangıç etiketi `pre-dalis-2026-12-21` (commit 390198e).
Kazanç büyütüp hatayı gizlememek için: ölçülmemiş hiçbir değer buraya yazılmaz.

## Aşama 0 — toparlama (2026-12-22)
Parametre değişikliği **yok**. Yalnız kuru testler koşuldu ve belgeler güncellendi.

## Aşama 1 — dalış ölçümü (2026-12-22)
Parametre değişikliği **yok**. Yalnız ölçüm eklendi (durma anının gerçek pozla ölçümü); kontrol, durma ölçütü,
güvenlik kuralları ve `launch_all.sh` varsayılanları değişmedi. Ayrıntı:
`docs/sonuclar/asama1_dalis_durma_olcumu_2026-12-22.md`.

## Aşama 2 — dalış yatay sapması (2026-12-22)
Mevcut bir parametrenin değeri değişmedi. **Yeni seçenekler** (varsayılanları eski davranışı korur):
- `lora_yaklasma.py --home-latlon LAT LON` — **yok → (opsiyonel; görevde IYILESTIRME=1 iken uav1'in ölçülmüş
  kalkış noktası)** → gerekçe: hedefin enlem/boylamı uav1'in ham EKF orijiniyle çevrilince orijindeki GNSS biası
  (b1) hedefe geçiyor ve dalış marker'ı b1 kadar ıskalıyor (ıskalama = rapor hatası − b1; model 200 örnekte 0,000 m
  sapmayla doğrulandı, uçuşta b1 1,19 / 0,28 m ölçüldü). Verilmezse davranış birebir eski.
- `lora_yaklasma.py --home-pencere` — **yok → 10 s** → gerekçe: tek seferlik kestirim yetmiyor; açılıştan 3 s sonra
  ölçülen bias 0,06 m iken dalış anındaki gerçek orijin biası 0,28 m'ydi (EKF orijini yeniden kurulabiliyor, gürültü
  modelinin gezinen bileşeni τ ~300 s). Araç yerde durdukça pencere yenilenir, kalkışta donar.
- `gorev_tam.sh` — IYILESTIRME=1 iken yaklaşma düğümüne `--home-latlon` geçirilir (`YAKLASMA_EK`); ideal mod ve
  varsayılan çağrı değişmedi.

PX4 parametresi, dalış geometrisi, durma ölçütü ve güvenlik kuralları **değişmedi**. Ayrıntı:
`docs/sonuclar/asama2_dalis_yatay_sapma_2026-12-22.md`.

## Aşama 2'nin kalanı — dalışta uav1'in kendi okumasıyla yanal düzeltme (2026-12-23)
Mevcut bir parametrenin değeri değişmedi. **Yeni seçenekler** (varsayılanları eski davranışı korur; görev betiğinde
yalnız IYILESTIRME=1 iken açılır, ideal mod ve `launch_all.sh` varsayılanı değişmez). SITL ölçümü yapıldı
(6 tohum eşli OFF/AÇIK, 2026-12-23); aşağıdaki gerekçeler Aşama 1–2'de ÖLÇÜLEN sayılara dayanıyordu, eşikler
ölçümde değişmeden geçti (bkz. alt satır).
- `lora_yaklasma.py --yanal-duzeltme 0|1` — **yok → varsayılan 0 (kapalı)** → gerekçe: dalışın son fazında uav1'in
  KENDİ burun kamerası okumasıyla (geolocator füzyon tahmini) dalış hattının YANAL kaydırılması. Kestirim uçağın
  kendi pozundan türediğinden EKF orijinindeki ortak GNSS biası kapalı çevrimde söner; ıskalama uçağın kendi algılama
  hatasına iner (Aşama 2 §4: hedefe giden tek kapsam-içi kol; keşif hatası e kapsam dışı). 0 iken davranış birebir eski
  (kuru testte doğrulandı: `yanal_duzeltme` anahtarı sonuçlara hiç yazılmıyor).
- `--yanal-duzeltme-maks` — **yok → 5,0 m** → kaymanın üst sınırı. Gerekçe: ölçülen yatay ıskalama ~1,2–2,6 m
  (Aşama 2); 5 m sınır kötü bir kamera kestiriminin hattı aşırı çekip engel/uav0 ayrım payını ve yatış otoritesini
  zorlamasını önler. Kaydırılmış hat ayrıca `yol_ihlalleri` ile yeniden denetlenir.
- `--yanal-duzeltme-nobs` — **yok → 5** → okuma kabulü için asgari füzyon gözlem sayısı (n_obs). Gerekçe: t1'de füzyon
  n_obs ile kararlılaşıyor; ilk 1–4 gürültülü kareyi eler.
- `--yanal-duzeltme-s95f` — **yok → 3,0 m** → okuma kabulü için azami FİLTRE σ95 (`s95_filter`), ortak GNSS biası
  HARİÇ. Gerekçe: raporlanan `s95` (t1'de ~6,3 m) ortak biasla dolu ve kapalı çevrimde sönen terimdir → kalite kapısı
  olarak işe yaramaz; `s95_filter` N ile küçülür (t1: n_obs 8 → 19 iken 2,42 → 1,24 m) ve okumanın gerçek kalitesini
  ölçer. Eşik 3,0 m bu ölçülen aralığın üstünde tutuldu (erken kareler elensin, kararlı kareler geçsin).
- `--yanal-duzeltme-hiz` — **yok → 2,0 m/s** → uygulanan kaymanın setpoint'teki en büyük değişim hızı (slew/yumuşatma).
  Gerekçe: tek bir okumanın yanal setpoint'i sıçratmasını ve sert yatışı önler.
- `--yanal-duzeltme-dondur-pay` — **yok → 5,0 m** → hedefe 3B uzaklık (durma-mesafesi + pay) m'ye inince yeni okuma
  kabul edilmez, kayma dondurulur. Gerekçe: pull-up'a yakın çok kısa menzilde (dejenere PnP geometrisi, yanal otorite
  ~0) son dakika sıçramasını önler.
- `test/gorev_tam_2026-12-15/gorev_tam.sh` — IYILESTIRME=1 iken yaklaşma düğümüne `--yanal-duzeltme 1` (`YAKLASMA_EK`)
  ve dalış İHA'sı (uav1) geolocator'ına `--methods pnp` (`ARUCO_UAV1_EK`) geçirilir. Yeni env **`YANAL`** (**yok →
  varsayılan 1**): `YANAL=0` yanal düzeltmeyi (ve PnP'yi) kapatır → yalnız b1 düzeltmeli ölçüm temeli (before);
  varsayılan 1 davranışı değiştirmez.
- `launch_all.sh` — uav1 geolocator çağrısına `${ARUCO_UAV1_EK:-}` ekleme slotu eklendi (keşifteki `ARUCO_EK_ARGS`'ın
  simetriği; **varsayılan boş → davranış değişmez**). `--methods` bir PX4/model PARAMETRESİ değil, füzyona giren
  yöntemin seçimidir: raycast → **pnp**; gerekçe: ray-cast füzyonu t1'de 2 m'ye varan sapmayla güvenilmez, kare-başı
  PnP 0,46–0,68 m ölçüldü.

PX4 parametresi, dalış geometrisi, 20 m "temas yok" durma ölçütü ve güvenlik kuralları **değişmedi**.
Kuru testler geçti (çember-dalış doğrulamaları 37 → 49; kapalıyken davranışın birebir aynı kaldığı doğrulandı).
SITL ölçümü (6 tohum eşli OFF/AÇIK, gerçekçi mod): gerçek yatay geçiş medyanı **1,46 → 0,40 m** (≤ 1,0 m hedefi
karşılandı); n_obs 5→9–21, s95f ~1,25→0,60–0,90; uygulanan kayma 0,02–2,39 m, hiçbir koşuda ±5 m sınırı bağlamadı;
20 m durma, temas yok ve uav0 ayrımı korundu. Ayrıntı: `docs/sonuclar/asama2b_dalis_yanal_duzeltme_2026-12-23.md`.
