# Gerçekçi Hata Modeliyle Tam Görev — 6 Tohum ve İdeal Simülasyonla Karşılaştırma

*Tarih: 2026-12-15 · Gazebo Harmonic + PX4 v1.17.0 SITL + ROS 2 Jazzy · `GERCEKCI=1`, tohum 1–6, başsız ·
İdeal eş: [`../../gorev_tam_rapor_2026-12-15/rapor/rapor.md`](../../gorev_tam_rapor_2026-12-15/rapor/rapor.md) (aynı tohumlar, `GERCEKCI=0`)*

## Özet

İdeal simülasyondaki ~0,5 m'lik hedef doğruluğu gerçek uçuş için iyimserdi. Aynı 6 senaryo bu kez kamera
kusurları, GNSS ve magnetometre hataları ve rüzgârla koşturuldu. Hata değerleri, gerçek donanımda ölçülene kadar
kullanılan varsayımlardır (§1).

- **Görev:** 6/6 koşu 19/19 fazı tamamladı. Çarpışma, devrilme ve iki İHA ayrım ihlali olmadı.
- **Hedef koordinatı:** Gönderilen son koordinatın hatası **medyan 1,96 m** (0,88–4,06 m), ideal modun ~4 katı.
  Raporlanan σ95 4,5–5,8 m oldu ve 1 992 raporun **%100'ü** σ95 içinde kaldı; belirsizlik tahmini tutarlı.
- **Dalış:** Gerçek işaret merkezine geçiş **medyan 1,21 m** (0,18–2,18 m). 3/6 koşuda uçak 2×2 m işaretin
  üzerinden geçti (geçiş < 1 m). Dip irtifa 10,4–11,5 m, güvenlik tabanının (8 m) üstünde.
- **Tespit:** Keşif kamerasının kare başı tespit oranı %98,6'dan **%76,2**'ye düştü (H3'ün %90 hedefi altında).
  Yine de her koşuda tespit oldu; sahte tespit 0.
- **Güvenlik bulguları:**
  - Keşif İHA kalkıştaki Hold çemberinde rüzgârla kayıp 140 m'lik direğin **5,5 m** yanından geçti.
  - Kuyruk rüzgârına doğru seçilen iniş yönü nedeniyle keşif İHA kalkış noktasından 38–126 m uzağa indi.

  İkisi de görev mantığındaki rüzgâra duyarsız iki adımdan kaynaklanır, geo-lokalizasyondan değil (§4).

## 1. Açılan hata kaynakları (`GERCEKCI=1`)

| Kaynak | Model | Varsayılan değer |
|---|---|---|
| Kamera (iki uçakta da) | Brown–Conrady fıçı distorsiyonu, boresight kayması, Gauss bulanıklık, shot/read gürültüsü | k1 −0,15, k2 0,06; boresight 0,5° / 0,5° / 0,3° (**bapp'e bildirilmez**); σ_blur 1 px; shot 8 / read 3 DN |
| GNSS (iki uçak) | Sabit bias (işaret rastgele) + Gauss–Markov gezinme + beyaz gürültü | yatay 1,0 ± 0,5 m, gezinme 0,7 m / 300 s, beyaz 0,3 m; düşey 1,5× |
| Magnetometre | Sert demir kalıntısı | x/y 8 mG, z 5 mG |
| Rüzgâr | Sabit dünya rüzgârı | doğudan 4 m/s (pist yönüne karşı) |
| bapp σ modeli | Gerçek uçak bias varsayımları | GNSS 1,5 m, tutum 0,5°, yaw 2°, HAG 1,0 m |

bapp düğümüne distorsiyonlu kamera kalibrasyonu verildi, boresight verilmedi. Gerçek uçuşta da boresight ölçülene
kadar bu durum geçerlidir.

## 2. Sonuçlar

### 2.1 İdeal ve gerçekçi karşılaştırma

| Ölçüt (medyan [min – maks]) | İdeal (GERCEKCI=0) | Gerçekçi (GERCEKCI=1) |
|---|---|---|
| Görevi 19/19 tamamlayan koşu | 6/6 | 6/6 |
| Son LoRa raporu yatay hata [m] | 0,48 [0,28 – 0,86] | **1,96 [0,88 – 4,06]** |
| Son LoRa raporu σ95 [m] | 1,68 [1,64 – 3,00] | 4,81 [4,50 – 5,78] |
| σ95 içinde kalan rapor | 1773/1773 (%100) | 1992/1992 (%100) |
| İlk LoRa raporu yatay hata [m] | 0,48 [0,28 – 0,91] | 3,23 [1,71 – 3,83] |
| Keşif kare başı ray-cast hata [m] | 0,65 (n = 143) | 1,93 (n = 125) |
| Keşif tespit oranı (tam kadraj) | 143/145 (%98,6) | 125/164 (%76,2) |
| Dalış İHA kendi füzyon hatası [m] | 0,47 [0,16 – 1,00] | 1,58 [0,67 – 2,89] |
| Dalış gerçek yatay geçiş [m] | 0,22 [0,06 – 0,97] | **1,21 [0,18 – 2,18]** |
| Dalış durma 3B (PX4) [m] | 19,86 [19,82 – 19,99] | 19,94 [19,89 – 19,97] |
| Dalış gerçek dip irtifa [m] | 13,82 [13,50 – 14,16] | 11,04 [10,43 – 11,48] |
| Dalışta okunan kare | 22 [14 – 27] | 19 [15 – 22] |
| LoRa → kalkış tepkisi [s] | 1,10 [0,70 – 1,50] | 0,95 [0,50 – 1,20] |
| İki İHA min. 3B ayrım [m] | 241 [98 – 481] | 219 [79 – 376] |
| Keşif İHA engel payı [m] | 50,6 [39,2 – 51,6] | **10,4 [5,5 – 17,2]** |
| Keşif iniş sapması [m] | 4,5 [3,0 – 10,9] | **66,7 [38,3 – 125,8]** |
| Dalış iniş sapması [m] | 10,1 [4,5 – 12,8] | 7,6 [3,8 – 12,3] |
| Sahte tespit (iki kamera) | 0 | 0 |

![Karşılaştırma 1](kars1_dogruluk.png)

*Şekil K1 — Zincirin her aşamasında yatay hata, ideal (mavi) ve gerçekçi (kırmızı). Etiketler medyandır.*

![Karşılaştırma 3](kars3_tohum_bazinda.png)

*Şekil K3 — Tohum başına son rapor hatası ve σ95 (sol), dalış İHA'nın işaret merkezine geçişi (sağ; yeşil: işaretin
yarı kenarı, altındaki geçişler işaretin üstünden geçer).*

### 2.2 Gerçekçi mod, koşu başına

| Koşu | Son rapor hata [m] | ΔN / ΔE [m] | σ95 [m] | n_obs | Keşif tespit | Dalış okuma | Geçiş [m] | Dip [m] | İki İHA min [m] | Keşif engel [m] | Keşif / dalış iniş [m] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| t1 | **2,03** | +0,47 / −1,97 | 4,80 | 21 | 21/26 | 20 | **0,42** | 11,41 | 239,5 | 17,2 | 59,8 / 5,5 |
| t2 | **3,36** | −1,03 / −3,20 | 4,50 | 21 | 21/29 | 22 | **1,72** | 11,09 | 376,1 | 5,5 | 113,8 / 11,6 |
| t3 | **1,33** | −1,19 / +0,59 | 4,67 | 31 | 31/33 | 20 | **1,67** | 10,75 | 199,4 | 13,7 | 38,3 / 3,8 |
| t4 | **0,88** | −0,85 / +0,24 | 4,83 | 24 | 24/34 | 15 | **2,18** | 11,48 | 79,3 | 5,5 | 63,2 / 4,8 |
| t5 | **4,06** | −1,57 / −3,74 | 5,04 | 22 | 22/30 | 18 | **0,76** | 10,99 | 101,5 | 7,1 | 70,3 / 9,6 |
| t6 | **1,89** | −0,18 / −1,88 | 5,78 | 6 | 6/12 | 17 | **0,18** | 10,43 | 250,2 | 15,8 | 125,8 / 12,3 |

Kestirilen ve gerçek enlem/boylamlar, faz zamanları ve tüm alanlar: `tablolar.md`, `kosular.csv`.

![Şekil 3 gerçekçi](sekil3_konum_kestirimi.png)

*Şekil 3 (gerçekçi) — İşaret merkezli yakın plan. Keşif kare başı kestirimleri (gri) bir küme halinde ve gerçek
merkezden 1–4 m kaymış durumda. Bu, rastgele gürültünün değil ortak bir biasın (boresight + GNSS) belirtisidir.*

Gerçekçi modun diğer tek-mod şekilleri (yörüngeler, zaman çizelgesi, rapor yakınsaması, dalış profilleri, tespit,
ayrım) aynı numaralarla bu klasördedir (`sekil1…8`).

### 2.3 Hata kaynaklarının ayrıştırılması

| Kaynak (keşif kamerası, tespitli karelerde medyan) | İdeal | Gerçekçi |
|---|---|---|
| Ray-cast hatası, Gazebo **gerçek** pozuyla [m] (kamera + tespit) | 0,06 | **1,27** |
| Ray-cast hatası, PX4 pozuyla [m] (toplam) | 0,65 | 1,93 |
| PX4 yatay konum hatası [m] | 0,05 | **1,03** |
| PX4 düşey konum hatası [m] | 0,02 | 1,34 |
| PX4 roll hatası, mutlak [°] | 0,19 | 0,43 |
| PX4 pitch hatası, mutlak [°] | 0,21 | 0,20 |
| PX4 yaw hatası, mutlak [°] | 0,50 | 1,01 |
| Köşe hatası, nominal izdüşüme göre RMS [px] | 1,1 | 23,2 |

![Karşılaştırma 2](kars2_hata_kaynaklari.png)

*Şekil K2 — Hata kaynakları, keşif İHA, 100 m.*

Gerçek pozla hesaplanan ray-cast hatası 0,06 m'den 1,27 m'ye çıktı. Bu, bapp'e bildirilmeyen boresight
kaymasının beklenen etkisidir: √(0,5² + 0,5²) ≈ 0,71°, 100 m'de ≈ 1,24 m. Köşe hatasındaki 23 px de aynı
kaymanın piksel karşılığıdır (0,71° × 1739 px/rad ≈ 21 px); tespitteki gürültüyü göstermez. Buna GNSS biası
(PX4 yatay ~1 m) ve ~1° yaw hatası eklenince toplam 1–4 m olur. Bu hatalar uçuş boyunca yavaş değiştiği için
ortalama almayla küçülmez: son raporların hatası, tek karelik ray-cast hatasıyla aynı düzeydedir.

### 2.4 Dalış

Dip irtifa 13,8 m'den 11,0 m'ye indi; pay hâlâ ≥ 2,4 m. Bunun nedeni büyük olasılıkla PX4'ün düşey konum hatası
(medyan 1,3 m) ve dalış yönündeki karşı rüzgârın etkisidir. Bu ayrıştırma ölçülmedi.

Dalış geçişi ideal moddaki gibi yalnız kestirimin yanal bileşenini izlemiyor. t1'de yanal hata 1,19 m iken
geçiş 0,42 m; t2'de 0,69 m iken 1,72 m. Çünkü dalış İHA da kendi GNSS biasıyla (~1 m, işareti rastgele) uçuyor:
geçiş = keşif kestiriminin yanal hatası − dalış İHA'nın navigasyon hatası. İki uçak benzer GNSS kullandığından
bias kısmen söner (t1, t4, t6) ya da toplanır (t2, t3, t5).

**Erken kilit (t4):** Dalış hedefi 5 gözlemli bir raporla (hata 3,64 m) kilitlendi. Sonraki 24 gözlemli rapor
(0,88 m) kilitten sonra geldiği için kullanılamadı ve geçiş 2,18 m oldu. Kilit noktası (s = −280 m) ile
%1 görev döngüsü (~6 s'de bir paket) birlikte, iyileşen kestirimin dalışa yetişmesini sınırlıyor.

## 3. Tespit

Kaçırılan 39 karenin 32'si normal boyutta (30–35 px). Bulanıklık (σ 1 px) ve gürültü, 100 m'deki ~35 px'lik
işareti tespit sınırına itiyor. Bu, önceki statik ölçümle (96 karede 86 tespit) tutarlıdır. Kalan 7 kare,
yatışta ve uzaktan 9–11 px beklenen boyuttadır. Tespit oranı düşse de her geçişte yeterli kare yakalandı
(6–31 kare/koşu); sahte tespit yok.

H3 bu modelde (%76) sağlanmıyor. Gerçek GS kamerasındaki köşe gürültüsü ve bulanıklık ölçülmeden kesin
söylenemez. Pratik önlem: tarama irtifasını düşürmek (80 m'de işaret ~44 px) ya da hat aralığını daraltmak.

## 4. Güvenlik bulguları (görev mantığı, geo-lokalizasyon dışı)

![Karşılaştırma 4](kars4_kalkis_hold.png)

*Şekil K4 — Keşif İHA'nın el fırlatma sonrası ilk 100 s'si. Kırmızı kesikli çember: 140 m direklerin 40 m payı.*

1. **Kalkış Hold çemberi rüzgârla direğe yaklaşıyor.** El fırlatma doğuya, rüzgâra karşı yapılıyor. Uçak 100 m'ye
   daha kısa yer mesafesinde çıktığı için PX4 kalkış turlama çemberi ~50 m batıya kayıyor ve 140 m yüksekliğindeki
   direk D'nin (N 70, E 121) **5,5–17,2 m** yanından, ~97 m irtifada geçiyor. İdeal modda pay 49–52 m'ydi, yani
   orada da 40 m'lik kurala yakındı. Bu turlama `mavlink_takeoff.py --el-firlatma` ile PX4'ün kendi kalkış
   Hold'udur ve engel denetimi yoktur.
   Ayrıca `degerlendir_tam.py`'nin "çarpma/ihlal yok" bayrağı keşif İHA engel payını içermediği için bu durumu
   işaretlemedi.
   **Öneri:** Kalkış Hold merkezini sabit ve engel denetimli bir noktaya almak (ör. direklerden uzak bir
   `DO_REPOSITION`) ve keşif engel payını değerlendirme bayrağına eklemek.
2. **Keşif inişi rüzgâra duyarsız.** `kesif_inis.py` iniş yönünü kamikaze koridoru ve engellere göre seçiyor. 4/6
   koşuda 270° (batıya) seçildi; doğudan esen rüzgârla bu **kuyruk rüzgârlı iniş** demek ve uçak 56–126 m uzun
   indi. Yön 35° ve 300° seçilen t3 ve t4'te sapma 38 ve 63 m oldu. Pist dışı alan bu simde açık olduğu için
   kaza olmadı, ancak gerçek sahada risklidir.
   **Öneri:** Uygun yönler arasından rüzgâra en karşı olanı seçmek.

Dalış İHA'sının inişi (pist 90°, rüzgâra karşı) etkilenmedi: sapma 3,8–12,3 m, ideal modla aynı düzeyde.

## 5. Sonuç ve geçerlilik sınırları

- Gerçekçi hata modelinde zincir sağlam: 6/6 görev tamamlandı. Hedef, tutarlı bir belirsizlikle (σ95 ≈ 5 m,
  %100 kapsama) 1–4 m doğrulukla iletildi. Dalış İHA'sı işaret merkezinin medyan 1,2 m yanından geçti.
- Baskın hata kaynağı **ölçülmemiş boresight** (~1,2 m), ardından GNSS biası (~1 m) ve yaw (~1°). Gerçek uçuştan
  önce boresight'ın yerde bilinen noktalarla ölçülüp bapp'e verilmesi, tek başına en büyük iyileşmeyi sağlar.
  Daire deseni (H2) yaw ve boresight etkisini kısmen söndürür.
- Değerler **varsayımdır**: distorsiyon, boresight, GNSS ve rüzgâr gerçek donanımda ölçülünce güncellenmelidir.
  Bu koşularda RTK yoktur; iki uçağın GNSS biasları bağımsız rastgeledir.
- n = 6 tohum; istatistikler betimleyicidir.

## 6. Tekrarlanabilirlik

```bash
cd ~/sim/iha_sim_v2
bash test/gorev_tam_gercekci_2026-12-15/calistir.sh 1 2 3 4 5 6        # GERCEKCI=1, ~10 dk/tohum
source /opt/ros/jazzy/setup.bash && source ~/ros2_ws/install/setup.bash
G=test/gorev_tam_gercekci_2026-12-15; R=test/gorev_tam_rapor_2026-12-15
~/bapp/.venv-ros/bin/python $R/rapor_analiz.py $G/t{1..6} --out $G/rapor --etiket "gerçekçi hata modeli"
~/bapp/.venv-ros/bin/python $G/karsilastir.py --ideal $R/t{1..6} --gercekci $G/t{1..6} --out $G/rapor
```

Dosyalar (`rapor/`): `kars1…4` (karşılaştırma, PNG 300 dpi + PDF), `sekil1…8` (gerçekçi mod),
`karsilastirma.md/json`, `tablolar.md`, `kosular.csv`, `ozet.json`.
