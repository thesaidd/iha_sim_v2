# Tarama dönüş payı ve taşıma süpürmesi (2026-12-16, dal `iyilestirme-gercekci`)

Yalnız kuru (kinematik) test yapıldı. Sim başlatılmadı, uçuşla doğrulanmadı.

## Sorun
1. **Tarama dönüşü:** `test/gorev_tam_rapor_2026-12-15/t1`, `tarama_iz.csv`, t = 120,0 s (faz `donus`, ilkel `yay`,
   hat 2 ile 3 arasındaki ampul dönüşünün büyük yayı). Burada iz (153,7, −39,0) noktasında K direğine merkezden
   41,4 m, yüzeyden 39,2 m geçti (`senaryo.engeller` direk yarıçapı 2,2 m). Kural ≥ 40 m. Plan bu dönüş için
   "≥ 55,4 m" demişti (`donus_payi` 55 = 40 + yay iz payı 15). Aynı noktada yanal sapma 14,0 m.
2. **Taşıma:** `donus_payi` 65 yapılınca plan yönü değişti ve `alan_tarama_test` (360, −360) uçtan uca testi kırıldı.
   Kinematik iz, başlangıç Hold'undan (60, 280) taramaya taşınırken D direğine (70, 121) 26,8 m yaklaştı.
   Komut verilen bacak (−40, 285) → ara nokta (217, 125) düz çizgi olarak D'den 81 m geçiyordu.

## Kök neden
**(a) Yaylardaki sapma kalıcı ve dışa doğru. Plan payı bu sapmayla aynı büyüklükteydi.**
t1 izi plan yaylarıyla karşılaştırıldı (r − R; + dışarı):

| dönüş | yay | yön | n | medyan | en çok | en az |
|---|---|---|---|---|---|---|
| 1 | büyük (351 m) | sol | 149 | **+14,4** | +15,3 | −13,0 |
| 2 | büyük (405 m) | sol | 171 | **+14,4** | +15,0 | −15,3 |
| 1, 2 | kısa uç yaylar | sağ | 16–29 | −8 … +10 | +15,5 | −14,9 |

- Uzun yaylarda uçak hep yaklaşık 14,4 m dışarıda uçtu, yani R 85 yerine R ≈ 99,4. Yay birleşimlerinde eğrilik yön
  değiştirdiği için ±15 m geçici sapma oluştu. Aynı uçuştaki üsse çıkış yayında da sapma +14,5 m idi.
  Önceki ölçümler: 5.3 adımında 16 m, 2026-11-11'de en çok 19 m. Buna karşılık PX4 Hold çemberi r 80,2 m ile
  sapmasız izleniyor.
- Plan payının iz kısmı 15 m'ydi, ölçülen kalıcı sapma 14,4–15,5 m. Pay tamamen tükendi:
  55,4 − 14 ≈ 41,4 m (merkezden), yüzeyden 39,2 m.
- **Olası mekanizma (kaynak incelemesi, uçuşla doğrulanmadı).** PX4 v1.17 `FixedWingModeManager.cpp` ~2071'de
  Offboard `trajectory_setpoint.acceleration` şöyle çevriliyor:
  `loiter_radius = −(v̂ × â)·V²/|a|`. Sağa dönüşte v̂ × â = +1 olduğundan sonuç −R, yani `control_auto_path`
  içinde eğrilik −1/R. Oysa `navigateLoiter` saat yönü dönüş için +1/R veriyor. Bu durumda NPFG'nin eğrilik ileri
  beslemesi dönüşün tersine itiyor. Geri besleme bunu kalıcı bir iz hatasıyla kapatıyor. Bizim gönderdiğimiz ivme
  merkeze bakıyor ve doğru (`ilkel_setpoint`, kuru testte doğrulanıyor).

**(b) Taşıma denetimi Hold'dan çıkış dönüşünü ve hedef Hold'a giriş eğrisini görmüyordu.**
- `qr_pass.transit` / `next_leg` / `plan_via` ve `tarama_plan.transit_yolu` yalnız düz parçayı denetliyordu
  (`leg_ok`: direk ≥ 40 + 25, koridor). 25 m'lik `TRACK_MARGIN`, çıkış dönüşü ve NPFG taşması için konmuştu.
- DO_REPOSITION sonrası uçak hedef Hold çemberine düz gitmiyor:
  - PX4 NPFG uzakta çembere dik, yani merkeze doğru yöneliyor. Yaklaştıkça saat yönü teğete dönüyor.
  - Kinematik model neredeyse teğet doğrultudan geliyor.
  - Her iki durumda da iz, düz çizginin **solundan** (saat yönü Hold'da) yaklaşıyor. Bu sapma hedef çemberin
    yarıçapı (80 m) kadar olabiliyor. 81 m'lik bacakta iz bu yüzden D'ye 26,8 m indi.
  - Pay 65 bunun nedeni değildi, yalnız yön/sıra değişikliğiyle bu bacağı ortaya çıkardı.

## Değişiklik
Yalnız standart PX4 Hold / DO_REPOSITION / Offboard kullanılıyor. Güdüm değişmedi, yalnız planlama ve komut
öncesi denetim değişti.

- **`qr_pass.py`**
  - `CURVE_MARGIN = 20` m eklendi: eğri izlenen her parça için yanal sapma payı (ölçülen en çok değerler 15,5 / 16 / 19).
  - `hold_entry_region(A, H)`: hedef Hold'a giriş bölgesi. Radyal yaklaşma ile Hold yönündeki teğet yaklaşma arasındaki
    eğrisel üçgen: [A, Np, çember yayı, T].
  - `transit_sweep(A, H, psi)`: rota (psi) biliniyorsa çıkış dönüşü yayları da ekleniyor (R 45 / 80, radyal ve teğet
    doğrultuya). `sweep_clearance` bu alanın direklere en küçük uzaklığını verir; direk alanın içindeyse 0.
    `sweep_ok` buna koridor denetimini ekler.
  - `plan_via(..., sweep_clear=None)`: sweep_clear verilirse aday ara noktanın iki bacağının giriş süpürmesi de
    denetleniyor. Düz yol açık ama girişi direğe yakınsa da ara nokta aranıyor.
  - `transit(..., curve_margin=CURVE_MARGIN)`, None verilirse eski davranış:
    1. Rota seçimi: bacağın rotadan bağımsız giriş süpürmesi < 40 + 20 ise süpürme denetimli ara noktaya geçiliyor.
       Ara nokta hakkı yoksa ya da ara nokta bulunamazsa ret.
    2. Komut anı: rota kapısı tuttuktan sonra uçağın gerçek rotasıyla çıkış dönüşü ve giriş süpürmesi denetleniyor.
       Tutmazsa rota kapısındaki gibi Hold çemberinde başka bir konum bekleniyor. `replan_wait` dolarsa kod 3.
  - Log ve `bacaklar[].supurme_m` alanı eklendi.
- **`tarama_plan.py`**
  - `donus_payi` varsayılanı 55 → **60** (40 + `CURVE_MARGIN`).
  - Yeni `supurme_payi` = 60.
  - `transit_yolu` giriş süpürmesini denetliyor; tutmazsa `plan_via(sweep_clear)` kullanıyor ve `supurme_m`
    döndürüyor. Böylece yön ve ilk hat seçimi (`transit_maliyet`) süpürmesi uygun taşımaları tercih ediyor. Uygun
    taşıma yoksa önceki gibi 1e5 cezası alıyor, yani başka yön seçiliyor.
- **`alan_tarama.py`**
  - `--donus-payi` varsayılanı 60 oldu.
  - Yeni `--curve-margin` (varsayılan 20; negatif verilirse süpürme kapalı).
  - `transit_payi` / `supurme_payi` artık `--clear` + paylardan hesaplanıyor (varsayılanlar aynı: 65 / 60).
  - `transit()` çağrısına `curve_margin` geçiriliyor. Plan çıktısına "Hold girişi süpürmesi ≥ X m" eklendi.
- **`alan_tarama_test.py`**
  - `SahteUcak(yay_sapma=…)` eklendi: Offboard yayında (ivme sonlu) izlenen yolu dışa kaydırır, SITL sapmasının
    taklidi. Varsayılan 0, yani eski davranış.
  - Yeni bölüm 10 (7 doğrulama):
    - 10a: süpürme modeli ↔ kinematik iz, 60 rastgele DO_REPOSITION. İz bölge dışına en çok 8,4 m çıktı (< 20).
    - 10b: kırılan bacak (−40, 285) → (217, 125). Düz denetimle 81 m, süpürmeyle 30 m. Artık reddediliyor.
    - 10c: **t1 yeniden üretimi.** Pay 55 ile plan birebir t1 (yön 120°, dönüş ≥ 55,4). Yay sapması 14,4 m verilince
      iz yüzeyden 36,0 m'ye indi (< 40; SITL'de 39,2).
    - 10d: yeni pay 60 ile yön 105°, dönüş ≥ 117,6 m. Sapma 15,5 m'de yüzeyden 100,9 m, sapma 20 m'de merkezden
      103,1 m.
    - 10e: istenen denetim. Başlangıç (0, 300) / (60, 280) × hedef (391,5, −316,1), (300, −400), (420, −330) ×
      sapma 0 / 15,5 m. 12/12 koşuda tespit ve Hold ✔; taşıma + tarama + çıkış izinin direk **yüzeyine** en küçük
      uzaklığı **77,0 m**.
    - 10f: kullanıcının denediği pay 65 ile aynı (60, 280) koşusu. Taşıma bacaklarının süpürmesi 74,8 / 103,3 m,
      iz yüzeyden 77,0 m (eskiden 26,8).
- **`qr_pass_test.py` §10:** "koridor açık → k4 dolambacı yeniden üretilir" doğrulaması eski taşıma mantığına özgüydü.
  Bu yüzden `curve_margin=None` ile koşuyor (4/432 dolambaç, en uzun 1265 m). Yeni bir doğrulama eklendi: koridor
  açık + süpürmeli taşımada 432/432 başarılı (eskiden 422), dolambaç 0, en uzun 848 m.

Plan karşılaştırması (t1 senaryosu, başlangıç (28, 309)):

| | eski (pay 55) | yeni (pay 60) |
|---|---|---|
| yön | 120° | 105° |
| toplam | 1938 m | 1938 m |
| dönüş – direk | 55,4 m | 117,6 m |
| taşıma süpürmesi | — | ≥ 69 m |

## Test sonuçları (kuru)
| test | önce | sonra |
|---|---|---|
| `alan_tarama_test.py` | 80/80 | **87/87** ✔ (+7, bölüm 10) |
| `qr_pass_test.py` | 25/25 | **26/26** ✔ (+1; §10 yeniden üretimi `curve_margin=None` ile) |
| `lora_tarama_zincir_test.py` | 26 | 26 ✔ |
| `kesif_inis_test.py` | 47 | 47 ✔ |
| `gorev_cember_dalis_test.py` (`~/bapp/.venv-ros/bin/python`) | 26 | 26 ✔ |

`alan_tarama_test` süresi yükü az makinede ~26 s'ydi, şimdi ~2 dk. Fark bölüm 10'dan (12 + 3 uçtan uca koşu ve
60 rastgele taşıma) ve yük altındaki koşudan geliyor. Aynı anda çalıştırılan eski kopya 1–9. bölümlerde 104 s,
yenisi 125 s sürdü. Canlı süpürme hesabı ~1 ms/çağrı.

## Kalan riskler / açık işler
- **Uçuşla doğrulanmadı.** Plan ve taşıma artık daha muhafazakâr ama gerçek izin ≥ 40 m kaldığı SITL'de ölçülmeli
  (`tarama_iz.csv` + gz gerçek poz).
- **PX4 eğrilik işareti** yalnız kaynak koddan çıkarıldı. Ayrı bir SITL deneyiyle doğrulanmalı. Seçenekler:
  ivmeyi NaN göndermek (ileri besleme 0) ya da PX4'ü `px4_yamalar/` ile düzeltmek; sonra yay sapması ölçülür.
  İvmeyi ters işaretle göndermek PX4 düzelince bozulur, önerilmez. Sapma düşerse `CURVE_MARGIN` küçültülebilir.
- `CURVE_MARGIN` 20 m üç ölçüme (15,5 / 16 / 19) dayanıyor. Rüzgârda dış sapma artabilir: rüzgâr dönüşte yer
  hızını değiştirir, NPFG geri beslemesi değişir.
- Süpürme modeli PX4'ün radyal/teğet yaklaşmasını iki sınır olarak alıyor. Kinematik modelin izi bölge dışına
  en çok 8,4 m çıkıyor, kalan pay ~11 m. Hedef Hold çemberine yakınsama bandı (r 80–105) ayrıca 40 + 25 ile
  denetleniyor. NPFG'nin gerçek yaklaşma eğrisi SITL'de ölçülmedi.
- Komut anındaki süpürme denetimi hiçbir Hold konumunda tutmazsa taşıma `replan_wait` sonunda kod 3 ile reddedilir.
  Yani daha fazla güvenli ret olabilir. Koşulan senaryolarda (432 + 12 + 5 + 3) ret yok.
- Direk payları merkez uzaklığıyla tanımlı (`pylon_dist`). Kural yüzeyden sayılıyorsa 2,2 m daha gerekir. Yeni
  testler yüzey uzaklığına göre (≥ 40) denetliyor.
- `alan_tarama_test` §9d "üsse çıkış planlama süresi < 200 ms" doğrulaması makine yükünde kararsız. Eski kopya yük
  altında 312 ms ile kaldı. Bu sorun değişiklikten bağımsız ve önceden vardı.
- Kapsam dışı ve değiştirilmeyenler: `lora_yaklasma.py`, `yer_gorevi.py`, dalış İHA, `kesif_inis.py`,
  `mavlink_takeoff.py`, `gorev_tam.sh`, `launch_all.sh`. `launch_all.sh` ve `gorev_tam.sh` çalışma ağacında
  başkası tarafından değiştirilmiş görünüyor, onlara dokunulmadı.
