# Çözülmeyenler ve sınırlılıklar — makale sonuç paketi (2026-12-23)

Dürüstlük kuralı: aşağıdakiler simülasyonda **açık kalan** ya da **doğrulanamayan** konulardır; makaleye zorunlu
"Sınırlılıklar" bölümü olarak girer.

1. **Hata modeli parametreleri varsayım.** Fıçı distorsiyonu, boresight, GNSS bias/gezinme, magnetometre sert demir,
   rüzgâr değerleri gerçek donanımda ölçülmedi; gerçekçi mod bu varsayımlara göre iyimser ya da kötümser olabilir.
2. **Boresight ve dedektör ayarı sim kamerasıyla** yapıldı; gerçek GS kamerada (IMX296, optik, montaj) farklı çıkar.
3. **`--home-latlon` simde tam doğru** (uav1'in gerçek kalkış noktası biliniyor); gerçekte RTK/jeodezik hata hedefe
   eklenir, dalış yanal düzeltmesinin kazancını kısar.
4. **Gazebo hava hızı sensörü rüzgârı yansıtmıyor** (TAS ≈ yer hızı) → PX4 rüzgâr kestirimi ~0; **rüzgâra duyarlı
   keşif inişi simde doğrulanamadı**. (`kesif_inis.py --ruzgar 0 -4` ile elle sınanabilir.)
5. **n = 10 tohum, betimleyici istatistik.** gz NavSat/magnetometre gürültüsü tohumlanmadığından koşular
   tekrarlanamaz; medyan + [min–maks] verilir, çıkarımsal test yapılmaz.
6. **Tulpar aero katsayıları tahmin** (kuyruk kordu, aileron, batarya/CG, itki eğrisi teyitsiz).
7. **Keşif iniş kararsızlığı (`KESIF INIS YOK`):** PX4 FW yer algılayıcısı Tulpar gövde inişinden sonra
   Landing/Takeoff arasında gidip geliyor → bazı gerçekçi koşular 19/19 tamamlanmadan iniş fazında abort ediyor.
   Tamamlanma oranını düşürür; dalış/tespit/konum ölçütleri bu koşularda yine geçerli (iniş öncesi fazlar tamam).
8. **Kalkış sonrası artık kalıcı yaw sapması** (bazı keşif koşularında −4…−5°, Aşama 3): EKF başlık yakınsama
   geçicisi baskın; sert demir dışlandı; artık kalıcı kısım (muhtemelen mag gürültü / deklinasyon settling)
   **BELİRSİZ** (bkz. `docs/sonuclar/asama3_tutum_takip_2026-12-23.md`).
9. **PX4 Offboard ivme işareti deneyi yapılmadı** (dalış hat takibinde olası işaret etkisi sınanmadı).
10. **Gerçek donanım ölçümleri yok:** boresight, RTK kalkış noktası, GS kamera dedektör başarımı, pitot/hava hızı
    düzeltmesi. Simülasyona özgü önlemler (`SIM_ONLY_PARAMS`: `ASPD_DO_CHECKS`, `NAV_DLL_ACT`, `ASPD_SCALE_APPLY`,
    `FW_AIRSPD_TRIM` vb.) gerçek uçağa **taşınmayacak**.
11. **Geçici RTF düşüşü bir dalışı iptal etti.** İdeal tohum 6'da dalış girişinde efektif RTF 5 s'de 0,439'a düştü
    (eşik 0,5) → düğüm dalışı güvenlik gereği iptal etti (uçak hedeften 172 m, yalnız 0,5 m alçalmış). Bilinen
    WSLg/llvmpipe GUI/render RTF darboğazıyla uyumlu, dalış sisteminin kusuru değil. O koşu dalış istatistiğinden
    çıkarıldı (ideal n = 9); ham veri `test/makale_2026-12-23/ideal/t6_rtf_abort_haric`'te saklı.

## Çözülenler (bu çalışma kümesinde)
- Dalış gerçek yatay geçişi ≤ 1,0 m hedefi karşılandı: 10 tohumlu pakette gerçekçi medyan **0,14 m** [0,03–2,44]
  (n = 10), ideal **0,74 m** [0,14–1,72] (n = 9); yanal düzeltme Aşama 2b'de 1,46 → 0,40 m (n = 6) ölçülmüştü.
- PX4 yatay konum hatası: `--home-latlon` ile 1,03 → 0,06 m (16 Aralık; pakette ideal 0,04 / gerçekçi 0,06 m).
- Keşif tespit oranı: dedektör ön ayarı `gercekci` ile %76,2 → %93,8 (16 Aralık); 10 tohumlu pakette gerçekçi
  %93,0 (214/230), ideal %95,0 (226/238); sahte tespit 0.
- Pitch/yaw takip & kestirim hatası ilk kez ölçüldü; kalkış sonrası yaw sapmasının nedeni teşhis edildi (Aşama 3).
