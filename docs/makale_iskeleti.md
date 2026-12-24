# Makale / Rapor İskeleti (2026-12-24, taslak sürüm 2 ile hizalı)

Çalışma başlığı (öneri): **İşbirlikçi Sabit Kanat İHA'larla Keşif–Dalış Görevinin Gerçekçi Hata Modeliyle Simülasyon Doğrulaması: Gazebo + PX4 SITL**

> **Kural:** Yalnızca koşulmuş ve kayıtlı sonuçlar yazılır. `[TODO]` = veri/karar eksik.
> **Tek kaynak:** `docs/sonuclar/makale/` (ideal n = 9, gerçekçi n = 10 tohum; `kosular.csv`, `karsilastirma.md` K1–K3,
> `yontem.md`, `acik.md`, 300 dpi şekiller). 16 Aralık'ın 6 tohumlu kümesi (`test/iyilestirme_2026-12-16/rapor/`)
> yalnız **tarihsel öncesi/sonrası** karşılaştırma için kullanılır, ana sayılar için değil.
> **Yazılmış metin:** `docs/makale_taslak.md` (bu iskeletin bölüm numaraları onunla birebir). Bu dosya artık
> metni değil, **kalan işi ve karar noktalarını** izler.

## Durum özeti

| Bölüm | Durum |
|---|---|
| Özet | yazıldı (10 tohumlu sayılarla) |
| 1. Giriş | **gövde yazıldı, bağlam + literatür `[TODO]`** |
| 2. Sistem | yazıldı; mimari blok diyagramı `[TODO: çiz]` |
| 3. Yöntem (3.1–3.5) | yazıldı |
| 4. Sonuçlar (4.1–4.8) | yazıldı; şekiller hazır, dili uyarlanacak |
| 5. Tartışma | yazıldı |
| 6. Sınırlılıklar (13 madde) | yazıldı, `acik.md` ile hizalı |
| 7. Sonuç | yazıldı |
| Kaynakça | **`[TODO]`** |
| Ek A–C | yazıldı |

## Bölüm planı ve kaynakları

### Özet (150–200 sözcük)
Problem (iki İHA'lı keşif–dalış zinciri, ideal simin iyimserliği) → yöntem (`GERCEKCI=0/1`, 10'ar tohum, 19 faz) →
ana bulgular (hedef hatası 0,75 → 1,83 m; hata ayrıştırması 1,14 / 1,77 m; dalış geçişi 1,46 → 0,40 m ile ≤ 1,0 m
karşılandı; tespit %76,2 → %93,8, sahte 0; yaw sapması EKF geçicisi) → sınırlar (parametreler varsayım, n = 10,
donanım doğrulaması yok).

### 1. Giriş
- `[TODO: yarışma/proje bağlamı ve şartname atfı]`
- `[TODO: literatür — sabit kanat İHA ile işaret tespiti ve geo-lokalizasyon, çoklu İHA görev doğrulaması, PX4 SITL hata modelleme]`
- Katkılar (yalnızca kanıtlananlar, 5 madde): uçtan uca 19 fazlı zincirin çok tohumlu doğrulaması; parametrik hata
  modeli; hata kaynaklarına ayrıştırma; `e − b1` modeli + eşli yanal düzeltme ölçümü; sim sınırlarının açık listesi.

### 2. Sistem
Yığın (`docs/kurulum_ubuntu2404_jazzy.md`), uav0 = Tulpar (170 cm, aero katsayıları **tahmin**, airframe
`4030_gz_tulpar`), uav1 = advanced_plane, algılama (aşağı bakan kamera + ArUco + ray-cast/PnP + σ95), LoRa modeli,
19 fazlı çizelge, güvenlik zarfı (3B 20 m durma, dip tabanı 8 m, temas yok).
**Şekil:** blok diyagramı `[TODO: çiz]`, `sekil1_yorungeler`, `sekil2_zaman_cizelgesi`.

### 3. Yöntem
- 3.1 Hata modeli tablosu (k1 −0,15 / k2 0,06; boresight; GNSS bias + Gauss–Markov; sert demir; 4 m/s doğu rüzgârı;
  `KESIF_SIGMA`) — **tüm değerler varsayım** vurgusu.
- 3.2 İki koşul: ideal (`GERCEKCI=0`) ve iyileştirilmiş gerçekçi (`GERCEKCI=1 IYILESTIRME=1 YANAL=1`), iyileştirme
  listesiyle.
- 3.3 Ölçütler; tüm hatalar Gazebo gerçeğine göre, dalış ölçümleri izdüşümsüz gz ENU.
- 3.4 **Ölçüm tuzağı:** gz NavSat/mag gürültüsü tohumlanmıyor → yalnız çok tohumlu medyan; betimleyici istatistik.
- 3.5 Uçuş öncesi kuru testler (Aşama 0 tablosu + `gorev_cember_dalis` 26 → 49).

### 4. Sonuçlar
| Alt bölüm | İçerik | Kaynak |
|---|---|---|
| Tablo 1 | 16 ölçüt, medyan [min–maks], iki kol | K1 / `kosular.csv` |
| 4.1 | Hedef konum doğruluğu, σ95 kapsaması ve t4/t7 istisnası | Tablo 2 (`gercekci/tablolar.md`), `kars1`, `kars3` |
| 4.2 | Hata kaynakları ayrıştırması (gerçek poz 1,14 / PX4 poz 1,77 m) | K2, `kars2` |
| 4.3 | Tespit %95,0 / %93,0, sahte 0; t2 istisnası | `sekil7_tespit` |
| 4.4 | Durma ölçütünün PX4–gerçek farkı: düşey artık + yatay terim | Aşama 1 |
| 4.5 | Iskalamanın kök nedeni (`e − b1`), eşli OFF/AÇIK, güvenlik denetimi | Aşama 2 + 2b, `sekil6` |
| 4.6 | Pitch/yaw takip & kestirim hatası, kalkış sonrası yaw teşhisi | Aşama 3 |
| 4.7 | Güvenlik: engel payı, ayrım, iniş sapması | `sekil8`, `kars4` |
| 4.8 | Tamamlanamayan üç koşu (ideal t6 RTF, gerçekçi t1/t5 iniş) | `yontem.md`, Tablo 1 |

### 5. Tartışma
İdeal simin iyimserliği; hata baskınlığının kameradan **yaw kestirimine** kayması (araca özgü, Aşama 3);
`e − b1` modelinin açıklayıcılığı ve ıskalamanın rapor hatasından kopması (medyandan güçlü kanıt);
σ95'in az-gözlemli koşulardaki iyimserliği → gözlem sayısı kalite kapısı; rüzgâr körlüğü; `MapProjection` tuzağı.

### 6. Sınırlılıklar
13 madde, `docs/sonuclar/makale/acik.md` ile hizalı (eklenenler: keşif iniş kararsızlığı, artık kalıcı yaw sapması,
FW yaw takibinin yapısal sıfırlığı, LoRa modeli, tek sabit rüzgâr).

### 7. Sonuç ve gelecek çalışma
Öncelik sırası: rüzgârlı iniş doğrulaması → PX4 FW yer algılayıcısı / iniş fazı tamamlanma oranı → uav0 yaw kestirimi
→ gerçek donanım ölçümleri (boresight, RTK noktası, GS kamera dedektörü, pitot) → Offboard ivme işareti deneyi.

### Ekler
A: tekrarlanabilirlik komutları, commit `5631954`, `*.ulg` commit dışı. B: `docs/parametre_degisiklikleri.md`.
C: koşu başına tam tablolar, şekiller, yöntem + açık konular dosyaları, Aşama 0–3 raporları.

## Yapılacaklar (makaleden önce)

- [ ] **Giriş bağlamı + literatür** (`[TODO]` iki yer) ve **kaynakça**
- [ ] **Mimari blok diyagramı** çizimi
- [ ] Şekil dilini ve eksen etiketlerini makale biçimine uyarla (şu an Türkçe, 300 dpi `.png` + `.pdf` hazır)
- [ ] Yazar listesi, hedef dergi/konferans, dil (TR/EN) kararı
- [ ] Muhammet'e sor: Offboard ivme işareti deneyi yapıldı mı? Dalış tarafındaki ek ayarlar nerede?
- [ ] `test/makale_2026-12-23/` ve `test/yanal_olcum_2026-12-23/` ham çıktılarının commit kararı (`*.ulg` hariç)
- [ ] `iyilestirme-gercekci` dalını `main`'e birleştirme kararı (kullanıcı)

### Tamamlananlar (eski listeden)
- [x] Rakamları ham `*.json` / `kosular.csv`'den yeniden üret — 2026-12-24, K1/K3 bağımsız doğrulandı
- [x] 16 Aralık bulgularını `CLAUDE.md` ve `v2_proje_gunlugu.md`'ye işle — 2026-12-16/23 kayıtları
- [x] 10'ar tohumlu ideal + gerçekçi paket (Aşama 4) — commit 99edea5
- [x] Dalış geçişi ≤ 1,0 m (Aşama 2b) — eski iskeletteki "dalış geçişi iyileşmedi" yargısı **geçersiz**
