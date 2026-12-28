# PX4 yamaları (eski Ubuntu 22.04 ortamından çıkarıldı, 2026-11-21)

PX4 `v1.17.0-alpha1-959-g2ca42e5252`, `Tools/simulation/gz` alt modülü `3eb05f7` üzerindeki elle değişiklikler:

- `gz_advanced_plane_el_degisiklik.patch` — `models/advanced_plane/model.sdf`: kırmızı gövde rengi + 640×480 30 Hz
  ileri bakan kamera bloğu. **Günlük kullanımda GEREKMEZ:** `launch_all.sh` kendi modellerini (`gz_models_nocam`,
  `gz_models_cam_hw/*`) `PX4_GZ_MODELS` ile verir. Yalnız `start_sim.sh` / elle `make px4_sitl gz_advanced_plane` için.
- `advanced_plane_target/` — hiçbir betikte kullanılmıyor (yalnız yedek).
- `gz_bridge_magnetometre.patch` — Muhammet'in gz_bridge eksen eşleme yaması (PX4 kaynağına uygulanır).

Yeni PX4'e: `cd Tools/simulation/gz && git apply <depo>/px4_yamalar/gz_advanced_plane_el_degisiklik.patch` (isteğe bağlı).

## Tulpar airframe'i (2026-11-22)
- `4030_gz_tulpar` — pusher twin-boom ters-V uçak (Tulpar) için SITL airframe'i. PX4'e kopyalanır:
  `cp px4_yamalar/4030_gz_tulpar ~/PX4-Autopilot/ROMFS/px4fmu_common/init.d-posix/airframes/`
- `4030_airframes_CMakeLists.patch` — aynı dizindeki `CMakeLists.txt`'ye `4030_gz_tulpar` satırı:
  `cd ~/PX4-Autopilot && git apply ~/iha_sim_v2/px4_yamalar/4030_airframes_CMakeLists.patch`
- Sonra `make px4_sitl_default`. Model dosyaları `gz_models_tulpar/` altında (`PX4_GZ_MODELS=<…>/<varyant>`).
- Airframe içindeki `FD_ESCS_EN 0` yalnız simülasyon önlemidir (gz_bridge ESC bayrağı), gerçek uçağa taşınmaz.

## gz_bridge_GUNCEL_TUM.patch (2026-12-28)

`src/modules/simulation/gz_bridge/` için **çalışma ağacının tamamı** — yani
`gz_bridge_magnetometre.patch`'teki değişiklik **artı** yeni GNSS gezinme terimi.
Temiz bir PX4 v1.17.0 üstüne tek başına uygulanır; ikisini üst üste uygulamayın.

### Neden GNSS gezinme terimi eklendi

SDF'teki navsat gürültü bloğunun **dinamik bias (Gauss–Markov) dalı gz-sensors'te hiç çalışmıyor**:
`NavSatSensor::Update`, `Noise::Apply`'ı tek argümanla çağırdığı için `_dt = 0` oluyor ve
`GaussianNoiseModel`'in dinamik bias dalı `_dt > 0` koşuluna bağlı. Yani "gerçekçi" sensör
modelinin GNSS gezinmesi benzetimde **hiç uygulanmıyordu**. İki bağımsız kanıt:

- **Kod:** `/usr/include/gz/sensors8/gz/sensors/Noise.hh:95` → `double Apply(double _in, double _dt = 0.0);`
- **Ölçüm (2026-12-28):** 20 s hareketli ortalamayla yumuşatılmış yatay artığın σ'sı **0,014 m**
  (gerçekçi kol). Gezinme uygulansaydı metre mertebesinde olurdu. Beyaz gürültü ise tam isabetle
  uygulanıyor: kuzey σ = 0,303 m, istenen 0,300 m.

PX4'ün gz_bridge içindeki **kendi** konum gürültüsü de gezinme değildir: etkin kutup 0,93, durağan
σ yalnız **2,2 cm**, 30 Hz navsat'ta τ = **0,46 s**. (O model de `dt` kullanmadığından zaman sabiti
sessizce mesaj hızına bağlıdır — bu da ayrı bir kusurdur, dokunulmadı.)

### Eklenen model

Ornstein–Uhlenbeck, **tam ayrıklaştırma ve ÖLÇÜLEN dt ile**:

    phi = exp(-dt/tau);   b <- phi*b + sigma*sqrt(1 - phi^2)*wgn

Böylece durağan standart sapma mesaj hızından **bağımsız olarak tam `sigma`** olur. İlk çağrıda `b`
durağan dağılımdan çekilir (ısınma geçicisi yok). Düşey σ, yatayın 1,5 katıdır.

Gerçek poz (`vehicle_global_position_groundtruth`) gezinme eklenmeden **önce** yayımlanır, yani
gerçek poz temiz kalır ve değerlendirme etkilenmez.

### Kullanım ve geriye uyumluluk

**Varsayılan KAPALI.** Çevre değişkeni verilmedikçe davranış birebir eskisi gibidir; bu yüzden
2026-12-23 ve 2026-12-28 veri paketleri geçerli kalır.

    PX4_GPS_DRIFT_SIGMA_M=0.7 PX4_GPS_DRIFT_TAU_S=300   # gerçekçi kolda açmak için

Not: SDF'teki `dynamic_bias_stddev` değeri zaten etkisizdir; yanlış izlenim vermemek için
gerçekçi model üreticisinde sıfırlanmalı ya da yorumla işaretlenmelidir.

**Parametre değerleri VARSAYIMDIR.** Uçuş öncesi, yerde sabit noktada 30 dakikalık GNSS kaydıyla
gerçek gezinme genliği ve zaman sabiti ölçülmeli, bu değerler onunla değiştirilmelidir.
Ayrıca amaçlanan 0,7 m için SDF'e yazılması gereken değer 0,057 idi (`sigma = dyn_std·sqrt(tau/2)`),
yazılan 0,7 ise ~12 kat büyüktü — yani dal çalışsaydı bile parametre yanlıştı.

### Doğrulama

`bash px4_yamalar/gnss_gezinme_dogrula.sh` — derler, gezinme kapalı ve açık birer kısa koşu yapar,
`analiz/gnss_gezinme.py` ile ölçer. **Derleme, bir deney koşarken yapılmamalıdır** (çalışan
`px4` ikili dosyası değişir). Koşu çıktıları depoya alınmaz (yeniden üretilebilir); sonuç aşağıda.

### Doğrulama sonucu (2026-12-28, koşuldu)

Her iki koşu da `DURUM=TAMAM`. Açık koşuda gz_bridge günlüğü yamayı teyit ediyor:
`GNSS gezinmesi ACIK: sigma 0.700 m (dusey 1.050 m), tau 60.0 s`

| | kapalı | açık (σ = 0,7 m, τ = 60 s) |
|---|---|---|
| yumuşatılmış yatay σ [m] | **0,008** | **0,221** |
| yumuşatılmış tepe K / D [m] | 0,046 / 0,035 | **1,046 / 0,578** |
| ham kuzey σ [m] | 0,31 | 0,57 |
| ham doğu σ [m] | 0,21 | 0,39 |

**Okuma.** Kapalı kolda yumuşatılmış σ 0,008 m, yani yama **öncesiyle aynı** (önceki ölçüm
0,014 m; ikisi de gürültü tabanı) → **geriye uyumluluk doğrulandı**, varsayılan gerçekten kapalı.
Açık kolda yumuşatılmış σ **28 kat**, tepe değer **23 kat** büyüyor; kuzey tepesi 1,05 m,
σ = 0,7 m için beklenen mertebede (≈1,5σ).

**Dürüst kayıt.** Yumuşatılmış σ (0,221 m), yalnız gezinmeden beklenecek kaba değerden (~0,6 m)
küçüktür. Nedeni ölçüm yöntemidir: ölçüt serinin **tüm koşu boyunca** ortalamasını çıkarır;
τ = 60 s'lik gezinme 378 s'lik kayıtta ~6 zaman sabiti ettiğinden ortalama, gezinmenin alçak
frekanslı içeriğinin önemli bölümünü soğurur. Ayırt edici olan **oran** (28 kat) ve **tepe
değer** (1,05 m), mutlak σ değil. Üretimde τ = 300 s kullanılacağından gezinme daha yavaş olur.
