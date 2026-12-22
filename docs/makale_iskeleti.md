# Makale / Rapor İskeleti (taslak, 2026-12-21)

Çalışma başlığı (öneri): **İşbirlikçi Sabit Kanat İHA'larla Keşif–Dalış Görevinin Gerçekçi Hata Modeliyle Simülasyon Doğrulaması: Gazebo + PX4 SITL**

> Kural: Yalnızca koşulmuş ve kayıtlı sonuçlar yazılır. `[TODO]` = veri/karar eksik. Sayılar `test/iyilestirme_2026-12-16/rapor/` ve `test/gorev_tam_*` kaynaklarındandır; makaleye girmeden önce kaynak dosyadan yeniden doğrulanmalı.

## Özet (150–200 sözcük)
- Problem: iki İHA'lı (keşif Tulpar + dalış İHA'sı) görev zincirinin sim'de doğrulanması; ideal simin gerçek uçuş için iyimserliği.
- Yöntem: `GERCEKCI=0/1` hata modeli, 6 tohum, 19 fazlı görev çizelgesi.
- Ana bulgular: ideal ~0,5 m → gerçekçi ~2–2,5 m hedef hatası; σ95 tutarlı (%99,9 kapsama); tespit %76 → %94; dalış geçişi iyileşmedi.
- Sınırlar: hata parametreleri varsayım, n = 6, gerçek donanım doğrulaması yok.

## 1. Giriş
- TEKNOFEST bağlamı, sim-önce yaklaşımının gerekçesi `[TODO: yarışma şartname atfı]`
- Katkılar (yalnızca kanıtlananlar): (1) uçtan uca 19 fazlı görev zinciri, (2) parametrik gerçekçi hata modeli, (3) σ95 belirsizlik tutarlılığı, (4) sim sınırlarının açık listesi (rüzgâr/pitot).
- İlgili çalışmalar `[TODO: literatür — sabit kanat QR/ArUco tespit, çoklu İHA görev, PX4 SITL doğrulama]`

## 2. Sistem mimarisi
- Yığın: Ubuntu 24.04, ROS 2 Jazzy, Gazebo Harmonic (gz 8.15), PX4 v1.17.0 SITL, MicroXRCE-DDS (kaynak: `docs/kurulum_ubuntu2404_jazzy.md`)
- Araçlar: uav0 = Tulpar (pusher, twin-boom, ters-V, 170 cm kanat; aero katsayıları **tahmin**), uav1 = advanced_plane (dalış İHA'sı)
- Algılama: aşağı bakan kamera, ArUco/QR dedektörü, ray-cast ile yer konumu, füzyon ve σ95
- Haberleşme: LoRa 868 MHz röle, duty %1
- Görev çizelgesi: 19 faz (Tablo 6, `rapor/tablolar.md`)
- **Şekil önerisi:** mimari blok diyagramı `[TODO: çiz]`, `sekil1_yorungeler.png`, `sekil2_zaman_cizelgesi.png`

## 3. Hata modeli ve deney tasarımı
- Kaynak tablosu: fıçı distorsiyonu (k1 −0,15, k2 0,06), boresight 0,5°/0,5°/0,3°, bulanıklık/gürültü, GNSS bias + gezinme, magnetometre sert demir, 4 m/s doğu rüzgârı (`rapor.md` §1)
- **Tüm değerlerin varsayım olduğu açıkça belirtilir.**
- Koşullar: ideal (`GERCEKCI=0`), eski gerçekçi, iyileştirilmiş gerçekçi (`IYILESTIRME=1`); tohum 1–6, başsız, RTF ≈ 0,85
- İyileştirmeler tablosu (Hold merkezi (0,300), boresight 0,845/0,396/0, `home_ref`, dedektör ön ayarı `gercekci`, tarama dönüş payı 60 m)
- Ölçütler: son rapor hatası, σ95 kapsaması, tespit oranı, dalış geçişi, dip irtifa, engel payı, ayrım

## 4. Sonuçlar
- 4.1 İdeal vs gerçekçi (Tablo: `gorev_tam_gercekci_2026-12-15/rapor`)
- 4.2 Eski vs iyileştirilmiş gerçekçi (Tablo K1; Şekil K1, K3)
- 4.3 Hata kaynakları ayrıştırması (Tablo K2, Şekil K2): gerçek pozla 1,12 m vs PX4 pozuyla 2,39 m
- 4.4 Tespit (sekil7): %76,2 → %93,8, sahte tespit 0 (`tespit/sonuc.md`)
- 4.5 Güvenlik: engel payı 5,5–17,2 → 64,7–70,8 m (Şekil K4)
- 4.6 Dalış geçişi: medyan 1,21 → 2,56 m; yanal/boyuna ayrıştırması (sekil6)
- 4.7 Başarısız koşu: t3 `kalkis_basarisiz`, neden ve düzeltme (şeffaflık için kısa yazılır)

## 5. Tartışma
- İdeal sim iyimserdi; gerçekçi mod hatayı ~4 kat artırdı ama σ95 tutarlı.
- `home_ref` etkisi: PX4 yatay hata 1,03 → 0,06 m (ulog biası ile 5 cm örtüşme).
- Toplam hata düşmedi: PX4 konumu düzeldi ama pitch (0,20 → 0,61°) ve yaw (1,0 → 1,8°) hataları arttı; **neden bilinmiyor**.
- Dalış geçişinin kötüleşmesi: hata yönü eksene dik; eski iyi sonuçlar kısmen şanslı yön. n küçük, **tahmin**.
- Yaw'ın kalkış sonrası geçici sapması: EKF yaw yakınsaması/sert demir **hipotezi**, doğrulanmadı.

## 6. Sınırlılıklar (zorunlu bölüm)
1. Hata modeli parametreleri varsayım; gerçek donanımda ölçülmedi.
2. Boresight ve dedektör ayarı sim kamerasıyla yapıldı; gerçek GS kamerada farklı olur.
3. `--home-latlon` simde tam doğru; gerçekte RTK/jeodezik hata hedefe eklenir.
4. Gazebo hava hızı sensörü rüzgârı yansıtmıyor (korelasyon: ölçülen 0,95, ayarlı rüzgârla −0,13); **rüzgâra duyarlı iniş simde doğrulanamadı**.
5. n = 6 tohum, istatistikler betimleyici; koşu başına tespit karesi 3–25.
6. Tulpar aero katsayıları tahmin; kuyruk kordu, aileron boyutu, batarya/CG, itki eğrisi teyitsiz.
7. t4'te betik düzenleme uyarısı (`line 162: /null`); t3 yeniden koşuldu.
8. PX4 Offboard ivme işareti şüphesi için ayrı deney **yapılmadı** `[TODO: yapılırsa ekle, yapılmazsa sınırlılık olarak bırak]`.

## 7. Sonuç ve gelecek çalışma
- Öncelik: rüzgârlı iniş sim doğrulaması (`kesif_inis.py --ruzgar 0 -4` veya sensör düzeltmesi), dalış geçişi, pitch/yaw nedenleri, gerçek donanım ölçümleri (boresight, RTK noktası, GS kamera dedektörü, pitot).

## Ekler
- A: Tekrarlanabilirlik komutları (`rapor.md` §7), commit kimliği `[TODO: son commit]`
- B: Parametre değişiklik tablosu
- C: Koşu başına tam tablo (Tablo 1–6)

## Yapılacaklar (makaleden önce)
- [ ] `iyilestirme-gercekci` dalını `main`'e birleştirme kararı (kullanıcı)
- [ ] Rakamları ham `*.json` dosyalarından yeniden üret
- [ ] Şekil dilini ve eksen etiketlerini makale biçimine uyarla
- [ ] Muhammet'e sor: Offboard ivme işareti deneyi yapıldı mı? Dalış tarafındaki ek ayarlar nerede?
- [ ] Yazar listesi, hedef dergi/konferans, dil (TR/EN) kararı
- [ ] `CLAUDE.md` ve `v2_proje_gunlugu.md` içine 16 Aralık bulgularını işle
