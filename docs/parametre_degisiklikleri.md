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
