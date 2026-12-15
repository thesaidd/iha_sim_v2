# İşbirlikçi Keşif ve LoRa Tetiklemeli Anında Kalkışlı Dalış İHA Görevi — Bilimsel Doğrulama Raporu (2026-12-15)

Bu rapor, BAP projesi kapsamında iki sabit kanatlı İHA'nın (**Keşif İHA**: `uav0 = tulpar`, 6 mm Global Shutter dik aşağı kamera; **Dalış İHA**: `uav1 = advanced_plane`, 6 mm Global Shutter burunda 15° aşağı eğimli kamera) **19 aşamalı tam görev çizelgesini (`gorev_durum.FAZLAR`)** Gazebo Harmonic + PX4 v1.17 SITL + ROS 2 Jazzy ortamında uçtan uca tamamlamasını belgeler.

![Üç tohumlu tam görev kuşbakışı gerçek yörüngeleri](iz_toplu.png)

*Şekil 1 — Üç bağımsız tohum koşusunda (`t1..t3`) Gazebo gerçek pozundan (`WGS84` ENU → PX4 NED) elde edilen kuşbakışı yörüngeler. Mavi: Keşif İHA (`uav0`), Turuncu: LoRa haberi geldiği anda kalkan Dalış İHA (`uav1`), Kırmızı kesikli çember: Keşife verilen tek görev bilgisi olan arama bölgesi (`R = 100 m`), Yeşil kare: tohumlu rastgele 2×2 m ArUco marker gerçeği.*

![19/19 görev çizelgesi canlı görev paneli çıktısı](panel_19_19.png)

*Şekil 2 — Görev sonunda `gorev_paneli.py` çıktısı (`t1`): Keşif ve dalış kameralarında ArUco tespiti, kuşbakışı harita ve `±40 m` hedef yakın planı, LoRa istatistikleri ve eksiksiz `19/19` görev zaman çizelgesi.*

---

## 1. Bilimsel Yöntem, Kısıtlar ve Gerçek-Veri İzolasyonu

1. **Gerçek-veri (ground-truth) izolasyonu:** `senaryo.py --tohum N` çıktısı iki ayrı bölümden oluşur:
   - `"gorev"`: Yalnız arama çemberinin merkezi (`47.401208516°, 8.5413805414°`, `uav0` NED `(360, -360) m`, üsten `509 m`) ve yarıçapı (`R = 100 m`). Uçuş düğümlerine **yalnız bu üç sayı** verilir.
   - `"gercek"`: Çember içinde düzgün alan dağılımıyla (`r = (R - 5)\sqrt{u}`) rastgele yerleştirilen `2,00 × 2,00 m` `DICT_4X4_50` (`id = 0`) ArUco işaretinin gerçek koordinatları ve yönelimi. Hiçbir uçuş/planlama düğümü bu bölümü, `.sdf` dünyasını veya `gz_gercek_poz.py` kaydını okumaz; `"gercek"` yalnız uçuş sonrası değerlendirmede (`degerlendir_tam.py`, `aruco_degerlendir.py`) kullanılır.
2. **Standart PX4 kontrol mimarisi:** Özel alt seviye L1/TECS/APF/Pure Pursuit denetleyicisi kullanılmamıştır. Tüm uçuş fazları standart PX4 `Offboard` (`TrajectorySetpoint` konum + hız → PX4 NPFG & TECS) ve yerleşik PX4 otonom modları (`AUTO_TAKEOFF`, `AUTO_LOITER`, `AUTO_MISSION`: `LOITER_TO_ALT → LAND`) ile yürütülür.
3. **Haberleşme gerçekçiliği:** Keşif İHA üzerindeki `bapp` `aruco_geolocator_node` + `lora_tx_node`, kestirimi 24 baytlık ikili `TargetReport` (CRC-16/CCITT-FALSE korumalı) paketine kodlar; `lora_relay.py --mod paket` Semtech SX1262 `SF7/125 kHz` havada kalma süresi (ToA ≈ `61,7 ms`), **ETSI EN 300 220-2 868 MHz g1 %1 görev döngüsü** (paketler arası ≈ `6,17 s` sessizlik), Gauss gecikme ve paket kaybı uygular.
4. **Koordinat çerçevesi tutarlılığı:** Gazebo `NavSat` sensörü `WGS84` elipsoidini, PX4 `MapProjection` ise küresel yerel düzlemi kullandığından `(-950, 200) m` uzaklıktaki dalış üssünde doğu ekseninde `%0,29` (`~2,8 m`) fark oluşur. `lora_yaklasma.py` içindeki `uav0_ne()` ve ayrım izleme hesabı global referans üzerinden tam dönüşüm yapacak biçimde güncellenmiş; değerlendiriciler de `WGS84` referansıyla çalışmıştır.

---

## 2. Geliştirilen Algoritmalar

### 2.1 LoRa Haberi Geldiği Anda Kalkış ve Uçuşta Dinamik Füzyon Güncellemesi (`--uav0-kaynak aninda`)
Önceki mimaride dalış İHA'sı (`uav1`), keşif İHA'sının (`uav0`) ya tamamen üssüne dönüp disarm olmasını (`--baslat-dosya`, ~260 s bekleme) ya da tarama hattını bitirip en az 8 s kararlı Hold çemberine oturmasını (`--uav0-kaynak canli`, ~45–75 s bekleme) yerde bekliyordu. Yeni akışta:
- İlk geçerli 24 bayt LoRa `TargetReport` paketi (`n_obs = 1..2`) `/bap/hedef_rapor_role` konusuna düştüğü anda `uav1` kalkış sonrası katılım, dalış hattı, tırmanış koridoru (`S → C`) ve dönüş/iniş rotasını (`yer_gorevi.yer_plani`) tüm 10 arena engeline karşı doğrular, PX4 iniş görevini yükler ve **yerde beklemeden kalkış komutunu verir** (`lora_kalkis_tepki_sn` medyan **1,90 s**).
- `uav1` pistten kalkıp yaklaşma hattına otururken (`s < -L - 30 m = -280 m` dalış kilidinden önce), `uav0` geçişini tamamladıkça %1 görev döngüsüyle gelen daha yüksek gözlem sayılı (`n_obs = 22..27`) RLS füzyon paketleri `hedef_guncelle_uygun()` ile denetlenir: kayma `≤ 25 m`, yanal sıçrama `≤ 15 m`, yeni dalış + tırmanış + dönüş rotası engellere tamamen açıksa hedef `T` havada kesintisiz güncellenir ve `s ≥ -280 m`'de kilitlenir.

### 2.2 Çarpışma Önleyici Sabit Açılı Dalış, Öngörülü CFIT Koruması ve 4B Canlı Trafik Kapısı
1. **Fiziksel süzülme zarfına uyumlu dalış profili:** Sabit kanatlı `advanced_plane` rölanti gazda kararlı olarak `~2,1–2,4 m/s` çökme hızına ulaşabildiğinden komut hattı `min(alcalma_siniri, suzulme_siniri) × 0,9 = 2,16 m/s` (`15 m/s` hızda **8,19°** etkin hat, `A = -250 m`'de `38,3 m` giriş irtifası, `75 m` düz hizalanma payı ve TECS gecikmesini telafi eden `3,5 s` irtifa öne-alma `komut_irtifa`) ile sürülür. Bu geometri hem kanat stall/aşırı dalış riskini ortadan kaldırır hem de burunda **15° aşağı eğimli** 6 mm kameranın (`FOV 45,4° × 34,7°`) yerdeki marker'ı `s ∈ [-80, -22] m` boyunca kadraj merkezine yakın tutmasını sağlar.
2. **Çok katmanlı dalış sonlandırma (`durma_karari`):**
   - Birincil ölçüt: hedefe 3B uzaklık `√(s² + x² + h²) ≤ 20,0 m` (`h ≈ 15,0 m`, `s ≈ -13,2 m`).
   - **Öngörülü CFIT (yere çarpma) koruması:** Anlık çökme hızı `v_sink` için pull-up tepki süresindeki (`τ = 1,5 s`) öngörülen dip `h - v_sink · τ < h_min (8,0 m)` ise `h_min` tabanına inilmesini beklemeden erken pull-up tetiklenir.
   - Yedek güvenlik katmanları: kesin irtifa tabanı (`h < 8,0 m`), hedef hizası geçişi (`s ≥ 0`) ve yanal koridor sınırı (`|x| > 40 m`).
3. **4B canlı hava trafik kapısı (`canli_trafik_acik`) ve iki katmanlı dönüş ayrımı:**
   - `uav1` anında kalktığı için yaklaşık `30 s` içinde dalış giriş kapısına (`s = -290 m`) ulaşır; bu sırada `uav0` (`100 m` irtifa) henüz arama çemberinden çıkıyor veya `uav1`'in planlanan dalış sonrası tırmanış koridorunu (`S → C`, `15 → 120 m`) kesiyor olabilir.
   - `canli_trafik_acik()`, `uav0`'ın anlık konumunu ve `[0, 12] s` ileri hız izdüşümünü kalan tüm `hat + tırmanış` noktalarıyla karşılaştırır: `uav0`, `120 + 40 = 160 m` dikey ayrım katmanına çıkmamışsa tüm koridora en az **150 m yatay** ve **40 m 3B** açıklık şartı aranır.
   - Koridor henüz boşalmamışsa `uav1` görevi iptal etmek veya trafiğe dalmak yerine engellerden arındırılmış `H @ 60 m` bekleme çemberine girer; `uav0` çemberden çıkıp **160 m** dönüş irtifasına yükseldiği anda `38,3 m` giriş irtifasına inerek dalışı tamamlar. Dönüşte `uav0` `160 m` katmanını ve kamikaze koridorundan uzak iniş yönünü (`kesif_inis --kamikaze-us 200 -950`, `+550 m` uzatılmış tırmanış koridoru kaçınması), `uav1` ise `120 m` katmanını (son `500 m`'de `60 m` iniş desenine alçalarak) kullanır.

---

## 3. Çoklu Tohum Gazebo SITL Uçuş Sonuçları (`t1`, `t2`, `t3`)

### 3.1 Genel Başarı, Tepki Süresi, Dalış Hassasiyeti ve Güvenlik Özeti

| Koşu | Tohum | Sonuç | Görev Çizelgesi | LoRa→Kalkış [s] | İlk→Kilitli Hedef Hatası [m] | Dalış Okuma [kare] | Gerçek Yatay Geçiş [m] | Gerçek Dip İrtifa [m] | Dalış İHA Engel Min [m] | İki İHA Eşzamanlı 3B Min [m] | Keşif / Dalış İniş Uzaklığı [m] | Toplam Süre [s] | RTF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `t1` | 1 | **TAMAM** | **19/19** | 3,00 | 0,58 → 0,56 (1×) | 18 (≤ 81 px) | **0,44** | **13,74** | 285,9 | 142,8 | 5,25 / 12,36 | 688 | 0,83 |
| `t2` | 2 | **TAMAM** | **19/19** | 1,90 | 0,99 → 1,13 (1×) | 16 (≤ 70 px) | **0,14** | **14,21** | 354,8 | 86,3 | 5,77 / 10,70 | 553 | 0,83 |
| `t3` | 3 | **TAMAM** | **19/19** | 1,00 | 0,17 → 0,25 (1×) | 23 (≤ 95 px) | **0,10** | **14,37** | 218,1 | 480,4 | 4,49 / 15,19 | 640 | 0,85 |

- **Eksiksiz görev çizelgesi başarısı:** **3/3 (%100)** koşuda 19 fazın tamamı (`eksik_fazlar = []`) sıfır çarpışma, sıfır devrilme ve sıfır ayrım/engel ihlaliyle tamamlandı.
- **LoRa anında kalkış tepkisi:** LoRa raporunun `uav1`'e ulaşmasından (`rapor_gonderildi`) kalkış komutuna (`kamikaze_kalkis`) geçen süre **1,00–3,00 s** (medyan **1,90 s**; düğüm içi planlama + PX4 iniş görevi yükleme süresi `0,7–2,5 s`).
- **Dalış doğruluğu (Gazebo gerçeği):** Dalış hattı boyunca yanal takip hatası üç koşuda da en çok **0,1 m**; gerçek ArUco merkezine en yakın yatay geçiş **0,10–0,44 m** (medyan **0,14 m**). Dalış 3B durma mesafesi PX4'te `19,74 / 19,96 / 19,76 m` (`≤ 20,0 m`) olarak gerçekleşti.
- **Çarpışma ve CFIT güvenliği (Gazebo gerçeği):**
  - Dalış ve pull-up boyunca gerçek en düşük yer irtifası **13,74–14,37 m** (`8,0 m` güvenlik tabanının `~6 m` üzerinde).
  - `uav1` tüm 140 m direklerden ve binalardan en az **218,1 m**, `uav0` en az **38,6–50,3 m** uzaktan geçti.
  - Üç koşuda da `uav1` `s = -290 m` kapısına vardığında `canli_trafik_acik` gerçek zamanlı devreye girdi (`t1`: `uav0` koridora yatay `73 m`, `t2`: yatay `63 m`, `t3`: `S → C` tırmanış hattına 3B `9 m` yakındı); `uav1` `H @ 60 m` çemberinde bekleyip koridor açılınca daldı ve iki İHA arasındaki **gerçek eşzamanlı 3B mesafe hiçbir anda 86,3 m'nin altına düşmedi** (`t1: 142,8 m`, `t2: 86,3 m`, `t3: 480,4 m`; kural `≥ 40 m`).

![Tohum 1 yörünge, eşzamanlı irtifa katmanları ve dalış/okuma profili](t1/iz_tam.png)

*Şekil 3 — `t1` koşusunun üçlü analizi: (Sol) Kuşbakışı gerçek yörüngeler, `H` trafik bekleme çemberi ve üsler; (Sağ üst) Eşzamanlı zaman–irtifa profili (`uav0` 100 m tarama → 160 m dönüş, `uav1` anında kalkış → 60 m bekleme → dalış/okuma → 120 m dönüş); (Sağ alt) Dalış hattı `s`–irtifa kesitinde 18 karelik ArUco okuma penceresi ve `13,7 m` gerçek pull-up dip noktası.*

### 3.2 Keşif ve Dalış Kameralarında ArUco Algılama ve Konumlandırma Doğruluğu

| Koşu | Keşif (`uav0`, 100 m dik) Tespit / Beklenen | Keşif Sahte Tespit | Keşif Son Rapor Hatası [m] (`σ95`) | Dalış (`uav1`, 15° eğik) Okuma Karesi (`≥40 px` Oran) | Dalış Sahte Tespit | Dalış İlk→Son 3B Mesafe [m] | Dalış Kendi Füzyon Hatası [m] (`σ95`) |
|---|---|---|---|---|---|---|---|
| `t1` | 27 / 27 (%100,0) | 0 / 3844 | **0,57** (1,65) | 18 kare (16/18, %88,9) | 0 / 3410 | 74,7 → 29,8 | **0,43** (2,14) |
| `t2` | 23 / 24 (%95,8) | 0 / 2943 | **1,13** (1,66) | 16 kare (14/14, %100,0) | 0 / 2788 | 73,4 → 35,1 | **1,08** (2,43) |
| `t3` | 22 / 22 (%100,0) | 0 / 3639 | **0,25** (1,73) | 23 kare (22/22, %100,0) | 0 / 3572 | 79,4 → 27,8 | **1,01** (1,98) |

- Keşif kamerasında toplam **72/73 (%98,6)** beklenen karede tespit yapıldı (`0 / 10 426` sahte tespit); gönderilen toplam `1 048` LoRa raporunun **%100'ünde** gerçek hata `≤ σ95` sınırları içinde kaldı.
- Dalış İHA'sının burun kamerasında dalış boyunca marker boyutu `22 px`'ten `95 px`'e büyürken koşu başına **16–23 ardışık karede** (`≥ 40 px` görünür boyutta toplam **52/54, %96,3**) `ARUCO-0` okundu (`0 / 9 770` sahte tespit) ve `uav1`'in kendi bağımsız ray-cast füzyonu da gerçek marker konumunu **0,43–1,08 m** doğrulukla (`%100 ≤ σ95`) kestirdi.

### 3.3 19 Aşamalı Görev Zaman Çizelgesi (`gorev_durum.FAZLAR`, saniye)

| # | Faz Kodu | Açıklama | `t1` [s] | `t2` [s] | `t3` [s] |
|---|---|---|---|---|---|
| 1 | `hazirlik` | Simülasyon ve düğümler hazır, `uav0` orijinde, `uav1` `(200, -950)` pistinde disarmed | 0,0 | 0,0 | 0,0 |
| 2 | `kesif_kalkis` | Keşif İHA el fırlatma ile kalkış → 100 m Hold | 0,0 | 0,0 | 0,0 |
| 3 | `tarama` | Arama çemberine (`R = 100 m`) transit ve şeritli tarama başlangıcı | 55,1 | 55,1 | 55,1 |
| 4 | `tespit` | Keşif kamerası `ARUCO-0` işaretini ilk kez tespit etti | 352,2 | 214,5 | 274,7 |
| 5 | `rapor_gonderildi` | İlk 24 bayt `TargetReport` LoRa üzerinden dalış İHA'sına ulaştı | 352,7 | 214,7 | 274,9 |
| 6 | `kesif_cikis` | Keşif İHA dalış koridorundan ayrılacak biçimde üs yönlü çıkışa geçti | 352,4 | 214,6 | 274,9 |
| 7 | `kamikaze_kalkis` | **LoRa haberi üzerine dalış İHA'sı anında kalkış komutunu aldı** | **355,7** | **216,6** | **275,9** |
| 8 | `yaklasma` | Dalış İHA'sı kalkış irtifasını (`25 m`) geçip OFFBOARD yaklaşma hattına katıldı | 366,7 | 227,6 | 286,9 |
| 9 | `kesif_cember_disi` | Keşif İHA marker kestiriminden `≥ 250 m` uzaklaştı | 394,5 | 256,3 | 301,3 |
| 10 | `kesif_donus` | Keşif İHA `160 m` seyir katmanına tırmanarak üs dönüş/iniş desenine girdi | 436,6 | 285,8 | 314,5 |
| 11 | `dalis` | Canlı trafik kapısı açıldı; dalış İHA'sı `A` noktasından (`38,3 m`) dalışa başladı | 432,7 | 296,1 | 395,4 |
| 12 | `okuma` | Dalış esnasında dalış İHA'sının burun kamerası `ARUCO-0` işaretini okudu | 447,9 | 311,8 | 410,4 |
| 13 | `tirmanis` | `3B ≤ 20 m` sınırında dalış bitirildi, `120 m` güvenli irtifaya pull-up başladı | 453,2 | 317,1 | 415,9 |
| 14 | `kamikaze_donus` | Dalış İHA'sı `120 m`'de engellerden ayrık rotayla kendi üssüne dönüşe geçti | 489,2 | 352,6 | 450,9 |
| 15 | `kesif_inis` | Keşif İHA son yaklaşma ve iniş fazında | 598,2 | 466,7 | 458,8 |
| 16 | `kesif_disarm` | Keşif İHA kalktığı noktaya (`4,5–5,8 m`) indi ve disarm oldu | 646,1 | 516,7 | 508,3 |
| 17 | `kamikaze_inis` | Dalış İHA'sı `LOITER_TO_ALT → LAND` iniş görevine devredildi | 594,2 | 459,1 | 550,9 |
| 18 | `kamikaze_disarm` | Dalış İHA'sı kalktığı piste (`10,7–15,2 m`) indi ve disarm oldu | 684,7 | 549,6 | 636,4 |
| 19 | `tamam` | Görev çizelgesi 19/19 eksiksiz tamamlandı | 687,6 | 552,6 | 639,6 |

*(Not: Eşzamanlı iki İHA operasyonunda keşif ve dalış İHA'larının dönüş/iniş fazları paralel yürüdüğünden tamamlanma sırası hedef tohumuna göre doğal olarak yer değiştirebilir; 19 fazın tamamı her koşuda gerçekleşmiştir.)*

---

## 4. Tekrarlanabilir Çalıştırma Komutları

```bash
# 1) Kuru testler (simülasyon başlatmaz; 50 tohum plan/ayrım + kinematik akış + 19/19 panel doğrulaması)
source /opt/ros/jazzy/setup.bash && source ~/ros2_ws/install/setup.bash
~/bapp/.venv-ros/bin/python ~/sim/iha_sim_v2/gorev_cember_dalis_test.py

# 2) Başsız (headless, yüksek RTF) tam görev SITL uçuşu (ör. tohum 1)
cd ~/sim/iha_sim_v2
GPU=1 TOHUM=1 bash test/gorev_tam_2026-12-15/gorev_tam.sh test/gorev_tam_2026-12-15/t1

# 3) Görsel mod (Gazebo penceresi uav0 → kalkışta uav1 otomatik kamera takibi + canlı 19/19 görev paneli)
cd ~/sim/iha_sim_v2
GOR=1 GPU=1 TOHUM=1 bash test/gorev_tam_2026-12-15/gorev_tam.sh test/gorev_tam_2026-12-15/t1_gorsel

# 4) Çoklu tohum özet tablosu ve yörünge figürleri
~/bapp/.venv-ros/bin/python test/gorev_tam_2026-12-15/ozet_tam.py test/gorev_tam_2026-12-15/t1 test/gorev_tam_2026-12-15/t2 test/gorev_tam_2026-12-15/t3
~/bapp/.venv-ros/bin/python test/gorev_tam_2026-12-15/iz_tam_ciz.py test/gorev_tam_2026-12-15/t1 test/gorev_tam_2026-12-15/t2 test/gorev_tam_2026-12-15/t3 --toplu test/gorev_tam_2026-12-15/iz_toplu.png
```

---

## 5. Bilinen Sınırlar ve Gerçek Uçuşa Geçiş Notları

1. **Simülatör ortamı ve örneklem:** Doğrulama nominal atmosferde (`GERCEKCI=0`) üç farklı tohumla (`n = 3`) yapılmıştır; rüzgâr, kamera distorsiyonu ve boresight sapmalı (`GERCEKCI=1`) koşularda hedef kestirim ve dalış yanal sapmasının `~1,5–2,0 m` mertebesine büyümesi beklenir.
2. **Sabit kanat süzülme açısı ve pist yönü kısıtı:** `advanced_plane` modelinin `AdvancedLiftDrag` eklentisi yalnız Gazebo `yaw = 0` (`pist_yonu = 90°`) doğma yönünde simetrik kaldırma ürettiğinden uzak üs pist yönü `90°` tutulmuştur; rölanti süzülme oranı nedeniyle etkin dalış açısı `8,19°` (ölçülen `6,8–6,9°`) olarak sınırlandırılmıştır.
3. **Kapanışta `gz-transport` uyarısı:** Simülasyon kapatılırken (`launch_all.sh stop`) arka plandaki `gz_gercek_poz.py` C++ protobuf yıkıcısı `SIGABRT` üretebilmektedir (`t2`); tüm uçuş verisi disarm sonrasında diske yazılmış olduğundan ölçümleri etkilemez.
4. **Gerçek donanıma taşınmayacak SITL parametreleri:** `SIM_ONLY_PARAMS` (`ASPD_DO_CHECKS=0`, `NAV_DLL_ACT=0`, `ASPD_SCALE_APPLY=0`, `EKF2_IMU_CTRL=5`) yalnızca Gazebo SITL sensör kısıtları içindir; gerçek uçuşta devre dışı bırakılmalıdır.
