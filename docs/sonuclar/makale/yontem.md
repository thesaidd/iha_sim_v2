# Yöntem notu — makale sonuç paketi (2026-12-23)

Bu klasör, işbirlikçi keşif–dalış görevinin **ideal** ve **iyileştirilmiş gerçekçi** modda 10'ar tohumla koşturulmuş
tam görev sonuçlarını içerir. Sayılar ham koşu çıktılarından (`test/makale_2026-12-23/{ideal,gercekci}/tN`)
`rapor_analiz.py` + `karsilastir.py` ile üretildi; grafikler 300 dpi (`.png` + `.pdf`).

## Yığın ve araçlar
- Ubuntu 24.04 (WSL2), ROS 2 Jazzy, Gazebo Harmonic (gz 8.15), PX4 v1.17.0 SITL, MicroXRCE-DDS.
- uav0 = **Tulpar** (pusher, twin-boom, ters-V; RPi GS 6 mm dik aşağı kamera; tarama + ArUco tespit). Aero
  katsayıları **tahmin**.
- uav1 = **advanced_plane** (dalış İHA'sı; RPi GS 6 mm burunda 15° aşağı kamera; dalışta ArUco okuma).
- Haberleşme: LoRa 868 MHz röle, duty %1, 24 B `TargetReport` (model çıktısı; gerçek radyo/menzil/girişim yok).

## Deney tasarımı
- **İdeal** (`GERCEKCI=0`): sensör hata modeli yok; en iyi-durum referansı.
- **İyileştirilmiş gerçekçi** (`GERCEKCI=1 IYILESTIRME=1`, `YANAL=1`): parametrik hata modeli + tüm iyileştirmeler:
  ölçülmüş boresight (0,845/0,396/0°), keşif `--home-latlon` (GNSS ofset), dedektör ön ayarı `gercekci`,
  kalkış Hold merkezi (0,300), dalışta uav1'in kendi burun kamerasıyla **yanal düzeltme** (Aşama 2b) + dalış
  geolocator'ı PnP.
- Her kol **10 tohum** (1–10); marker `senaryo.py --tohum N` ile çember içinde tohumlu rastgele. 19 fazlı görev
  çizelgesi (keşif tara → ArUco tespit → LoRa → dalış İHA anında kalkış → dalış + okuma → tırmanış → eşzamanlı
  dönüş/iniş). Başsız, GPU render, RTF ≈ 0,85–0,95.
- **Hata modeli değerleri varsayımdır** (fıçı distorsiyonu k1 −0,15/k2 0,06, boresight, bulanıklık/gürültü,
  GNSS bias + gezinme, magnetometre sert demir, doğudan 4 m/s rüzgâr); gerçek donanımda ölçülmedi.

## Ölçütler (ham `*.json`'dan)
Son/ilk LoRa rapor yatay hatası ve σ95 (Gazebo gerçeğine göre), σ95 kapsaması, keşif tespit oranı + sahte tespit,
dalış İHA'nın kendi füzyon hatası, **dalış gerçek yatay geçiş** (marker merkezine en yakın yatay mesafe, gz ENU),
dalış durma 3B (PX4) + gerçek dip irtifa, iki İHA min. 3B ayrım, kalkış Hold engel payı, iniş sapması, süre, RTF.

## Dosyalar
- `kosular.csv` — tek birleşik tablo (ilk sütun `mod`: ideal/gercekci), koşu başına tüm ölçütler.
- `karsilastirma.md` / `.json` — öncesi/sonrası tablolar (K1 medyan [min–maks], K2 hata kaynakları, K3 koşu başına).
- `kars1_dogruluk`, `kars2_hata_kaynaklari`, `kars3_tohum_bazinda`, `kars4_kalkis_hold` — öncesi/sonrası şekiller.
- `ideal/`, `gercekci/` — mod başına ayrıntı (`sekil1-8`, `tablolar.md`, `kosular.csv`).
- `yontem.md` (bu dosya), `acik.md` (çözülmeyenler).

## Tekrarlanabilirlik
```
SEEDS="1 2 3 4 5 6 7 8 9 10" bash test/makale_2026-12-23/calistir.sh   # 20 koşu, ~2,5 s
bash test/makale_2026-12-23/paket.sh                                   # CSV + tablo + şekiller
```

## Ölçüm tuzağı (yoruma etki eder)
gz NavSat/magnetometre gürültüsü **TOHUM ile tohumlanmıyor** → aynı tohum bile koşudan koşuya farklı GNSS bias ve
rapor hatası çeker. Bu yüzden karşılaştırmalar **çok tohumlu medyan** üzerinden yapılır; tek tohum önce/sonra
kıyası anlamsızdır. İstatistikler betimleyicidir: her kol 10 tohumla koşuldu; gerçekçi n = 10 (8 TAMAM, 1
`KESIF INIS YOK`, 1 dalış İHA son inişi tamamlanmadı — üçünde de dalış/tespit/konum geçerli), ideal n = 9 (tohum 6
dalış girişinde geçici RTF düşüşüyle [RTF(5s) 0,439 < 0,5] iptal olduğundan dalış istatistiğine alınmadı; dalış
sisteminin değil sim başarımının sonucu, koşu `ideal/t6_rtf_abort_haric`'te saklı).
