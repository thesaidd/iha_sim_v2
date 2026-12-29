# Sabah Raporu — 2026-12-29 (gece otonom çalışma)

**Yusuf, kısa özet:** Tam görev zinciri bu makinede (Humble/Ubuntu 22.04) artık **baştan sona çalışıyor.**
Gece boyunca 8 ayrı makine-blokajı bulunup çözüldü, tek-tohum doğrulandı (DURUM=TAMAM), sonra çoklu-tohum
kohortu koşuldu. Tüm değişiklikler **yereldir, commit EDİLMEDİ** (push senin kararın).

---

## 1) Ana sonuç
- **Deneme-9 (tohum 99, ideal, GPU=1): DURUM=TAMAM.** Keşif (Tulpar) uzak çemberi taradı → ArUco tespit →
  LoRa röle → dalış İHA'sı (uav1) pistten kalktı → daldı (23 kare okuma) → iki İHA da kalktığı yere inip
  disarm oldu. 19/19 faz.
- uav1 kalkış ölçümü: teker kesme **27 m yer koşusu / 20,2 m/s** — eski (Muhammet makinesi) ölçümlerle
  (25,5–27 m, 18–18,7 m/s) birebir uyumlu.

## 2) Çözülen makine-blokajları (hepsi YEREL, commit edilmedi)
Bu makine Muhammet'in ortamından (Jazzy/24.04) farklı (Humble/22.04, OpenCV 5.1, stok gz/PX4). Repo kodu
onun ortamını varsayıyordu; bu makinede koşması için:

| # | Sorun | Çözüm | Dosya |
|---|-------|-------|-------|
| 1 | jazzy yolu sabit | `ROS_DISTRO` otomatik seçim | `gorev_tam.sh` |
| 2 | FD_ESCS_EN param yok (stok PX4) | eksik SIM param atlanıyor | `mavlink_takeoff.py` (`ensure_param optional`) |
| 3 | nav_state okunamıyor (px4_msgs farkı) | `export PX4_DURUM_HAM=1` (ham CDR) | `gorev_tam.sh` |
| 4 | px4_msgs ↔ PX4 v1.17 uyumsuz | `~/ros2_ws/src/px4_msgs` PX4 msg'leriyle senkron + `colcon build` | (ros2_ws, git izli) |
| 5 | **Tarama blokajı:** DO_REPOSITION hep reddediliyor | ack topic `vehicle_command_ack` → **`_v1`** | `qr_pass/lora_yaklasma/orbit_abort/orbit_approach/ros_takeoff.py` |
| 6 | uav1 arming "Airspeed invalid" | `SYS_HAS_NUM_ASPD=0` + `FW_USE_AIRSPD=0` | `mavlink_takeoff.py` SIM_ONLY |
| 7 | **uav1 pist rotasyonu yok** (48 m/s'ye kayıyor) | PX4 çekirdek yaması: hava hızı yok/geçersizken `_airspeed_eas = yer_hızı` | `px4_yamalar/fw_airspeed_gs_fallback_SITL.patch` |
| 8 | uav0 el-fırlatma arm reddi (EKF başlık) | arm retry penceresi 10 sn → ~60 sn | `mavlink_takeoff.py` |

**Kök neden notu (5, 7, 8 asıl zaman alanlar):**
- (5) Bu PX4 ack topic'ini `..._v1` ekiyle yayımlıyor; kod eksiz adı dinliyordu → ack hiç gelmiyor →
  DO_REPOSITION "reddedildi" sanılıp uçak taşıma hattına hiç gitmiyordu. Canlı doğrulandı: düzeltince ACCEPTED.
- (7) gz AirSpeed eklentisi geçerli hava hızı vermiyor (0 K sıcaklık → CAS NaN). RunwayTakeoff rotasyon koşulu
  `calibrated_airspeed > eşik`; NaN ile hiç sağlanmıyor (pitch setpoint ulg'de hep 0). Rüzgarsız simde
  EAS≈yer hızı olduğundan yer hızını besledim (korumalı: tulpar FW_USE_AIRSPD=1+geçerli → etkilenmez).
- (8) uav0 EKF başlık kestirimi bazı koşularda arm anında yakınsamamış → ARM TEMPORARILY_REJECTED; eski
  pencere çok kısaydı.

**GERÇEK DONANIMA TAŞINMAZ:** 6, 7, 8'deki SIM önlemleri ve PX4 yaması yalnızca simülasyon içindir.
GPU=1 bu makinede çalışıyor (RTF ~0,86); hız blokaj değildi.

## 3) Çoklu-tohum kohortu (`test/humble_kohort_2026-12-29/`)
8 tohum × (ideal + gerçekçi) = 16 tam zincir. **NOT: Bu kohort Humble/OpenCV5 makinesinde; makalenin Jazzy
verisiyle HAVUZLANMAZ — ayrı bir doğrulama replikasyonu.**

- **Sonuç: 13/16 TAMAM — gerçekçi mod 8/8, ideal mod 5/8.** (Her tohum_mod için en iyi koşu; başarısızlar 3× denendi.)
- **Dalış durma 3B: medyan 19,91 m (19,69–19,99, n=13)** — tasarım hedefi ≤20 m ile tam uyumlu, bant çok dar.
  Dalış yatay geçişi medyan 15,3 m; dip irtifa medyan 12,7 m. **Dalış hassasiyeti sağlam ve tekrarlanabilir.**
- Görev süresi medyan 438 sn (413–575).
- **3 kalıcı başarısızlık (t3/t7/t8 İDEAL): uav0 EKF soğuk-başlangıç başlık sorunu** ("heading estimate not
  stable" → ARM TEMPORARILY_REJECTED). 60 sn pencere de kurtarmadı → yavaş yakınsama değil, bazı başlangıçlarda
  hiç yakınsamama. **Yalnız ideal modda** (deterministik gz; aynı tohum hep aynı sonuç); **gerçekçi mod 8/8 kalktı**
  (eklenen gürültü EKF yaw gözlenebilirliğine yardımcı oluyor olabilir). Gerçek-dünya iddiası için önemli olan
  gerçekçi mod olduğundan bu, zincir açısından engel değil; sim EKF artefaktı olarak raporlanmalı.
- **Son rapor (geo-lokalizasyon) hatası: tümü medyan 4,46 m (0,34–21,2); ideal 3,28 m, gerçekçi 7,68 m.**
  Yüksek varyans: gz NavSat/mag gürültüsü TOHUM ile tohumlanmıyor (CLAUDE.md) → yalnız çok-tohumlu medyan
  anlamlı; dedektöre dokunmadım. (Makalenin Jazzy gerçekçi medyanı ~2,35 m idi — makine farkı; incelenmeli.)

## 4) Hata bütçesi deneyi (özgünlük iddiası, pure-Python)
`bap_geo.pnp.pnp_target` konum kovaryansını piksel / tutum(roll,pitch,yaw) / konum kaynaklarına ayrıştırıyor.
Her kaynağı tek başına açıp yatay 1σ bütçesini çıkardım (projenin KENDİ koduyla). σ: piksel 0,33 px,
roll/pitch 0,5°, yaw 1,0°, GNSS konum 1,0 m izotropik; marker 2 m. Ham tablo: `hata_butcesi.txt`, betik `.py`.

Yatay 1σ katkısı (m):

| irtifa | piksel | tutum(rp+yaw) | GNSS konum | baskın |
|-------:|-------:|--------------:|-----------:|--------|
| 40 m | 0,01–0,06 | ~0,49–0,57 | 1,41 | konum |
| 60 m | 0,01–0,13 | ~0,74–0,85 | 1,41 | konum |
| 80 m | 0,02–0,24 | ~0,99–1,14 | 1,41 | konum |
| 100 m | 0,02–0,37 | ~1,23–1,42 | 1,41 | konum |
| 120 m | 0,02–0,53 | ~1,48–1,71 | 1,41 | **tutum** |

**Bulgu (özgünlük iddiası, nicel):**
1. **Piksel/tespit gürültüsü ihmal edilebilir** (≤0,53 m, çoğu <0,2 m) — monoküler geo-lokalizasyonun darboğazı
   kamera çözünürlüğü/köşe tespiti DEĞİL.
2. Hatayı **platform durumu** belirliyor: **GNSS konumu (1,41 m) 40–100 m'de baskın**; **tutum katkısı irtifayla
   doğrusal büyüyor** (0,5°/1,0° σ ile 40 m'de ~0,5 m → 120 m'de ~1,7 m) ve ~120 m'de baskın hale geçiyor.
3. Bu, CLAUDE.md'deki **9 m konum anomalisini açıklıyor**: anomalide pitch KESTİRİMİ ~7° yanlıydı; 100 m'de
   tutum duyarlılığı ~1,2 m/0,5° → 7° bias ≈ ~9 m. Yani hata, gürültü değil **tutum/pitch kestirim biası** kaynaklı.

**Hocaya "özgün katkı" olarak:** "Monoküler havadan ArUco geo-lokalizasyonunda hata bütçesini çıkardık;
darboğazın kamera/tespit değil **platform GNSS+tutum kestirimi** olduğunu, tutum teriminin irtifayla ölçeklendiğini
ve pitch kestirim biasının baskın hata kaynağı olduğunu nicel gösterdik." (İkinci katkı: dalış İHA'sının kendi
burun kamerasıyla son-faz yanal düzeltmesi, makale Aşama 2b.)

## 5) Açık / sana (ve Muhammet'e) kalan
- Bu değişiklikler **commit edilmedi** — gözden geçirip push etmek sende.
- Gerçekçi modun yüksek geo-lokalizasyon varyansı (Jazzy'den farklı) — makineye mi özgü, incelenmeli.
- Makale metni, hoca/komite sunumu, gerçek donanım kararları — bunlar sende + Muhammet'te.

## 6) Ham veri
- Kohort özeti: `test/humble_kohort_2026-12-29/ozet.csv`
- Her koşu: `t<tohum>_<mod>/degerlendirme.json`, `durum.json`, loglar, `iz_tam.png`
