# -*- coding: utf-8 -*-
"""Makale metni. Sayılar yap.py içinde veriden üretilen tablolarla tutarlıdır."""

BASLIK = "İşbirlikçi Sabit Kanatlı İHA’larla Keşif–Dalış Görevinin Gerçekçi Sensör Hata Modeli Altında Simülasyon Doğrulaması"
YAZAR = "Yazar adı"          # [TODO: yazar listesi]
KURUM = "Kurum, Bölüm, Şehir, Türkiye\ne-posta@kurum.edu.tr"

OZ = ("Bu çalışma, biri arama ve tespit, diğeri hedefe yönelmiş alçalma görevini üstlenen iki sabit kanatlı "
"insansız hava aracından (İHA) oluşan işbirlikçi bir sistemin uçtan uca görev zincirini Gazebo Harmonic ve PX4 "
"v1.17 yazılım-döngüde (SITL) ortamında doğrular. Keşif aracı, kendisine yalnızca merkezi ve yarıçapı verilen "
"uzak bir arama çemberini şeritler hâlinde tarar; bulduğu 2 × 2 m’lik ArUco işaretinin coğrafi konumunu kamera "
"ışını–zemin kesişimi ve çok kareli füzyonla kestirip 24 baytlık bir raporla LoRa üzerinden ikinci araca iletir; "
"ikinci araç ilk paketle birlikte pistten kalkar, yaklaşır, yaklaşık 7°’lik bir hatla alçalır, işareti kendi "
"burun kamerasıyla okur ve hedefe 3B 20 m kala güvenlik gereği durup tırmanır. Aynı 19 fazlı görev, onar tohumla "
"iki koşulda koşuldu: sensör hatası eklenmemiş ideal benzetim ve parametrik bir hata modeli (fıçı distorsiyonu, "
"boresight kayması, GNSS biası ve gezinmesi, magnetometre sert demiri, 4 m/s rüzgâr) içeren gerçekçi benzetim. "
"Son raporun yatay hatası ideal kolda medyan 0,78 m, gerçekçi kolda 1,83 m ölçüldü. Hata, kare başına bileşenlerine "
"ayrıştırıldı: gerçekçi kolda en büyük katkı 1,72 m ile yaw kestirim hatasından, 1,23 m ile kamera ve tespit "
"zincirinden gelir; yatay konum hatasının katkısı 0,07 m’ye kadar bastırılmıştır. Ölçülen kare başı hata vektörü, "
"yalnızca tutum hatalarından kurulan geometrik modelle R² = 0,89–0,94 uyum gösterir. Dalışın işarete gerçek yatay "
"geçişi, eşli bir açık/kapalı deneyde, son fazda ikinci aracın kendi kamerasıyla hattı yanal kaydırması sayesinde "
"1,59 m’den 0,40 m’ye indirilerek 1,0 m hedefi karşılandı; bu düzeltme ıskalamayı keşif raporunun hatasından "
"ayırmaktadır (eğim 1,01 → 0,34). Çalışma, benzetimin görünmeyen sınırlarını da açıkça listeler: hata modeli "
"parametreleri gerçek donanımda ölçülmemiştir, hava hızı sensörü rüzgârı yansıtmadığı için rüzgâra duyarlı iniş "
"doğrulanamamıştır ve sensör gürültüsü tohumlanmadığından koşular bire bir tekrarlanamaz.")

ANAHTAR = ("sabit kanatlı İHA, işbirlikçi görev, PX4 SITL, Gazebo, ArUco, geo-lokalizasyon, LoRa, hata bütçesi, "
"belirsizlik kalibrasyonu, simülasyon doğrulaması")

ABSTRACT = ("This paper reports an end-to-end simulation validation of a cooperative system of two fixed-wing "
"unmanned aerial vehicles (UAVs) — one for search and detection, one for a target-directed descent — in Gazebo "
"Harmonic with PX4 v1.17 software-in-the-loop. Given only the centre and radius of a distant search circle, the "
"scouting aircraft flies a lane pattern, estimates the geographic position of a 2 × 2 m ArUco marker by "
"camera-ray/ground intersection with multi-frame fusion, and relays a 24-byte report over LoRa; the second "
"aircraft launches on the first packet, approaches, descends along a ≈7° path, reads the marker with its own nose "
"camera and, for safety, stops 20 m from the target in 3-D before climbing away. The same 19-phase mission was "
"flown with ten seeds under two conditions: an ideal simulation and one with a parametric error model (barrel "
"distortion, boresight offset, GNSS bias and drift, magnetometer hard-iron, 4 m/s wind). The median horizontal "
"error of the final report was 0.78 m (ideal) and 1.83 m (realistic). A per-frame error budget attributes the "
"largest realistic contributions to yaw estimation (1.72 m) and the camera/detection chain (1.23 m), while the "
"horizontal position contribution is suppressed to 0.07 m; a purely geometric model built from attitude errors "
"explains the measured error vectors with R² = 0.89–0.94. In a paired on/off experiment, letting the diving "
"aircraft shift its path laterally from its own camera reading in the final phase reduced the true horizontal "
"pass from 1.59 m to 0.40 m, meeting the 1.0 m goal and decoupling the miss from the scout’s report error "
"(slope 1.01 → 0.34). The limits of the simulation are stated explicitly: the error-model parameters are "
"assumptions, the airspeed sensor does not see the wind, and the sensor noise is not seeded.")

# ---------------------------------------------------------------- gövde
GOVDE = [
("h1", "Giriş"),
("p", "Sabit kanatlı bir insansız hava aracının geniş bir alanı tarayıp yerdeki bir işareti bulması, bulduğu "
 "konumu ikinci bir araca iletmesi ve ikinci aracın bu konuma yönelmesi, tek tek bakıldığında olgun sayılabilecek "
 "bileşenlerden oluşur: şerit planlama, işaret tespiti, kamera tabanlı geo-lokalizasyon, dar bantlı telsiz ve "
 "sabit kanat rehberliği. Buna karşın bu bileşenlerin uçtan uca, tek bir görev zinciri olarak ve çok tekrarlı "
 "biçimde doğrulandığı çalışma görece azdır. Zincirin değeri en zayıf halkasıyla sınırlıdır: tespit kusursuz olsa "
 "bile araç tutumu birkaç derece yanlış kestirildiğinde yüz metre irtifadan yapılan bir ışın–zemin kesişimi "
 "metrelerce kayar; konum kestirimi doğru olsa bile ikinci aracın kendi konum biası hedefi aynı miktarda "
 "ıskalatır."),
("p", "Benzetim bu zinciri ucuza kapatmayı mümkün kılar; ancak ideal bir benzetici sensörleri kusursuz "
 "varsaydığından gerçek uçuş beklentisini sistematik biçimde iyimser kılar. Bu, yazında uzun süredir tartışılan "
 "“gerçeklik açığı” sorununun somut bir görünümüdür [13], [14]. Bu çalışmanın amacı, söz konusu iyimserliği "
 "nicelemek ve kaynaklarına ayrıştırmaktır: aynı 19 fazlı görevi, aynı tohum kümesiyle, bir kez sensör hatası "
 "olmadan, bir kez de parametrik bir hata modeliyle koşturup aradaki farkın nereden geldiğini kare düzeyinde "
 "ölçeriz."),
("p", "Benzetim ortamı, hatanın kaynaklarına ayrıştırılabilmesi için gerçek dünyada bulunmayan bir imkân sunar: "
 "fizik motorunun tuttuğu gerçek araç pozu. Bu çalışmada tüm hatalar Gazebo’nun gerçek pozuna göre ölçülür; gerçek "
 "poz hiçbir uçuş yazılımı bileşenine açılmaz, yalnızca uçuş sonrası değerlendirmede kullanılır. Böylece kamera "
 "zinciri ile araç durum kestirimi, aynı kare üzerinde birbirinden ayrılabilir."),
("p", "Katkılarımız yalnızca ölçülenlerle sınırlıdır ve şunlardır: (i) iki sabit kanatlı İHA ile 19 fazlı uçtan "
 "uca bir keşif–dalış görevinin, iki koşulda onar tohumla doğrulanması; (ii) açık varsayımlarla tanımlanmış "
 "parametrik bir sensör hata modeli ve bu modelin görev başarımı üzerindeki etkisinin ölçülmesi; (iii) hedef "
 "konum hatasının kamera, tutum ve konum bileşenlerine ayrıştırıldığı, gerçek pozla doğrulanmış bir hata bütçesi "
 "ve bu bütçeyi R² = 0,89–0,94 ile açıklayan geometrik bir model; (iv) raporlanan σ95 belirsizliğinin deneysel "
 "kalibrasyonu ve bu kalibrasyonun hangi koşullarda bozulduğunun gösterilmesi; (v) dalış ıskalamasının kök "
 "nedeninin bir hata modeline bağlanması ve kapsam içi bir düzeltmenin eşli deneyle sınanması; (vi) benzetimin "
 "görünmeyen sınırlarının açık listesi."),
("p", "Makalenin geri kalanı şöyle düzenlenmiştir: Bölüm II ilgili çalışmaları özetler; Bölüm III sistem "
 "mimarisini, Bölüm IV hata modelini, Bölüm V deney tasarımını tanıtır; Bölüm VI sonuçları, Bölüm VII bunların "
 "yorumunu verir; Bölüm VIII sınırlılıkları, Bölüm IX sonucu ve gelecek çalışmayı içerir."),

("h1", "İlgili Çalışmalar"),
("h2", "Sabit kanatlı İHA ile görsel geo-lokalizasyon"),
("p", "Küçük sabit kanatlı araçlarla görsel hedef konumlandırma, Barber ve arkadaşlarının yerçekimi destekli "
 "boresight kalibrasyonu ve özyinelemeli en küçük kareler füzyonu önerdiği çalışmayla birlikte olgunlaşmıştır [1]; "
 "aynı grubun kontrol konferansı bildirisinde uçuş sonuçları 11 m mertebesinde hata ile raporlanmıştır [2]. "
 "Quigley ve arkadaşları gimbal’li kamera taşıyan bir mini İHA ile hedef edinme ve gözetleme zincirini "
 "göstermiştir [3]. Campbell ve Whitacre, birden çok aracın gözlemlerini birleştirerek izleme doğruluğunu "
 "artırmıştır [4]. Bu çalışmaların ortak bulgusu, baskın hata teriminin kamera çözünürlüğü değil araç tutumu ve "
 "konumu olduğudur; aşağıda bu bulguyu kendi hata bütçemizle niceliksel olarak yeniden üretiyoruz."),
("h2", "İşaret tespiti ve düzlemsel poz"),
("p", "ArUco sözlükleri ve tespit hattı Garrido-Jurado ve arkadaşları tarafından tanımlanmıştır [5]; AprilTag [6] "
 "benzer bir rol oynar. Dört köşeden düzlemsel poz çıkarımı için IPPE [7] kullanılır; kamera modeli ve "
 "distorsiyon parametreleri Zhang’ın kalibrasyon çerçevesine dayanır [8]. Bu çalışmada tespit için ArUco, kare "
 "başına ikinci bir konum gözlemi için IPPE tabanlı PnP kullanılmıştır."),
("h2", "Benzetim ortamları ve gerçeklik açığı"),
("p", "PX4 [9] uçuş yazılımı, Gazebo [10] fizik ve sensör benzetimi ve ROS 2 [11] ara katmanı, hava aracı "
 "benzetiminde yaygın bir yığın oluşturur; RotorS [12] bu yığının döner kanat örneğidir. Benzetimden gerçeğe "
 "aktarımın sınırları [13] ve [14]’te tartışılmıştır. Sabit kanatlı araçlar için PX4–Gazebo tabanlı doğrulama "
 "çalışmaları sürmektedir [22]. Bizim katkımız, hata modelini açık parametrelerle tanımlayıp etkisini aynı görev "
 "üzerinde ölçmek ve benzetimin kendi kusurlarını (hava hızı sensörünün rüzgâra körlüğü, tohumlanmayan gürültü) "
 "sonuçların bir parçası olarak raporlamaktır."),
("h2", "Rehberlik, kapsama ve haberleşme"),
("p", "Sabit kanat rehberliği ve toplam enerji denetimi için [15] ve [16]; rüzgârlı koşullarda sabit kanat "
 "rehberliğinin sınırları için [17] temel alınmıştır. Alan kapsama planlaması [19]’da derlenmiştir. LoRa’nın "
 "menzil, veri hızı ve görev döngüsü kısıtları [18]’de incelenmiştir; bu çalışmada telsiz istatistiksel bir "
 "modelle temsil edilmiştir."),

("h1", "Sistem Mimarisi"),
("fig", "f01_mimari", "Sistem mimarisi. Gazebo fizik, kamera ve sensör benzetimini; PX4 SITL durum kestirimi ve "
 "denetimi sağlar. Keşif aracının tespit–füzyon zinciri 24 baytlık raporu LoRa ile dalış aracına iletir. "
 "Değerlendirme, uçuş yazılımına kapalı olan Gazebo gerçek pozuna göre yapılır.", 2),
("h2", "Benzetim yığını"),
("p", "Deneyler Ubuntu 24.04 (WSL2) üzerinde ROS 2 Jazzy, Gazebo Harmonic (gz 8.15) ve PX4 v1.17.0 SITL ile "
 "yürütülmüştür; PX4 ile ROS 2 arasındaki bağ Micro XRCE-DDS ajanıyla kurulur. Her araç kendi PX4 örneğini ve "
 "kendi EKF2 durum kestiricisini çalıştırır. Şekil {f01_mimari} bileşenleri ve aralarındaki veri akışını gösterir. Tablo {T1} yığının ve araçların temel parametrelerini özetler."),
("tbl", "T1"),
("h2", "Hava araçları"),
("p", "Keşif aracı (uav0), projede geliştirilen gerçek hava aracının benzetim ikizi olan Tulpar’dır: itici "
 "pervaneli, çift kuyruk kirişli, ters-V kuyruklu, 170 cm kanat açıklığına ve 2,3 kg kütleye sahip bir uçaktır ve "
 "el fırlatmayla havalanır. Aerodinamik katsayıları ölçülmemiş, fiziksel tahminle ölçeklenmiştir; bu, Bölüm "
 "VIII’de açık bir sınırlılık olarak kaydedilmiştir. Gövde altına, dik aşağı bakan 6 mm odaklı bir global shutter "
 "kamera (1456 × 1088) yerleştirilmiştir. Dalış aracı (uav1) 1 kg kütleli `advanced_plane` modelidir; pistten "
 "tekerlekli kalkış yapar ve burnunda 15° aşağı bakan ikinci bir kamera taşır."),
("h2", "Algılama ve geo-lokalizasyon zinciri"),
("p", "Her kamera karesinde ArUco tespiti yapılır ve köşeler alt piksel doğruluğunda inceltilir. Tespit edilen "
 "dört köşeden iki bağımsız konum gözlemi üretilir. Birincisi ışın–zemin kesişimidir: piksel, distorsiyon "
 "giderilip kamera ışınına çevrilir, ışın araç tutumuyla döndürülür ve düz zemin düzlemiyle kesiştirilir. "
 "Kovaryans, piksel gürültüsü, tutum hatası (yatış/yunuslama ve ayrı olarak sapma), kamera konumu ve zemin "
 "yüksekliği belirsizliklerinin birinci dereceden yayılımıyla hesaplanır. İkincisi IPPE tabanlı düzlemsel poz "
 "çözümüdür [7]."),
("p", "Gözlemler, durağan hedef varsayımıyla bilgi ağırlıklı özyinelemeli en küçük kareler (süreç gürültüsü sıfır "
 "olan Kalman güncellemesi [20]) ile birleştirilir ve Mahalanobis kapısıyla elenir. Burada önemli bir ayrım "
 "vardır: ortalama alma yalnızca kareden kareye değişen hataları küçültür; GNSS konum biası ya da geçiş boyunca "
 "sabit kalan tutum biası gibi ortak terimler N gözlemle sönmez. Bu nedenle çıkış kovaryansı iki parçalıdır: "
 "gözlem sayısıyla küçülen filtre terimi ve kabul edilen gözlemlerin ortak-bias kovaryanslarının ortalaması. "
 "Raporlanan σ95, bu toplam kovaryansın yatay %95 hata yarıçapıdır. Ayrımın pratik sonucu Bölüm VI-H’de "
 "görülecektir: kalite kapısı olarak ortak biası içeren σ95 değil, yalnız filtre terimi kullanılmalıdır."),
("h2", "Haberleşme"),
("p", "Hedef raporu 24 baytlık sabit alanlı bir yapıdır: işaret kimliği, enlem ve boylam (1e-7°), irtifa, kuzey "
 "ve doğu standart sapmaları, bunların ilintisi, gözlem sayısı ve zaman damgası. Rapor, 868 MHz LoRa bağını %1 "
 "görev döngüsü kısıtıyla taklit eden bir röle düğümü üzerinden iletilir; gecikme kırpılmış Gauss, kayıp Bernoulli "
 "modeliyle üretilir. Uçuş dışı doğrulamada 1000 pakette gerçekleşen kayıp %2,8, röle gecikmesi ortalama 49,9 ms, "
 "uçtan uca gecikme p50 93,8 ms ve p95 161,7 ms ölçülmüştür. Gerçek bir telsiz, menzil, girişim ya da antenin yön "
 "diyagramı modellenmemiştir."),
("h2", "Görev çizelgesi ve güvenlik zarfı"),
("p", "Görev, bir durum yayıncısı tarafından izlenen 19 fazdan oluşur (Tablo {T3}). Keşif aracına yalnızca arama "
 "çemberinin merkezi ve 100 m yarıçapı verilir; işaretin gerçek konumu tohuma bağlı olarak çemberin içinde "
 "rastgele seçilir ve uçuş yazılımına hiçbir biçimde açılmaz. Keşif aracı çembere geçiş yapar, şeritler hâlinde "
 "tarar, ilk tespitte hattı tamamlayıp üsse yönlü çıkışa geçer. İlk LoRa paketi dalış aracına ulaştığı anda ikinci "
 "araç kalkış komutunu alır."),
("p", "Güvenlik zarfı üç kuraldan oluşur ve bunların hiçbiri bu çalışmada gevşetilmemiştir: alçalma, kestirilen "
 "hedefe 3B uzaklık 20 m’ye indiğinde sonlandırılır; 8 m’lik bir irtifa tabanı vardır ve öngörülü bir çökme hızı "
 "koruması bu tabana sarkmayı engeller; iki araç arasındaki en küçük 3B ayrım 40 m’nin altına inmemelidir. Hedefe "
 "temas yoktur; dalış, hedefin üstünde durup tırmanan bir test manevrasıdır. Dalış aracı, dalış girişinde canlı "
 "bir trafik kapısından geçer ve kapı doluysa 60 m’de bekler."),
("fig", "f02_harita", "Örnek bir koşunun (gerçekçi kol, tohum 8) kuş bakışı izi. Keşif aracı orijinden kalkıp "
 "arama çemberini tarar ve üsse döner; dalış aracı 1 km batıdaki pistinden kalkıp işarete yönelir, alçalır ve "
 "üssüne döner. İzler Gazebo gerçek pozundandır.", 2),
("fig", "f03_zaman", "19 fazlı görevin zaman çizelgesi (gerçekçi kol, tamamlanan sekiz koşunun medyanı). Dalış "
 "aracı ilk LoRa paketine kadar pistte bekler; kalkış tepkisi medyan 1,8 s’dir.", 2),
("tbl", "T3"),

("h1", "Gerçekçi Hata Modeli"),
("p", "İdeal benzetimde PX4’ün yatay konum hatası 0,1 m, yaw hatası 0,2° mertebesindedir; bu, hiçbir gerçek "
 "donanımın sunmadığı bir doğruluktur ve zincirin tamamını iyimser kılar. Gerçekçi kol, model dosyalarına ve "
 "algılama hattına Tablo {T2}’deki hata kaynaklarını ekler. Değerlerin tamamı, tipik ticari donanım için yapılmış "
 "mühendislik tahminleridir ve gerçek donanımda ölçülmemiştir; bu nedenle gerçekçi kol, gerçeğe göre iyimser de "
 "kötümser de olabilir."),
("tbl", "T2"),
("p", "Kamera tarafında Brown–Conrady fıçı distorsiyonu, kamera montajında küçük bir boresight kayması, Gauss "
 "bulanıklığı ve atış/okuma gürültüsü uygulanır. GNSS tarafında, gz-sensors’ın Gauss gürültü modeli kullanılarak "
 "yükleme anında çekilen sabit bir bias, birinci dereceden Gauss–Markov gezinme (σ 0,7 m, τ 300 s) ve beyaz "
 "gürültü eklenir; işaretler her eksen için bağımsız seçildiğinden iki aracın sabit biasları ilintisizdir. "
 "Magnetometreye kalibrasyon sonrası kalan sert demir artığı, dünyaya doğudan 4 m/s sabit rüzgâr eklenir."),
("p", "Önemli bir uygulama ayrıntısı, NavSat yatay gürültüsünün doğrudan enlem ve boylama derece cinsinden "
 "eklenmesidir; metre cinsinden verilen parametreler bu nedenle 1/111320 ile dereceye çevrilir ve sabit biasın "
 "doğu bileşeni enlem kosinüsü kadar (47,4°’de yaklaşık %68) küçülür. Bu ayrıntı gözden kaçarsa doğu yönündeki "
 "hata sistematik olarak yanlış ölçeklenir."),
("p", "Hata modeliyle birlikte, füzyonun ortak-bias kovaryansını besleyen belirsizlik parametreleri de "
 "ayarlanmıştır: GNSS biası 1,0 m, tutum biası 0,45°, sapma biası 1,5° ve zemin yüksekliği belirsizliği 1,0 m. Bu "
 "değerler raporlanan σ95’i belirler ve Bölüm VI-C’de deneysel olarak sınanır."),
("p", "Gerçekçi kolda ayrıca, önceki bir çalışma turunda ölçülüp doğrulanmış dört iyileştirme açıktır: üç "
 "kalibrasyon uçuşundan kestirilen boresight düzeltmesi; aracın bilinen kalkış noktasıyla EKF orijinindeki GNSS "
 "biasının giderilmesi; gürültülü karelere uyarlanmış dedektör ön ayarı; ve kalkış bekleme çemberinin direklerden "
 "uzağa taşınması. Bunlar Bölüm V-A’da ayrıntılandırılan bir karşılaştırma asimetrisi yaratır ve sonuçlar "
 "okunurken dikkate alınmalıdır."),

("h1", "Deney Tasarımı"),
("h2", "İki kol ve bir eşli alt deney"),
("p", "Ana deney iki koldan oluşur. İdeal kol (`GERCEKCI=0`) sensör hata modeli içermez ve en iyi durum "
 "referansıdır. Gerçekçi kol (`GERCEKCI=1`), Tablo {T2}’deki hata modeline ek olarak yukarıdaki dört iyileştirmeyi "
 "ve dalışta yanal düzeltmeyi içerir. Her kol 1–10 tohumlarıyla, penceresiz ve GPU donanım hızlandırmalı olarak "
 "koşulmuştur; koşu başına süre yaklaşık sekiz dakikadır."),
("p", "Bu iki kolun yazılım yapılandırması bire bir aynı değildir: iyileştirmeler yalnız gerçekçi kolda açıktır. "
 "Dolayısıyla kollar arası fark, “aynı sistemin hatalı sensörlerle kaybettiği doğruluk” değil, “temel sistemin "
 "kusursuz sensörlerle ulaştığı doğruluk ile iyileştirilmiş sistemin gerçekçi sensörlerle ulaştığı doğruluk” "
 "karşılaştırmasıdır. Bu bilinçli bir tercihtir: ilgilendiğimiz soru, elimizdeki en iyi yapılandırmanın gerçekçi "
 "koşullarda nereye vardığıdır. Tek bir değişkenin etkisini yalıtmak gerektiğinde eşli bir alt deney kullanılır: "
 "dalıştaki yanal düzeltme, aynı altı tohumla, yalnız bu özellik açık ve kapalı olmak üzere iki kez koşulmuştur "
 "(Bölüm VI-H)."),
("h2", "Ölçütler ve referans çerçevesi"),
("p", "Tüm hatalar Gazebo’nun gerçek pozuna göre ölçülür. Dalışa ilişkin ölçümler doğrudan Gazebo’nun yerel "
 "ENU metrelerinde yapılır; harita izdüşümü kullanılmaz. Bunun nedeni ölçülmüş bir tuzaktır: uzak bir orijinde "
 "WGS84 elipsoidi ile küresel izdüşüm arasındaki fark yaklaşık %0,3’lük bir ölçek hatası üretir; 1000 m’de bu "
 "yaklaşık 3 m’dir ve ölçtüğümüz büyüklüklerle aynı mertebededir."),
("p", "Başlıca ölçütler şunlardır: ilk ve son LoRa raporunun yatay hatası, raporlanan σ95 ve kapsaması, keşif "
 "tespit oranı ve sahte tespit sayısı, dalış aracının kendi füzyon hatası, dalışın işarete gerçek yatay geçişi, "
 "PX4’ün bildirdiği durma mesafesi, gerçek dip irtifası, iki araç arası en küçük 3B ayrım, engel payları, iniş "
 "sapması ve toplam görev süresi."),
("h2", "Ölçüm tuzağı: tohumlanmayan gürültü"),
("p", "Gazebo’nun NavSat ve magnetometre gürültüsü deney tohumuyla tohumlanmaz. Aynı tohum, koşudan koşuya farklı "
 "bir GNSS biası ve farklı bir rapor hatası üretir. Bunun iki sonucu vardır. Birincisi, tek tohumlu önce/sonra "
 "karşılaştırmaları geçersizdir; tüm kıyaslar çok tohumlu medyanlar üzerinden yapılmalıdır. İkincisi, koşular bire "
 "bir tekrarlanabilir değildir; bu nedenle istatistikler betimleyicidir ve medyan ile [en küçük–en büyük] aralığı "
 "biçiminde verilir. Eşli alt deneyde ek olarak tam Mann–Whitney U testi [21] raporlanır, ancak n = 6 ile bu "
 "değerler yalnızca destekleyici kabul edilmelidir."),
("h2", "Uçuş öncesi yazılım doğrulaması"),
("p", "Uçuşlardan önce, benzetim gerektirmeyen birim ve bütünleşme testleri koşulmuştur (Tablo {T9}). Dalış "
 "ölçümü ve yanal düzeltme çalışmaları sırasında çember-dalış test takımı 26 doğrulamadan 49’a çıkarılmış, yanal "
 "düzeltme kapalıyken davranışın bire bir eskisiyle aynı kaldığı ayrıca doğrulanmıştır."),
("tbl", "T9"),

("h1", "Sonuçlar"),
("p", "Yirmi koşunun tamamında çarpma, devrilme ya da ayrım ihlali gözlenmemiştir. İdeal kolda bir koşu, gerçekçi "
 "kolda iki koşu 19 fazın tamamını bitirememiştir (Bölüm VI-J); bu koşuların dalış, tespit ve konum ölçütleri "
 "geçerlidir ve tablolarda yer alır (Tablo {T6} ve {T7}). Rapor ve tespit düzeyindeki ölçütlerde her iki kolda n = 10, dalış "
 "düzeyindeki ölçütlerde ideal kolda n = 9 kullanılmıştır; bunun nedeni ideal tohum 6’nın dalışının benzetici "
 "başarımından ötürü iptal edilmiş olmasıdır."),
("tbl", "T4"),
("h2", "Hedef konum doğruluğu"),
("p", "Son LoRa raporunun yatay hatası ideal kolda medyan 0,78 m [0,55–2,56], gerçekçi kolda 1,83 m [0,51–5,36] "
 "ölçülmüştür (Tablo {T4}); gerçekçi hata modeli medyan hatayı yaklaşık 2,3 kat büyütmekte, dağılımın üst ucunu ise iki katından "
 "fazla açmaktadır. Zincirin dört aşamasındaki hata dağılımı Şekil {f05_dogruluk}’tedir. İlk rapor ile son rapor arasındaki fark, çok kareli füzyonun kazancını gösterir: gerçekçi "
 "kolda hata 2,58 m’den 1,83 m’ye inerken ideal kolda 0,88 m’den 0,78 m’ye iner, çünkü ideal kolda zaten "
 "ortalanacak gürültü yoktur."),
("fig", "f05_dogruluk", "Zincirin dört aşamasında yatay hata. Her nokta bir koşudur; yatay çizgi medyandır. Dalış "
 "aracının kendi füzyonu ile gerçek yatay geçiş arasındaki fark, yanal düzeltmenin kapalı çevrim kazancını "
 "gösterir: gerçekçi kolda kendi kestirimi 1,39 m hatalıyken gerçek geçiş 0,14 m’dir.", 1),
("h2", "Belirsizlik kalibrasyonu"),
("p", "Raporlanan σ95’in anlamlı olması için hatanın bu yarıçap içinde kalması beklenir. Rapor başına bakıldığında "
 "kapsama ideal kolda %79,9 (2318/2902), gerçekçi kolda %79,7 (2237/2807) olarak ölçülmüştür (Şekil {f06_sigma95}); iki kol pratik "
 "olarak aynıdır, yani gerçekçi kolun daha büyük σ95 değerleri daha büyük hatasıyla orantılı biçimde büyümüştür. "
 "Koşu başına bakıldığında son rapor her iki kolda da 10 koşunun 8’inde σ95 içinde kalır (Şekil {f06_sigma95})."),
("fig", "f06_sigma95", "Son rapor hatasına karşı raporlanan σ95. Kesikli çizginin altındaki noktalarda belirsizlik "
 "tahmini tutarlıdır. İki kolda da ikişer koşu çizginin üstünde kalır; bunlar az gözlemli koşulardır.", 1),
("p", "Kapsamanın bozulduğu koşular rastgele değildir. Gerçekçi kolda σ95’i aşan iki koşu (tohum 4 ve 7) yalnız "
 "6 ve 12 gözlemle kilitlenmiştir; aynı kolda gözlem sayısı ile σ95 arasındaki ilinti −0,82, ideal kolda −0,98’dir. "
 "Az gözlem hem σ95’in filtre terimini büyütür hem de hatanın kendisinin daha büyük olmasıyla birlikte gider. Bu "
 "iki etkinin ortak nedeni bir sonraki alt bölümde ortaya çıkmaktadır."),
("h2", "Hata bütçesi"),
("p", "Kare başına hata vektörü, aracın gerçek pozu bilindiği için bileşenlerine ayrıştırılabilir (Tablo {T5}). Ayrıştırmada "
 "her kaynağın yer düzlemindeki kaymaya katkısı, geometriden türetilen duyarlılıklarla hesaplanır: yunuslama ve "
 "yatış hataları irtifa ile ölçeklenir ve bakış açısının kosinüs karesiyle büyür; sapma hatası hedefin uçak "
 "altındaki yanal açıklığı ile ölçeklenir; düşey konum hatası bu açıklığın irtifaya oranıyla, yatay konum hatası "
 "ise doğrudan aktarılır. Kamera ve tespit zincirinin katkısı, gerçek pozla hesaplanan ışın–zemin kesişiminin "
 "artık hatasıdır."),
("tbl", "T5"),
("fig", "f07_butce", "Hata bütçesi: kare başına yatay konum hatasına kaynakların RMS katkısı (ideal n = 254, "
 "gerçekçi n = 214 tespit karesi).", 1),
("p", "Gerçekçi kolda en büyük katkı (Şekil {f07_butce}) 1,72 m ile sapma (yaw) kestirim hatasından, ikinci büyük katkı 1,23 m ile "
 "kamera ve tespit zincirinden gelir; yunuslama 1,26 m, yatış 1,10 m, düşey konum 0,59 m katkı yapar. Yatay konum "
 "hatasının katkısı yalnızca 0,07 m’dir; bu, kalkış noktası düzeltmesinin işe yaradığını gösterir. İdeal kolda "
 "kamera zinciri pratik olarak hatasızdır (0,07 m) ve toplam hata tutum kestiriminden gelir: yunuslama 1,10 m, "
 "sapma 0,68 m, yatış 0,57 m. İdeal koldaki 0,45 m’lik yatay konum katkısı neredeyse tamamen tek bir koşudan "
 "(tohum 5, medyan 1,54 m) kaynaklanır; ideal kolda kalkış noktası düzeltmesi açık olmadığından bu koşuda EKF "
 "orijini kayık kurulmuştur."),
("p", "Önemli bulgu şudur: ideal benzetimde bile hedef konum hatası sıfır değildir ve neredeyse tamamen durum "
 "kestiricinin tutum hatasından gelir. Kusursuz sensörlerle de EKF’nin tutum kestirimi anlık olarak doğru değildir; "
 "bu, kamera zincirini iyileştirmenin tek başına yeterli olmadığı anlamına gelir."),
("fig", "f09_model", "Ölçülen uzunlamasına hatanın, yalnızca tutum hatalarından kurulan geometrik modelle "
 "karşılaştırılması. Her nokta bir tespit karesidir.", 1),
("p", "Bu ayrıştırmanın doğruluğu bağımsız olarak sınanmıştır. Ölçülen kare başı hata vektörü (Şekil {f09_model}), yalnız tutum ve "
 "konum hatalarından kurulan geometrik modele regresyonla uydurulduğunda katsayılar birime yakın çıkar ve "
 "açıklanan varyans ideal kolda R² = 0,998 (uzunlamasına) ve 0,985 (yanal), gerçekçi kolda 0,889 ve 0,939’dur; "
 "artık standart sapması gerçekçi kolda 0,22 ve 0,14 m’dir. Gerçekçi koldaki artık, kamera zincirinin modele dahil "
 "edilmeyen katkısıyla tutarlıdır."),
("h2", "Hatanın koşu düzeyindeki açıklaması"),
("p", "Koşular arasındaki farkı tek bir büyüklük açıklar: sapma hatası ile hedefin yanal açıklığının çarpımı. Bu "
 "çarpım ile son rapor hatası arasındaki ilinti gerçekçi kolda 0,88’dir. Mekanizma şöyle işler: işaret tarama "
 "şeridinin kenarına denk geldiğinde uçağın altındaki yanal açıklık büyür, bu da sapma hatasının kaldıracını "
 "artırır; aynı zamanda işaret kadrajda daha az kare kalır, dolayısıyla füzyona giren gözlem sayısı azalır. "
 "Gözlem sayısı ile yanal açıklık arasındaki ilinti −0,73’tür. Gerçekçi tohum 4 ve 7 tam olarak bu durumdadır: "
 "yanal açıklık 55 ve 47 m, sapma hatası −4,5° ve −4,7°, gözlem sayısı 6 ve 12, hata 5,25 ve 5,36 m. Buna karşılık "
 "tohum 5’te yanal açıklık 43 m olmasına rağmen sapma hatası yalnız +0,8° olduğu için hata 0,87 m’de kalmıştır; "
 "yani belirleyici olan açıklık değil, açıklık ile sapma hatasının çarpımıdır."),
("h2", "Kalkış sonrası sapma geçicisi"),
("fig", "f08_yaw", "Keşif aracının sapma (yaw) kestirim hatası. İnce eğriler koşuları, siyah noktalar o koşunun "
 "tespit karelerindeki medyanı gösterir. Kalkıştan sonraki ilk iki dakikada her iki kolda da bir geçici görülür; "
 "erken tespit yapan koşular bu pencereye düşer.", 2),
("p", "Sapma hatasının zaman seyri incelendiğinde, kalkıştan sonraki 30–60 s aralığında her iki kolda da −2° ile "
 "−7,6° arasında değişen bir geçici bulunur (Şekil {f08_yaw}). Bu geçici ideal kolda da vardır; dolayısıyla eklenen sensör "
 "gürültüsünün değil, EKF’nin başlık yakınsamasının bir özelliğidir. Geçici tipik olarak 120 s içinde sönümlenir. "
 "Gerçekçi kolda sönümlenmeden sonra kalan artık, ideal kola göre daha büyüktür ve bazı koşularda −4° "
 "mertebesinde kalıcıdır; bu artığın kaynağı belirsizdir. Daha önce yapılan bir tanılama çalışmasında, EKF’nin "
 "manyetometre gövde biası tahminlerinin sapmayı açıklayacak değere yakınsamadığı ve en büyük kalıcı sapmaların en "
 "küçük bias tahminleriyle birlikte geldiği gösterilerek sert demir artığı hipotezi dışlanmıştır."),
("p", "Bunun görev açısından sonucu doğrudandır: erken tespit yapan koşular geçicinin kuyruğuna denk gelir. "
 "Gerçekçi kolda tespit zamanı 114–120 s olan dört koşunun sapma hatası −3,6° ile −4,7° arasındayken, tespiti "
 "180 s’den sonra olan koşularda bu değer 0,4–1,6°’dir."),
("h2", "Tespit başarımı"),
("fig", "f10_tespit", "Tohum başına, işaretin kadrajda bulunduğu karelerde tespit oranı. Sahte tespit hiçbir "
 "koşuda görülmemiştir.", 1),
("p", "İşaretin kadrajda bulunduğu karelerde tespit oranı (Şekil {f10_tespit}) ideal kolda %95,5 (255/267), gerçekçi kolda %93,0 "
 "(214/230) ölçülmüştür. Sahte tespit her iki kolda da sıfırdır; keşif kamerasında toplam 61 810 kare "
 "değerlendirilmiş, bunların hiçbirinde beklenmeyen bir işaret bildirilmemiştir. Dalış kamerasında da sahte tespit "
 "yoktur. Kaçırılan karelerin önemli bölümü tek bir koşuda toplanır: gerçekçi tohum 2’de oran %63,2’dir (24/38); "
 "kalan dokuz koşunun yedisi %100’dür. Bu başarım, gürültülü karelere uyarlanmış dedektör ön ayarıyla elde "
 "edilmiştir; ayarın benzetim kameralarıyla yapıldığı ve gerçek kamerada yeniden ayarlanması gerekeceği Bölüm "
 "VIII’de kaydedilmiştir."),
("h2", "Dalış: durma ölçütü ve ölçüm"),
("fig", "f04_dalis", "Dalış profilleri. Üstte irtifa, altta hat eksenine göre yanal sapma; yatay eksen dalış hattı "
 "boyunca konumdur ve sıfır gerçek işaret konumudur. Kesikli yarım daire 20 m’lik durma ölçütünü, noktalı çizgi "
 "8 m’lik irtifa tabanını gösterir.", 1),
("p", "Dalış profilleri Şekil {f04_dalis}’te verilmiştir. PX4’ün kendi kestirimiyle ölçülen durma mesafesi her iki kolda da ölçüte sıkı biçimde uyar: ideal kolda "
 "19,75–19,96 m, gerçekçi kolda 19,75–19,99 m. Gerçek pozla yeniden hesaplandığında aynı an için ideal kolda "
 "medyan 20,05 m [19,33–21,18], gerçekçi kolda 20,66 m [19,40–24,00] bulunur. Aradaki fark bir denetim hatası "
 "değildir; iki terimden oluşur. Birincisi ölçüt tanımının yan etkisidir: ölçüt, hedefi aracın EKF orijininin "
 "irtifasında varsayar, oysa gerçekte hem aracın düşey konum hatası hem de orijinin işaret üstündeki yüksekliği "
 "sıfırdan farklıdır ve bunların artığı işaretle değişir. İkincisi, uçak kestirilen hedefe nişan aldığı için hedef "
 "kestirim hatasının geliş hattı boyunca bileşenidir. Gerçekçi koldaki 24,00 m’lik uç değer, en büyük rapor "
 "hatasına sahip tohum 4’e aittir ve bu açıklamayla tutarlıdır."),
("p", "Dalışın dip irtifası ideal kolda 13,38–14,21 m, gerçekçi kolda 9,95–11,59 m’dir; her iki kol da 8 m’lik "
 "tabanın üstünde kalmıştır. Gerçekçi koldaki dalış biraz daha diktir (7,2–7,9°, ideal kolda 6,7–6,8°) ve yaklaşık "
 "2,5 m daha aşağıda diplenir. Bu farkın nedeni ayrıştırılmamıştır."),
("h2", "Dalış ıskalaması ve yanal düzeltme"),
("p", "Dalışın işarete gerçek yatay geçişi, görevin son doğruluk ölçütüdür. Önceki bir çalışma turunda bu "
 "büyüklüğün gerçekçi modda 2,56 m’ye çıktığı ve hatanın neredeyse tamamen dalış eksenine dik olduğu "
 "ölçülmüştü. Kök neden iki adımda saptanmıştır. Birincisi, dalış aracının kendi kamera okumalarının hedefi "
 "değiştirmediğidir: okumalar dalış kilidinden sonra geldiği için tasarım gereği hattı etkileyememektedir. "
 "İkincisi, hedefin enlem ve boylamının dalış aracının ham EKF orijini üzerinden yerel çerçeveye çevrilmesidir; "
 "orijin ilk GNSS konumundan kurulduğu için orijindeki bias doğrudan hedefe geçer."),
("p", "Buradan sade bir model çıkar: gerçek ıskalama, keşif raporunun hatası ile dalış aracının orijin biası "
 "arasındaki farktır. İki bağımsız hata toplandığından, yalnız orijin biasını gidermek ıskalamayı yaklaşık "
 "%10–15 azaltır; baskın terim keşif raporunun hatasıdır ve o bu işin kapsamı dışındadır. Kapsam içindeki tek "
 "yol, dalışın son fazında aracın kendi burun kamerasıyla hattı yanal kaydırmasıdır: bu kestirim aracın kendi "
 "pozundan türediği için ortak GNSS biası kapalı çevrimde sönmekte, ıskalama aracın kendi algılama hatasına "
 "inmektedir."),
("p", "Düzeltme, yalnız yanal bileşene, bir kalite kapısından (içerik doğrulaması, en az beş gözlem ve ortak "
 "biası içermeyen filtre belirsizliğinin 3,0 m’nin altında olması) geçen okumalarla, ±5 m sınırında kırpılarak ve "
 "kaydırılmış yolun engel ile ayrım denetiminden yeniden geçirilmesiyle uygulanır; durma kararına yaklaşıldığında "
 "kayma dondurulur. Kalite kapısında raporlanan σ95 yerine yalnız filtre teriminin kullanılması zorunludur, çünkü "
 "σ95 kapalı çevrimde zaten sönen ortak biası içerir ve kalite ölçütü olarak yanıltıcıdır."),
("fig", "f11_kapali_acik", "Dalışın işarete gerçek yatay geçişi. Soldaki iki küme aynı altı tohumla eşli olarak "
 "koşulmuştur; sağdaki ana kümenin onar tohumudur. Kalın çizgi medyandır.", 1),
("p", "Eşli ölçüm Şekil {f11_kapali_acik}’te özetlenmiştir. Eşli deneyde (altı tohum, gerçekçi mod, yalnız bu özellik değişken; Tablo {T8}) medyan gerçek yatay geçiş 1,59 m’den "
 "[0,33–3,63] 0,40 m’ye [0,08–1,28] inmiştir; tam Mann–Whitney U testi p = 0,026 verir. Düzeltme kapalıyken altı "
 "koşunun beşi 1,0 m hedefini aşarken, açıkken altı koşunun altısı da 1,28 m’nin, beşi 0,76 m’nin altındadır. Ana "
 "kümede (onar tohum, özellik açık) medyan 0,14 m’dir [0,03–2,44]."),
("fig", "f12_kopma", "Dalışın yanal ıskalamasının, keşif raporunun yanal hatasına bağımlılığı. Düzeltme kapalıyken "
 "noktalar eşitlik doğrusu üzerindedir; açıkken bağımlılık kopar.", 1),
("p", "Medyandaki düşüşten daha güçlü olan kanıt, mekanizmanın kendisidir. Düzeltme kapalıyken ıskalama, o "
 "koşunun rapor hatasını birebir izler: eğim 1,01, ilinti 0,99. Düzeltme açıkken bu bağımlılık kopar: eğim 0,34, "
 "ilinti 0,72. Bu (Şekil {f12_kopma}), ıskalamanın artık keşif zincirinin hatasıyla değil, dalış aracının kendi algılama hatasıyla "
 "sınırlandığı anlamına gelir. Nitekim kalan medyan (~0,40 m), daha önce kare başına ölçülen PnP doğruluğuyla "
 "(0,46–0,68 m) tutarlıdır: kamera, kendi hatasının altına inemez."),
("fig", "f13_ilk_kabul", "Dalışın gerçek yatay geçişi ile ilk kabul edilen kamera okumasının uzaklığı. Geç kabul "
 "edilen okumalar düzeltmeye daha az zaman bırakır.", 1),
("p", "Düzeltmenin başarısız kaldığı tek koşu, gerçekçi tohum 4’tür (Şekil {f13_ilk_kabul}): 2,44 m ıskalamayla ana kümenin en kötü "
 "değeridir. Nedeni veriden okunabilir: bu koşuda kamera okumaları 44,4 m’de başlamış ancak kalite kapısını "
 "geçen bir okuma hiç oluşmamış, dolayısıyla hiçbir kayma uygulanmamıştır. Dokuz okumanın tamamı, kapının gerektirdiği "
 "beş gözleme ulaşmadan ya da ulaştıktan hemen sonra dondurma bölgesine girmiştir. Bu, kapının muhafazakâr "
 "ayarlandığını ve az okuma alan koşularda devreye girmediğini gösterir; aynı koşunun keşif raporu da 5,25 m ile "
 "kümenin en hatalısıdır, yani zincirin iki ucu aynı anda zayıflamaktadır."),
("h2", "Güvenlik"),
("fig", "f14_guvenlik", "Güvenlik payları. (a) İki araç arasındaki en küçük eşzamanlı 3B ayrım. (b) Keşif aracının "
 "en yakın engele uzaklığı. Kesikli çizgi 40 m’lik kuralı gösterir.", 2),
("p", "İki araç arasındaki en küçük eşzamanlı 3B ayrım (Şekil {f14_guvenlik}) ideal kolda 122–260 m, gerçekçi kolda 132–275 m’dir; 40 "
 "m’lik kuralın en az üç katı pay vardır. Keşif aracının en yakın engele uzaklığı ideal kolda 68,1–70,2 m, "
 "gerçekçi kolda 60,3–70,3 m’dir. Bu paylar, kalkış bekleme çemberinin taşınmasının sonucudur; önceki bir turda "
 "aynı ölçüt 5,5–17,2 m aralığındaydı."),
("p", "İniş tarafı gerçekçi kolda belirgin biçimde kötüdür: keşif inişinin kalkış noktasına sapması medyan 9,5 "
 "m’den 38,6 m’ye çıkar. Bunun bir bölümü rüzgârdandır; ancak Bölüm VIII’de açıklandığı gibi benzetimdeki hava "
 "hızı sensörü rüzgârı yansıtmadığı için rüzgâra duyarlı iniş mantığı fiilen devre dışıdır ve bu sayı rüzgâr "
 "düzeltmesinin yokluğunda ölçülmüştür."),
("h2", "Tamamlanamayan koşular"),
("p", "Üç koşu 19 fazı bitirememiştir ve üçü de şeffaflık için raporlanır. İdeal tohum 6’da, dalış girişinde "
 "benzetimin gerçek zaman çarpanı beş saniyelik pencerede 0,439’a düşmüş ve 0,5 eşiğinin altına indiği için düğüm "
 "dalışı güvenlik gereği iptal etmiştir; uçak o anda hedeften 172 m uzakta ve yalnız 0,5 m alçalmıştı. Bu, dalış "
 "mantığının değil, yazılım işlemeli görüntüleme kullanan benzetim makinesinin bir kısıtıdır. Gerçekçi tohum "
 "5’te benzer bir düşüş (0,465) dönüş fazında yaşanmış ve araç Hold’a alınmıştır. Gerçekçi tohum 1’de ise PX4’ün "
 "sabit kanat yer algılayıcısı, gövde üstü inişten sonra iniş ve kalkış durumları arasında salınmış, bu da iniş "
 "fazının tamamlanmasını engellemiştir. Dolayısıyla üç başarısızlıktan ikisi benzetim başarımından, biri yer "
 "algılama mantığından kaynaklanır; hiçbiri görev zincirinin algılama ya da rehberlik mantığından değildir."),
("tbl", "T6"),
("tbl", "T7"),
("tbl", "T8"),

("h1", "Tartışma"),
("p", "İdeal benzetimdeki 0,78 m’lik hedef doğruluğu gerçek uçuş için iyimserdir. Gerçekçi modeldeki 1,83 m daha "
 "makul bir beklentidir, ancak modelin parametreleri varsayım olduğu için bu sayı da bir tahmindir. Çalışmanın "
 "asıl çıktısı tek bir sayı değil, hatanın nereden geldiğinin ölçülmüş olmasıdır."),
("p", "Hata bütçesi, iyileştirme çabasının nereye yöneleceğini belirler. Kalkış noktası düzeltmesi yatay konum "
 "katkısını 0,07 m’ye indirmiştir; bu kalem fiilen kapanmıştır. Geriye kalan baskın terimler tutum kestirimidir: "
 "gerçekçi kolda sapma 1,72 m, yunuslama 1,26 m, yatış 1,10 m. Bunların hiçbiri kamera ya da dedektör "
 "iyileştirmesiyle küçülmez. Üstelik ideal kolda bile toplam hatanın neredeyse tamamı tutumdan gelmektedir; yani "
 "kusursuz bir sensör paketi bile bu zinciri 1 m’nin altına indirmeye tek başına yetmez. Pratik çıkarım, "
 "tespit anında aracın mümkün olduğunca düz ve kararlı uçuyor olmasını sağlamak ya da gözlemleri tutum "
 "kalitesine göre ağırlıklandırmaktır."),
("p", "Belirsizlik kalibrasyonu iki kolda da benzer olmakla birlikte az gözlemli koşularda bozulmaktadır. Burada "
 "iki etki birleşir: işaret şeridin kenarında görüldüğünde hem gözlem sayısı azalır hem de sapma hatasının "
 "kaldıracı büyür. Bu, görev planlaması için somut bir öneri doğurur: kilitleme kararında gözlem sayısı bir kalite "
 "kapısı olarak kullanılmalı, az gözlemli bir rapor ya ikinci bir geçişle desteklenmeli ya da daha büyük bir "
 "belirsizlikle işaretlenmelidir. Mevcut dalış yanal düzeltmesi zaten böyle bir kapı taşımaktadır; aynı mantığın "
 "keşif tarafına da taşınması doğal bir sonraki adımdır."),
("p", "Dalış ıskalaması, bu çalışmanın en nettir sonucudur, çünkü tek değişkenli eşli bir deneyle sınanmıştır. "
 "Önemli olan medyandaki düşüşten çok, ıskalamanın keşif raporunun hatasından kopmasıdır: tohumlanmayan gürültü "
 "nedeniyle medyanlar zaten oynaktır, oysa eğimin 1,01’den 0,34’e düşmesi mekanizmanın kendisini gösterir. Bu, "
 "işbirlikçi görevler için genel bir ilkeye işaret eder: ortak hata kaynağı barındıran bir bilgi zincirinin son "
 "halkası, mümkünse kendi gözüyle kapatılmalıdır."),
("p", "Son olarak, benzetimin kendi kusurlarının da sonuç olduğunu vurgulamak gerekir. Hava hızı sensörünün "
 "rüzgârı yansıtmaması, rüzgâra duyarlı iniş mantığının benzetimde hiç sınanamamasına yol açmıştır; bu, kod "
 "yazılıp doğrulandığı sanılan bir özelliğin aslında doğrulanmamış olması demektir. Benzer biçimde, tohumlanmayan "
 "sensör gürültüsü çalışmanın istatistiksel tasarımını baştan belirlemiştir. Bu tür kısıtların raporlanmaması, "
 "benzetim tabanlı doğrulama çalışmalarının güvenilirliğini sessizce aşındırır."),

("h1", "Sınırlılıklar"),
("p", "Aşağıdaki maddeler, sonuçların geçerlilik sınırlarını tanımlar ve bu çalışmanın zorunlu bir parçasıdır."),
("liste", [
 "Hata modeli parametrelerinin tamamı varsayımdır; fıçı distorsiyonu, boresight, GNSS biası ve gezinmesi, "
 "magnetometre sert demiri ve rüzgâr gerçek donanımda ölçülmemiştir.",
 "Boresight ve dedektör ayarı benzetim kamerasıyla yapılmıştır; gerçek yer kamerasında optik, montaj ve "
 "aydınlatma farklı olacağından bu ayarların yeniden yapılması gerekir.",
 "Dalış aracının kalkış noktası benzetimde tam olarak bilinmektedir; gerçekte bu noktanın kendi ölçüm hatası "
 "(RTK ya da jeodezik nokta) doğrudan hedefe eklenir ve yanal düzeltmenin kazancını kısar.",
 "Gazebo’nun hava hızı sensörü rüzgârı yansıtmaz; PX4’ün rüzgâr kestirimi bu nedenle sıfıra yakındır ve rüzgâra "
 "duyarlı keşif inişi benzetimde doğrulanamamıştır.",
 "Sensör gürültüsü deney tohumuyla tohumlanmadığından koşular bire bir tekrarlanamaz; n = 10 ile istatistikler "
 "betimleyicidir ve çıkarımsal testler yalnız eşli alt deneyde, destekleyici olarak kullanılmıştır.",
 "Keşif aracının aerodinamik katsayıları tahmindir; kuyruk kordu, aileron boyutu, ağırlık merkezi ve itki eğrisi "
 "doğrulanmamıştır.",
 "PX4’ün sabit kanat yer algılayıcısı gövde üstü inişten sonra kararsız davranmakta ve bazı koşularda iniş fazını "
 "tamamlanamaz kılmaktadır; bu, görev tamamlanma oranını düşürür.",
 "Kalkış sonrası sapma geçicisinin sönümlenmesinden sonra bazı koşularda kalan −4° mertebesindeki artığın kaynağı "
 "açıklanamamıştır.",
 "LoRa bağı istatistiksel bir modeldir; menzil, girişim, anten yön diyagramı ve gerçek paket davranışı yoktur.",
 "Rüzgâr tek ve sabit bir değerdir (doğudan 4 m/s); değişken rüzgâr, kesme ve türbülans denenmemiştir.",
 "İdeal ve gerçekçi kollar yazılım olarak bire bir aynı yapılandırmada değildir (Bölüm V-A); kollar arası fark "
 "yalnız sensör hatasına atfedilemez.",
 "Benzetime özgü güvenlik gevşetmeleri (hava hızı denetimlerinin kapatılması, veri bağı kaybı eyleminin "
 "devre dışı bırakılması gibi) yalnız benzetimde geçerlidir ve gerçek araca taşınmayacaktır.",
 "Gerçek donanım ölçümü yoktur: boresight, kalkış noktası, yer kamerası dedektör başarımı ve pitot düzeltmesi "
 "ölçülmemiştir.",
]),

("h1", "Sonuç ve Gelecek Çalışma"),
("p", "İki sabit kanatlı İHA ile yürütülen 19 fazlı bir keşif–dalış görevi, ideal ve gerçekçi sensör koşullarında "
 "onar tohumla uçtan uca doğrulanmıştır. Gerçekçi hata modeli, hedef konum hatasının medyanını 0,78 m’den 1,83 "
 "m’ye çıkarmakta; ancak bu kötüleşmenin kaynağı kare düzeyinde ayrıştırılabilmektedir. Baskın terim tutum "
 "kestirimidir ve ideal benzetimde bile toplam hatanın neredeyse tamamını oluşturur; kalkış noktası düzeltmesiyle "
 "yatay konum katkısı 0,07 m’ye indirilmiştir. Ölçülen hata vektörleri, yalnız tutum hatalarından kurulan "
 "geometrik modelle R² = 0,89–0,94 uyum göstermektedir."),
("p", "Dalışın işarete gerçek yatay geçişi, son fazda aracın kendi kamerasıyla hattı yanal kaydırmasıyla eşli "
 "ölçümde 1,59 m’den 0,40 m’ye indirilmiş ve 1,0 m hedefi karşılanmıştır; daha önemlisi, ıskalama keşif raporunun "
 "hatasından kopmuştur. Tespit oranı %93’ün üzerinde ve sahte tespit sıfırdır; güvenlik payları her koşuda "
 "korunmuştur."),
("p", "Öncelikli sonraki adımlar şunlardır: (i) hava hızı sensörünün düzeltilmesi ya da rüzgârın elle verilmesiyle "
 "rüzgârlı inişin doğrulanması; (ii) PX4 yer algılayıcısının gövde üstü inişteki salınımının giderilmesi; (iii) "
 "keşif tarafında kilitleme kararına gözlem sayısı kapısı eklenmesi ve gözlemlerin tutum kalitesine göre "
 "ağırlıklandırılması; (iv) kalan sapma artığının kaynağının bulunması; (v) gerçek donanımda boresight, kalkış "
 "noktası, yer kamerası dedektörü ve pitot ölçümlerinin yapılarak hata modelinin varsayım olmaktan çıkarılması."),
]

KAYNAKLAR = [
'D. B. Barber, J. D. Redding, T. W. McLain, R. W. Beard ve C. N. Taylor, “Vision-based target geo-location using a '
'fixed-wing miniature air vehicle,” <i>Journal of Intelligent and Robotic Systems</i>, c. 47, s. 4, ss. 361–382, 2006, '
'doi: 10.1007/s10846-006-9088-7.',
'J. D. Redding, T. W. McLain, R. W. Beard ve C. N. Taylor, “Vision-based target localization from a fixed-wing '
'miniature air vehicle,” <i>2006 American Control Conference</i>, 2006, doi: 10.1109/ACC.2006.1657153.',
'M. Quigley, M. A. Goodrich, S. Griffiths, A. Eldredge ve R. W. Beard, “Target acquisition, localization, and '
'surveillance using a fixed-wing mini-UAV and gimbaled camera,” <i>Proc. IEEE Int. Conf. Robotics and Automation '
'(ICRA)</i>, 2005, ss. 2600–2605, doi: 10.1109/ROBOT.2005.1570505.',
'M. E. Campbell ve W. W. Whitacre, “Cooperative tracking using vision measurements on SeaScan UAVs,” <i>IEEE '
'Transactions on Control Systems Technology</i>, c. 15, s. 4, ss. 613–626, 2007, doi: 10.1109/TCST.2007.899177.',
'S. Garrido-Jurado, R. Muñoz-Salinas, F. J. Madrid-Cuevas ve M. J. Marín-Jiménez, “Automatic generation and '
'detection of highly reliable fiducial markers under occlusion,” <i>Pattern Recognition</i>, c. 47, s. 6, '
'ss. 2280–2292, 2014, doi: 10.1016/j.patcog.2014.01.005.',
'E. Olson, “AprilTag: A robust and flexible visual fiducial system,” <i>Proc. IEEE Int. Conf. Robotics and '
'Automation (ICRA)</i>, 2011, ss. 3400–3407, doi: 10.1109/ICRA.2011.5979561.',
'T. Collins ve A. Bartoli, “Infinitesimal plane-based pose estimation,” <i>International Journal of Computer '
'Vision</i>, c. 109, s. 3, ss. 252–286, 2014, doi: 10.1007/s11263-014-0725-5.',
'Z. Zhang, “A flexible new technique for camera calibration,” <i>IEEE Transactions on Pattern Analysis and Machine '
'Intelligence</i>, c. 22, s. 11, ss. 1330–1334, 2000, doi: 10.1109/34.888718.',
'L. Meier, D. Honegger ve M. Pollefeys, “PX4: A node-based multithreaded open source robotics framework for deeply '
'embedded platforms,” <i>Proc. IEEE Int. Conf. Robotics and Automation (ICRA)</i>, 2015, ss. 6235–6240, '
'doi: 10.1109/ICRA.2015.7140074.',
'N. Koenig ve A. Howard, “Design and use paradigms for Gazebo, an open-source multi-robot simulator,” <i>Proc. '
'IEEE/RSJ Int. Conf. Intelligent Robots and Systems (IROS)</i>, c. 3, 2004, ss. 2149–2154, '
'doi: 10.1109/IROS.2004.1389727.',
'S. Macenski, T. Foote, B. Gerkey, C. Lalancette ve W. Woodall, “Robot Operating System 2: Design, architecture, '
'and uses in the wild,” <i>Science Robotics</i>, c. 7, s. 66, 2022, doi: 10.1126/scirobotics.abm6074.',
'F. Furrer, M. Burri, M. Achtelik ve R. Siegwart, “RotorS—A modular Gazebo MAV simulator framework,” <i>Studies in '
'Computational Intelligence</i>, 2016, ss. 595–625, doi: 10.1007/978-3-319-26054-9_23.',
'N. Jakobi, P. Husbands ve I. Harvey, “Noise and the reality gap: The use of simulation in evolutionary robotics,” '
'<i>Lecture Notes in Computer Science</i>, 1995, ss. 704–720, doi: 10.1007/3-540-59496-5_337.',
'S. Höfer <i>ve ark.</i>, “Sim2Real in robotics and automation: Applications and challenges,” <i>IEEE Transactions '
'on Automation Science and Engineering</i>, c. 18, s. 2, ss. 398–400, 2021, doi: 10.1109/TASE.2021.3064065.',
'R. W. Beard ve T. W. McLain, <i>Small Unmanned Aircraft: Theory and Practice</i>. Princeton, NJ: Princeton '
'University Press, 2012, doi: 10.1515/9781400840601.',
'A. A. Lambregts, “Vertical flight path and speed control autopilot design using total energy principles,” '
'<i>AIAA Guidance and Control Conference</i>, 1983, doi: 10.2514/6.1983-2239.',
'T. Stastny ve R. Siegwart, “On flying backwards: Preventing run-away of small, low-speed, fixed-wing UAVs in '
'strong winds,” <i>Proc. IEEE/RSJ Int. Conf. Intelligent Robots and Systems (IROS)</i>, 2019, ss. 5198–5205, '
'doi: 10.1109/IROS40897.2019.8968573.',
'A. Augustin, J. Yi, T. Clausen ve W. Townsley, “A study of LoRa: Long range ve low power networks for the '
'Internet of Things,” <i>Sensors</i>, c. 16, s. 9, 1466, 2016, doi: 10.3390/s16091466.',
'T. Cabreira, L. Brisolara ve P. R. Ferreira Jr., “Survey on coverage path planning with unmanned aerial '
'vehicles,” <i>Drones</i>, c. 3, s. 1, 4, 2019, doi: 10.3390/drones3010004.',
'R. E. Kalman, “A new approach to linear filtering and prediction problems,” <i>Journal of Basic Engineering</i>, '
'c. 82, s. 1, ss. 35–45, 1960, doi: 10.1115/1.3662552.',
'H. B. Mann ve D. R. Whitney, “On a test of whether one of two random variables is stochastically larger than the '
'other,” <i>The Annals of Mathematical Statistics</i>, c. 18, s. 1, ss. 50–60, 1947, doi: 10.1214/aoms/1177730491.',
'F. S. Cavalheiro ve B. J. Guerreiro, “Fixed-wing UAV simulation in PX4 and Gazebo: An AVL-based approach,” '
'<i>2025 9th Int. Young Engineers Forum on Electrical and Computer Engineering (YEF-ECE)</i>, 2025, ss. 80–85, '
'doi: 10.1109/YEF-ECE66503.2025.11117433.',
]
