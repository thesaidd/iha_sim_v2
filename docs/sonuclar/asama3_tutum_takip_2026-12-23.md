# Aşama 3 — Tutum (pitch/yaw) takip & kestirim hatası + kalkış sonrası yaw sapmasının teşhisi (2026-12-23)

Devirden sorular: (1) setpoint − gerçek pitch/yaw **takip** hatası hiç ölçülmemişti; (2) kalkış sonrası −5…−6°
yaw sapmasının nedeni EKF yakınsaması mı, sert demir (hard-iron) artığı mı; (3) pitch kestirim hatasının
0,20° → 0,61° artışı. Bu belge üçünü de `.ulg`'den ölçer.

**Kod:** `test/dalis_olcum_2026-12-22/analiz/tutum_takip.py` (pyulog; argparse, `durma_fark.py` stili). **Veri:**
`test/dalis_olcum_2026-12-22/t1`, `t1_homeref` (uav0+uav1) + doğrulama için `test/yanal_olcum_2026-12-23`'ten 7 araç
= **11 araç-örneği**, hepsi gerçekçi mod. `.ulg`'ler diskte, commit dışı.

**Zaman tabanı (tuzak aşıldı):** yer gerçeği olarak **log-içi `vehicle_attitude_groundtruth`** (PX4 saati,
kestirimle birebir eşzamanlı; SITL simülatör gerçeği) kullanıldı → gz↔PX4 çapraz-saat hizalaması gerekmez.
`--gercek-dogrula` ile `gercek_poz.csv`'den türetilen NED yaw (ψ_ned = sarmala(90° − ψ_enu)) çapraz-korelasyonla
hizalandı: gz_sim−PX4 lag 9–17 s, hizalı yaw farkı **0,02–0,13°** → log-içi gerçek, gz gerçeğiyle tam tutarlı.

**Kritik ayrım:** **TAKİP** hatası = setpoint − EKF kestirimi; **KESTİRİM** hatası = EKF kestirimi − gerçek.
PX4 FW tutum denetleyicisinde **yaw TAKİP hatası yapısal olarak ≡ 0** (yaw-setpoint = yaw kestirimi; anlamlı başlık
takibi lateral guidance/NPFG'de, tutum setpoint'inde değil). Dolayısıyla yaw tarafında ölçülebilen şey kestirim hatası.

## 1. Takip & kestirim hatası (|hata|°, t1 / t1_homeref)

**uav1 DALIŞ** (dik alçalma ~25 s, 117→75 m, ~1,65 m/s ≈ 5,6°):

| ölçü | pitch TAKİP | pitch KESTİRİM | yaw KESTİRİM |
|---|---|---|---|
| ort | 0,36 / 0,36 | 0,42 / 0,25 | 1,28 / 0,32 |
| med | 0,35 | — | — |
| p95 | 0,52 / 0,54 | 0,41 / 0,50 | 0,59 / 1,44 |

**uav0 TARAMA** (Hold + şerit, ~100 m, 150–185 s):

| ölçü | pitch TAKİP | pitch KESTİRİM | yaw KESTİRİM |
|---|---|---|---|
| ort | 1,78 / 1,83 | 0,62 / 0,88 | 1,72 / 3,51 |
| med | 1,46 / 1,52 | — | — |
| p95 | 4,6 / 4,7 | 1,6 / 2,0 | 3,35 / 6,23 |

- **yaw TAKİP ≡ 0** (her koşu) — yukarıdaki yapısal nedenle; bir ölçüm sonucu, hata değil.
- Ölçülen **pitch KESTİRİM** hatası 0,25–0,88°, projenin raporladığı **0,20° → 0,61° artışını kapsıyor/doğruluyor**:
  dalış İHA'sı düşük uç (~0,3–0,4°), tarama İHA'sı (Tulpar) yüksek uç (0,6–0,9°). Yani artış araçtan araca fark;
  Tulpar'ın başlık/tutum kestirimi dalış İHA'sından gürültülü.
- pitch TAKİP p95 uav0'da ~4,6°: banklı tarama dönüşlerinde TECS pitch talebi−gerçekleşen farkı (dalışta yalnız 0,5°).

## 2. Kalkış sonrası yaw sapmasının teşhisi (11 araç-örneği)

- **Kalkış tepesi:** uav0 6–11°, uav1 15–19° (saniye-altı), her koşuda EKF quaternion/yaw reset'leriyle eşzamanlı
  (koşu başına ~2 reset, ≥1'i kalkış anında) → başlık yeniden-hizalaması.
- **Sönüm:** çoğu koşu <1°'ye **4–16 s**'de iner (2 koşu yavaş: 34 / 77 s).
- **Kalıcı (20–120 s):** uav1 her koşuda **~0°** (±0,7°); uav0 **−4,9…+1,2°** (çoğu |·|≤2°, 2/8 koşu ~−4°:
  t1_homeref −4,32°, t3_acik −3,83°).
- **Mag gövde-biası** (EKF2 `states[19:22]`): tüm koşularda **2,7–8,3 mG** (yer alanı ~0,48 G → **≈≤1° eşdeğer**),
  std ≈ kendi büyüklüğü → **yakınsamamış**. 4–5°'lik sapmayı açıklayamaz.
- **Anahtar kanıt:** en büyük kalıcı sapmalar en KÜÇÜK mag-biaslı koşularda (t3_acik −3,83° ↔ 2,7 mG;
  t1_homeref −4,32° ↔ 7,6 mG) → sapma ile mag-bias **ters** korelasyonlu (sert demirin tersi).
- **Başlık bağımlılığı:** kalıcı sapma çoğunlukla **sabit** (sinüs genliği 0,2–2°, sabit terim baskın: t1_homeref
  sinüs 0,51° / sabit −4,28°) → sert demirin başlık-sinüs imzası **yok**.
- **Füzyon sağlıklı:** mag fused %99, MAG_FAULT yok, hdg_test_ratio 0,02–0,06, GPS-yaw kapalı. uav0/Tulpar
  çoğunlukla MAG_HDG, uav1 MAG_3D/MAG_HDG.

### Yargı (temkinli)
1. Kalkış sonrası −5…−6° sapma = **EKF başlık yakınsama/yeniden-hizalama geçicisi** (reset'lerle eşzamanlı, söner).
   uav1'de kesin (kalıcı hal ~0°), uav0'ın çoğu koşusunda da.
2. **Sert demir artığı DESTEKLENMİYOR:** EKF mag gövde-biasını sapmayı açıklayacak değere yakınsatmıyor (≤~1°,
   kararsız); büyük sapma küçük biasla geliyor; kalıcı sapma başlık-bağımsız ve koşudan koşuya değişken (mag/NavSat
   gürültüsü tohumlanmadığından tekrarlanmaz — sabit bir sensör hatası tekrarlanırdı).
3. **Artık kalıcı sapma** (bazı uav0 koşularında −4…−5°; projenin "tespitte −8…−10°"u ile uyumlu): küçük, sabit,
   koşuya bağlı → büyük olasılıkla mag gürültü / başlık referansı (deklinasyon) settling; sert demir değil.
   Bu kısım **BELİRSİZ** (istenen kapsam dışı olası üçüncü neden: deklinasyon/referans).
4. Sorun **tarama aracına özgü:** uav0 (Tulpar, MAG_HDG) başlık kestiriminde daha büyük/değişken sapma;
   dalış İHA'sı (uav1) kararlı halde ~mükemmel.

## 3. Sınırlar
- FW yaw TAKİP hatası tutum setpoint'inden yapısal olarak 0; gerçek başlık takibi `fixed_wing_lateral_*`
  (lateral guidance) ile ölçülür, bu analizde kapsanmadı.
- Mag/NavSat gürültüsü **tohumlanmıyor** → yaw kalıcı sapması koşular arası değişir; tek koşuyla yargıya varılmamalı
  (11 örnekle çalışıldı).
- Teşhis gerçekçi mod `.ulg`'leriyle; ideal modda sert demir / NavSat gürültüsü yok (sapma beklenmez).

## Çalışan komut
```
~/bapp/.venv-ros/bin/python test/dalis_olcum_2026-12-22/analiz/tutum_takip.py \
    test/dalis_olcum_2026-12-22/t1 test/dalis_olcum_2026-12-22/t1_homeref [--gercek-dogrula] [--json cikti.json]
```
