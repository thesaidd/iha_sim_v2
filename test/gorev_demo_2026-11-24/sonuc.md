# Görev demosu — keşif (Tulpar) tarama → tespit → LoRa → keşif İNİŞ → kamikaze kalkış/dalış/okuma/iniş (2026-11-24)

Tek komut: `GOR=1 GPU=1 bash test/gorev_demo_2026-11-24/gorev.sh <çıktı>` (görsel; sonunda sim açık kalır, `KAPAT=1` ile
kapanır) · ekransız doğrulama: `GPU=1 bash test/gorev_demo_2026-11-24/gorev.sh <çıktı>`. Nominal ortam (GERCEKCI=0).

## Akış ve konum bilgisinin nasıl üretildiği
1. uav0 = Tulpar (W10: RPi GS + 6 mm, dik aşağı) el fırlatma → 100 m Hold → `alan_tarama.py --daire 100` şeritli tarama.
2. bapp `aruco_geolocator`: her karede ArUco köşeleri → undistort → kamera ışını → R_body_cam → PX4 attitude (R_ned_body)
   → uçağın PX4 konumundan (GNSS/EKF) çıkan ışının zemin düzlemiyle kesişimi (ray-cast; mesafe = uçağın zemine göre
   yüksekliği / ışının dikey bileşeni) → enlem/boylam; kareler RLS/Kalman ile birleştirilir, σ'ya ortak bias tabanı eklenir.
   PnP (marker'ın bilinen 2 m kenarından kamera→marker vektörü) yalnız tanı. 1 Hz'de 24 bayt TargetReport.
3. `lora_relay --mod paket`: SF7/125 kHz ToA + duty %1 (868 MHz g1) → kamikazeye ≈ 6,7 s'de bir rapor.
4. Tespitte uçulan hat bitirilir, çıkış Hold'u → `kesif_inis.py`: aynı Hold merkezinde 160 m'ye tırmanış (direk 140 m +
   pay üstü) → PX4 görevi WAYPOINT Lc @160 → LOITER_TO_ALT R 80 → 25 m → LAND Td; iniş yönü engellere karşı planlı (300°),
   Td kalkış noktasının 80 m gerisi (flare + gövde kayması ≈ 74–78 m ölçüldü) → yerde + disarm.
5. Keşif disarm olunca `kamikaze_izin` dosyası → `lora_yaklasma --baslat-dosya`: kamikaze (advanced_plane, üs N 200 E −950,
   pist 90°) yerden kalkar, EN YENİ rapora göre dalış (3B 20 m durma), dalışta kendi kamerasıyla (`/bap/uav1/okuma`,
   ileri 15° aşağı) marker'ı okur, 120 m'ye tırmanır, üsse döner, görev deseniyle iner, disarm.
6. `gorev_durum.py`: fazları `/gorev/durum` (std_msgs/String JSON, 2 Hz), `olaylar.jsonl`, `durum.json`'a yazar.

## Koşular

| koşu | sonuç | not |
|---|---|---|
| i1 (`inis_testi.sh`) | Tulpar ilk iniş ✔ | Td 30 m geride; yere değme Td + 62 m, kayma 15 m → kalkış noktasına 46,5 m; dik (roll/pitch 0°). Td 80 m'ye alındı |
| g1 | keşif indi (kalkış noktasına **2,8 m**, dik) ama **disarm yok** | PX4 FW yer algılayıcısı "Landing/Takeoff detected" arasında gidip geliyor (sim hava hızı gürültüsü), normal DISARM reddedildi (ack 1) → kamikaze kalkmadı. Düzeltme: araç yerde ve duruyorsa (irtifa < 1 m, \|vz\| < 0,5, yer hızı < 0,5) ZORLA DISARM (yer_gorevi kuralı) |
| g2 | gz sunucusu çöktü (sim 41. s) | `gz-transport` `zmq::error_t: Interrupted system call` → abort (`g2/gz_cokme.log`); el fırlatma ışınlaması yapılamadı. Kod değişmedi, tekrar |
| **g3** | **TAMAM — tüm fazlar abortsuz, iki araç yerde disarmed** | aşağıdaki tablo |

## g3 ölçümleri (gz gerçeğine karşı)

| Ölçü | Değer |
|---|---|
| Tespit (marker tam kadrajda) | 18/18 kare, sahte 0 / 3974 |
| Kare başına ray-cast hatası | PX4 pozuyla medyan 1,28 m (%95 1,57); gerçek pozla 0,05 m (kalan = PX4 yaw ~0,6°) |
| Son LoRa raporu | hata **1,23 m**, σ95 1,82 m, n_obs 18; raporların %100'ü σ95 içinde (596 rapor) |
| Kamikazenin planda kullandığı hedef | gerçek hedefe 1,25 m |
| Keşif iniş (gerçek) | kalkış noktasına **6,5 m**, dik (roll/pitch 0°); PX4: Td'ye boyuna +73,6 m, yanal −1,0 m; zorla disarm (normal DISARM ack 1) |
| Kamikaze dalış durması | 3B 19,9 m (node) — gerçek en yakın 3B 13,9 m, **yatay 0,7 m**, 13,9 m irtifada |
| Kamikaze okuma | 20 kare, **id ARUCO-0 doğru**; ilk 3B 68 m (22 m irtifa, kenar 16 px), son 26 m (81 px); kendi kestirimi dalış hedefinden 0,98–1,12 m |
| Kamikaze iniş | PX4 boyuna +56,3 m, yanal −0,1 m; gerçek: kalkış noktasına 6,3 m; disarm 2,3 s |
| Süre (hazırlıktan) | tarama 58 s → tespit 289 → keşif dönüş 330 → son yaklaşma 499 → keşif disarm 550 → kamikaze kalkış 551 → dalış 622 → okuma 641 → tırmanış 645 → dönüş 682 → iniş deseni 823 → kamikaze disarm 914 → **tamam 918 s (15,3 dk)** + başlatma ~1,5 dk |
| RTF (GPU=1, penceresiz, iki kamera) | ort 0,874, p05 0,844, min 0,761 |

## Sınırlar (dürüst)
- Tam zincir n = 1 (g3). g1 de keşif inişini doğruladı (2,8 m) ama disarm düzeltmesinden önceydi; g2 altyapı çökmesi.
- Nominal ortam: GNSS 0,1–0,4 m, rüzgâr yok → mutlak hata gerçekte büyük olasılıkla 1–3 m (bkz. `aruco_tulpar_2026-11-24`).
- Keşif disarm'ı **zorla** yapıldı: PX4 FW yer algılayıcısı simde kararsız (hava hızı sensörü gürültüsü). Gerçek uçakta
  yer algılama/disarm ayrıca doğrulanmalı (LNDFW_* parametreleri); zorla disarm yalnız "yerde + duruyor" koşulunda.
- Tulpar gövde inişi gz'de düz zemin + kutu çarpışma geometrisiyle; gerçek gövde/pervane hasarı, çimen sürtünmesi yok.
- `lora_yaklasma` günlüğündeki "KALKIŞ KOMUTU: tespitten 0,7 sn sonra" ifadesi kalkış izninden itibaren sayıyor (kozmetik).
- GPU=1 donma/çökme riski sürüyor (H2'de bir donma, g2'de gz-transport çökmesi).
