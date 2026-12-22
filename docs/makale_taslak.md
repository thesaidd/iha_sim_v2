# İşbirlikçi Sabit Kanat İHA'larla Keşif ve Dalış Görevinin Gerçekçi Hata Modeliyle Simülasyon Doğrulaması

*Taslak, 2026-12-21. Sayılar `kosular.csv` dosyalarından yeniden hesaplandı (n = 6 tohum, her küme için). `[TODO]` = veri veya karar eksik; uydurulmadı.*

## Özet

Bu çalışma, bir keşif İHA'sı (Tulpar) ile bir dalış İHA'sından oluşan iki sabit kanatlı sistemin, uzak bir arama çemberinde ArUco işaretini bulup konumunu LoRa ile iletmesini ve ikinci İHA'nın bu konuma ön tanımlı bir güvenli zarfta alçalmasını Gazebo Harmonic + PX4 v1.17 SITL ortamında inceler. Aynı 6 senaryo üç koşulda uçuruldu: ideal, gerçekçi hata modeli (kamera distorsiyonu, boresight kayması, GNSS bias, magnetometre sert demiri, 4 m/s rüzgâr) ve iyileştirilmiş gerçekçi mod. İdeal simde son LoRa raporunun yatay hatası medyan 0,48 m iken gerçekçi modda 1,96 m, iyileştirilmiş modda 2,35 m bulundu; raporlanan σ95 aralığı 1796/1798 raporu kapsadı (%99,9). Dedektör ayarı keşif tespit oranını %76,2'den %93,8'e çıkardı. Kalkış Hold güvenliği düzeldi (engel payı 5,5–17,2 m → 64,7–70,8 m). Hedef konum hatası ve dalış geçişi iyileşmedi (1,21 → 2,56 m). Rüzgâra duyarlı iniş, simdeki hava hızı sensörü rüzgârı yansıtmadığı için doğrulanamadı. Hata modeli parametreleri gerçek donanımda ölçülene kadar varsayımdır.

**Anahtar sözcükler:** sabit kanat İHA, PX4 SITL, Gazebo, ArUco, geo-lokalizasyon, LoRa, simülasyon doğrulaması

## 1. Giriş
`[TODO: yarışma/proje bağlamı ve şartname atfı; literatür: sabit kanat İHA ile işaret tespiti ve konumlandırma, çoklu İHA görev doğrulaması, SITL hata modelleme]`

Katkılar (yalnızca bu çalışmada gösterilenler):
1. 19 fazlı uçtan uca görev zincirinin 3 koşuluk karşılaştırmalı SITL doğrulaması.
2. Parametrik hata modelinin (`GERCEKCI=1`) açık varsayımlarla tanımı.
3. Raporlanan σ95 belirsizliğinin deneysel tutarlılığı.
4. Simülasyonun görünmeyen sınırlarının belirlenmesi (hava hızı sensörü rüzgâr körlüğü, `MapProjection` ölçek hatası).

## 2. Sistem
- Yığın: Ubuntu 24.04 (WSL2), ROS 2 Jazzy, Gazebo Harmonic (gz 8.15), PX4 v1.17.0 SITL, MicroXRCE-DDS Agent v2.4.3.
- Keşif İHA'sı **Tulpar:** pusher, twin-boom, ters-V kuyruk, 170 cm kanat açıklığı, ~2,3 kg; aero katsayıları tahmindir. Aşağı bakan 6 mm global shutter kamera (Sony IMX296 temelli model).
- Dalış İHA'sı: `advanced_plane` (1 kg), yerden kalkar, LoRa'nın ilk paketiyle fırlar.
- Hedef: 2×2 m ArUco işareti, uzak çember içinde tohumlu rastgele konum; keşif kodu gerçek konumu görmez.
- LoRa: 868 MHz, duty %1, 24 B `TargetReport`; gecikme Gauss 50 ± 20 ms, kayıp %3 (istatistiksel model; gerçek radyo yok).
- Görev: keşif tarama → tespit → rapor → dalış İHA kalkış/yaklaşma → 8,19° hatla alçalma, işaret okuma → 3B ≤ 20 m'de durma → tırmanış → her iki İHA kendi üssüne iner (19 faz).
- **Güvenlik zarfı:** alçalma 3B 20 m'de durur, dip irtifa tabanı 8 m; hedefe temas yoktur. Bu çalışma temas veya çarpma davranışı içermez.

## 3. Yöntem
### 3.1 Hata modeli (`GERCEKCI=1`)
| Kaynak | Model | Değer (varsayım) |
|---|---|---|
| Kamera | Brown–Conrady distorsiyon, boresight, Gauss bulanıklık, shot/read gürültü | k1 −0,15, k2 0,06; 0,5°/0,5°/0,3°; σ 1 px; 8/3 DN |
| GNSS | sabit bias + Gauss–Markov gezinme + beyaz | yatay 1,0 ± 0,5 m; 0,7 m/300 s; 0,3 m; düşey ×1,5 |
| Magnetometre | sert demir | x/y 8 mG, z 5 mG |
| Rüzgâr | sabit | doğudan 4 m/s |
| Füzyon σ | KESIF_SIGMA | GNSS 1,0 m, tutum 0,45°, yaw 1,5°, HAG 1,0 m |

### 3.2 Üç koşul
- **İdeal:** `GERCEKCI=0` (`test/gorev_tam_rapor_2026-12-15`).
- **Eski gerçekçi:** `GERCEKCI=1` (`test/gorev_tam_gercekci_2026-12-15`).
- **İyileştirilmiş gerçekçi:** `GERCEKCI=1 IYILESTIRME=1` (`test/iyilestirme_2026-12-16`): Hold merkezi (0, 300), boresight düzeltmesi (0,845°, 0,396°, 0°; 3 kalibrasyon uçuşundan), `--home-latlon` ile GNSS ofset düzeltmesi, dedektör ön ayarı `gercekci`, tarama dönüş payı 60 m, rüzgâra duyarlı iniş mantığı (simde etkisiz).
- Tohum 1–6, başsız, RTF ≈ 0,85–0,88; her koşu 19/19 faz tamamlandı.

### 3.3 Ölçütler
Son/ilk LoRa raporu yatay hatası, σ95 ve kapsaması, tespit oranı, sahte tespit, dalış gerçek yatay geçişi, dip irtifa, durma 3B (PX4), iki İHA min ayrımı, keşif İHA engel payı, iniş sapması, görev süresi. Hata Gazebo gerçek konumuna göre ölçülür.

## 4. Sonuçlar
Medyan [min – maks]; ortalama ± std parantezde değil, `kosular.csv`'den alınabilir.

| Ölçüt | İdeal | Eski gerçekçi | İyileştirilmiş |
|---|---|---|---|
| Son rapor hatası [m] | 0,48 [0,28–0,86] | 1,96 [0,88–4,06] | 2,35 [1,75–3,22] |
| σ95 [m] | 1,68 [1,64–3,00] | 4,81 [4,50–5,78] | 3,52 [3,43–5,00] |
| İlk rapor hatası [m] | 0,48 [0,28–0,91] | 3,23 [1,71–3,83] | 2,74 [1,77–5,34] |
| Keşif tespit (kare) | 143/145 (%98,6) | 125/164 (%76,2) | 106/113 (%93,8) |
| Dalış yatay geçiş [m] | 0,22 [0,06–0,97] | 1,21 [0,18–2,18] | 2,56 [0,52–2,89] |
| Dalış dip irtifa [m] | 13,82 | 11,04 | 11,52 |
| Durma 3B (PX4) [m] | 19,86 | 19,94 | 19,89 |
| İki İHA min ayrım [m] | 241 [98–481] | 219 [79–376] | 148 [121–272] |
| Keşif İHA engel payı [m] | 50,6 [39,2–51,6] | 10,4 [5,5–17,2] | 68,0 [64,7–70,8] |
| Keşif iniş sapması [m] | 4,5 [3,0–10,9] | 66,7 [38,3–125,8] | 21,2 [15,8–137,3] |
| Toplam süre [s] | 493 | 512 | 448 |

(Kaynak: kosular.csv, 2026-12-21'de yeniden hesaplandı. σ95 kapsaması ve ray-cast hataları için `rapor.md` Tablo K1–K2.)

### 4.1 Hedef konum doğruluğu
Gerçekçi hata modeli ideal sime göre hatayı yaklaşık 4–5 kat artırır. İyileştirmeler medyan hatayı düşürmedi (1,96 → 2,35 m; n = 6'da fark anlamlı değil). σ95 4,81 → 3,52 m'ye indi ve 1796/1798 rapor (%99,9) σ95 içinde kaldı, yani belirsizlik tahmini tutarlı ve daha sıkı.

### 4.2 Hata kaynakları
Keşif kamerasında ray-cast hatası (medyan, tespit karelerinde): Gazebo gerçek pozuyla 1,27 → 1,12 m, PX4 pozuyla 1,93 → 2,39 m. `home_ref` düzeltmesi PX4 yatay konum hatasını 1,03 → 0,06 m'ye indirdi (kestirilen GNSS biası ulog gerçeğiyle 5 cm içinde). Buna karşın PX4 pitch hatası 0,20 → 0,61° ve yaw hatası 1,0 → 1,8° arttı; toplam hata bu yüzden düşmedi. Pitch artışının nedeni bulunamadı.

### 4.3 Tespit
Dedektör ön ayarı `gercekci` (yok sayılan hücre kenarı 1 px, uyarlamalı eşik penceresi 7–27) tespit oranını %76,2 → %93,8'e çıkardı; sahte tespit 0 (keşif 0/14290 kare). Ayar ve doğrulama aynı Gazebo bulanıklık/gürültü modeliyle yapıldı; gerçek kamerada oran değişebilir.

### 4.4 Dalış
İdeal modda gerçek yatay geçiş 0,22 m iken gerçekçi modda 1,21 m, iyileştirilmiş modda 2,56 m. Hata dalış eksenine dik bileşende yoğunlaşıyor (yanal 2,4 m, boyuna 1,0 m); eski koşularda boyuna ağırlıklıydı. Eski koşulların daha iyi görünmesi kısmen yön şansına bağlı olabilir. Dalış İHA'sının kendi GNSS biası düzeltilmedi. Dip irtifa 10,6–11,9 m, güvenlik tabanının (8 m) üstünde; durma 3B 19,82–19,98 m.

### 4.5 Güvenlik
Kalkış Hold merkezi (0, 300)'e taşınınca keşif İHA'nın direğe yaklaşma payı 5,5–17,2 → 64,7–70,8 m oldu (6/6). İdeal koşuların min payı 39,2 m ile < 40 m bayrağına takılmıştı. İki İHA min ayrımı tüm kümelerde ≥ 79 m, çarpma/devrilme yok.

### 4.6 Başarısız koşu
t3 ilk koşusu `kalkis_basarisiz` ile bitti: "kalkmadan disarm" denetimi komuttan 3 sn'ye bağlıydı, arm 3,7–3,8 sn sürdüğünden uav1 yanlışlıkla disarm edildi (20 koşuda 1). Süre arm kabulünden sayılacak şekilde düzeltildi, t3 yeniden koşuldu.

## 5. Tartışma
- İdeal simdeki ~0,5 m hedef doğruluğu gerçek uçuş için iyimserdi; gerçekçi modeldeki ~2–2,5 m daha gerçekçi bir beklentidir, ama parametreler varsayım.
- Düzeltilen etkiler (Hold güvenliği, tespit, `home_ref`) işe yaradı; konum doğruluğu ve dalış geçişi iyileşmedi. Bu, hata baskınlığının kameradan çok tutum (pitch/yaw) kestirimine kaydığını düşündürür **(tahmin)**.
- Yaw hatası kalkıştan sonraki ilk 1–2 dakikada geçici (t6: 40–80 s'de −5…−6°). EKF yaw yakınsaması ve sert demir etkileşimi düşünülüyor **(doğrulanmadı)**.
- PX4 rüzgâr kestirimi 0,3–1,1 m/s, ayarlı 4 m/s: Gazebo hava hızı sensörü rüzgârı yansıtmıyor (hava hızı–yer hızı korelasyonu 0,95; ayarlı rüzgârla hesaplanan hava hızıyla −0,13). t2'de iniş yönü 270° seçildi (kuyruk rüzgârı +4 m/s), uçak 137 m uzağa indi.
- Yöntem notu: gz ENU izini enlem/boylamla karşılaştırırken `MapProjection` doğrudan uygulanırsa ~%0,3 ölçek hatası çıkar (1000 m'de ~3 m); WGS84 / küre farkından kaynaklanır.

## 6. Sınırlılıklar
1. Hata modeli parametreleri varsayım; gerçek donanımda ölçülmedi.
2. Boresight ve dedektör ayarı sim kamerasıyla yapıldı; gerçek montaj ve kamerada farklı olur.
3. `--home-latlon` simde tam doğru; gerçekte RTK/jeodezik nokta hatası hedefe doğrudan eklenir.
4. Sim hava hızı sensörü rüzgârı görmüyor; rüzgâra duyarlı iniş doğrulanamadı.
5. n = 6 tohum; istatistikler betimleyici; koşu başına tespit karesi 3–25.
6. Tulpar aero katsayıları, kuyruk kordu, aileron boyutu, batarya/CG ve itki eğrisi teyitsiz.
7. t4'te betik yerinde düzenleme uyarısı (`line 162`); gözlenen etki yok. İlk t3 koşusu başarısız, düzeltmeyle yeniden koşuldu.
8. LoRa yalnızca istatistiksel model; menzil, girişim, paket boyutu yok.
9. PX4 Offboard ivme işareti şüphesi için ayrı doğrulama deneyi yapılmadı.
10. Rüzgâr tek sabit değer (4 m/s doğu); değişken rüzgâr ve türbülans denenmedi.

## 7. Sonuç ve gelecek çalışma
Gerçekçi hata modeli hedef doğruluğunu belirgin kötüleştirir; σ95 tahmini tutarlı kalır. Güvenlik ve tespit düzeltmeleri doğrulandı, dalış geçişi ve rüzgârlı iniş açık kalan konulardır. Öncelikli deneyler: (1) rüzgârlı iniş (`kesif_inis.py --ruzgar 0 -4` veya sensör düzeltmesi); (2) dalış İHA'sı GNSS bias düzeltmesi ve füzyonun dalış kontrolüne etkisi; (3) pitch/yaw artışı için aynı tohumla tek kontrollü koşu; (4) gerçek donanımda boresight, kalkış noktası ve GS kamera dedektör doğrulaması.

## Kaynakça
`[TODO]`

## Ek A — Tekrarlanabilirlik
```
bash test/iyilestirme_2026-12-16/calistir.sh 1 2 3 4 5 6
```
Rapor/şekil üretimi: `rapor.md` §7. Commit: `390198e` (`iyilestirme-gercekci`).

## Ek B — Şekiller
`test/iyilestirme_2026-12-16/rapor/`: `kars1…4`, `sekil1…8`.
