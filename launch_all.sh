#!/bin/bash
# Tüm süreçleri arka planda başlatır, logları /tmp/ altına yazar
# YALNIZ BENZETİM: gerçek uçakta (BAP_ORTAM=gercek) çalışmaz — Gazebo + PX4 SITL başlatır (ortam.py).
if [ "${BAP_ORTAM:-sim}" = "gercek" ]; then
  echo "launch_all.sh yalnız benzetim içindir (BAP_ORTAM=gercek). Gerçek uçakta görev betiklerini tek tek başlatın." >&2
  exit 1
fi
#
# Kullanım:
#   ./launch_all.sh          → kamerasız model ($SIM_DIR/gz_models_nocam), varsayılan
#   CAM=1 ./launch_all.sh    → orijinal kameralı model (PX4-Autopilot/Tools/simulation/gz/models);
#                              varsayılan kapalı. Sunucu GstCameraSystem'siz server.config kopyasıyla
#                              açılır ($SIM_DIR/server_nogst.config, GZ_SIM_SERVER_CONFIG_PATH):
#                              2026-10-30 ölçümü sızıntı yok (527 → 529 MB / 2 dk), RTF 1,000, kamera ~16,7 Hz.
#                              Kamera görüntüsü yalnızca gz topic'inde; GStreamer UDP video (QGC 5600) yok.
#                              Kullanım: CAM=1 ./launch_all.sh  (GUI=1 / WORLD=... ile birleştirilebilir)
#   CAM=T ./launch_all.sh    → gerçek kamera modeli: RPi Global Shutter + 16 mm telefoto (1456×1088,
#                              horizontal_fov 0,3114 rad), uçağın altından DİK AŞAĞI bakar
#                              ($SIM_DIR/gz_models_cam_hw/T_nadir). server_nogst.config ile ve her zaman
#                              WORLD=iha_arena (QR hedefi (−60, −60)) açılır; başka WORLD yok sayılır.
#                              GUI=1 ile birleştirilebilir. ROS köprüsü ayrı: camera_bridge.yaml (CLAUDE.md).
#   CAM=T15 ./launch_all.sh  → CAM=T ile aynı, kamera kare hızı 15 Hz (gz_models_cam_hw/T_nadir_15;
#                              T_nadir'den tek fark update_rate 30 → 15). QR geçiş testi için.
#   CAM=T10 ./launch_all.sh  → aynı, 10 Hz (gz_models_cam_hw/T_nadir_10). 15 Hz uçuşta RTF 0,69'a düştü
#                              (2026-10-30), QR geçişleri bununla yapıldı.
#   GUI=1 ./launch_all.sh    → Gazebo penceresini de aç (gz sim -g, WSLg); varsayılan kapalı.
#                              Bu WSL'de yazılımla işleniyor (llvmpipe, ~4 çekirdek, ~670 MB);
#                              2026-10-29 ölçümü: RTF 0,999, sunucu belleği sabit. CAM=1 ile birleştirilebilir.
#   WORLD=iha_arena_v2 ./launch_all.sh → aynı arena, çim/toprak dokulu zemin (gz_worlds/iha_arena_v2.sdf);
#                              CAM=T* ile de seçilebilir: CAM=T10 WORLD=iha_arena_v2 (WORLD verilmezse iha_arena).
#   WORLD=iha_arena_gercek ./launch_all.sh → ortofoto benzeri zemin, halka/ızgara yok, gök mavisi (make_iha_arena.py --gercekci; 2026-11-21);
#                              CAM=T* ile de seçilebilir.
#   WORLD=iha_arena ./launch_all.sh → $SIM_DIR/gz_worlds/iha_arena.sdf (halka, direkler, ızgara);
#                              varsayılan PX4 default.sdf. Dünya adı SDF'ten okunur ("default" kalır),
#                              iki PX4 örneği ve ros_gz aynı adı kullanır. Bu dünyada PX4'ün kamera
#                              takibi kapalı (PX4_GZ_NO_FOLLOW=1), pencere dünyanın genel bakış
#                              kamerasıyla açılır. Dünyayı yeniden üretmek: gz_worlds/make_iha_arena.py
#   GUI=1 VIZ=1 ./launch_all.sh → penceredeki uçak işaretçilerini de başlat (viz_trails.py: küre, 60 sn iz,
#                              zemine dikey çizgi; uav0 kırmızı, uav1 mavi; 5 Hz, yalnızca görsel).
#                              Varsayılan kapalı; GUI=1 olmadan çalışmaz (işaretçileri pencere çizer).
#                              Kamera: $SIM_DIR/cam.sh uav0|uav1|genel
#   LORA=1 CAM=T10 ./launch_all.sh → ek olarak kamera köprüsü + qr_online (/hedef_konum) + lora_relay
#                              (/hedef_konum_role; LoRa taklidi, varsayılan gecikme ~50 ms, kayıp %3) başlatır.
#                              CAM=T/T10/T15 gerekir; opt-in, varsayılan kapalı. Röle parametreleri LORA_ARGS
#                              ile: LORA=1 LORA_ARGS="--gecikme-ort 60 --kayip-orani 5" CAM=T10 ./launch_all.sh
#   YAKLASMA=1 (LORA=1 gerektirir) → uav1 yaklaşma düğümü (lora_yaklasma.py) de başlar: uav1 120 m Hold'da
#                              olunca /hedef_konum_role'ye göre hedefe yönelir, standoff'ta durur, yükselir, Hold.
#                              Parametreler YAKLASMA_ARGS ile. Opt-in, varsayılan kapalı.
#   CAM=W10 ./launch_all.sh  → BAP gerçek kamerası: RPi GS (IMX296) + 6 mm CS lens (hfov 45,4°), 1456×1088, 10 Hz,
#                              dik aşağı, Gauss gürültü + Brown distorsiyonu (gz_models_cam_hw/W_nadir_10, PX4 v1.17
#                              advanced_plane + kamera bloğu). WORLD verilmezse iha_arena_aruco (2 m ArUco, (−60,−60)).
#   ARUCO=1 CAM=W10 ./launch_all.sh → kamera köprüsü + gs_kamera.py (renkli sensör/Bayer taklidi) + bapp
#                              aruco_geolocator (BAPP, varsayılan ~/bapp; /bap/hedef_rapor 24 bayt + /hedef_konum JSON)
#                              + lora_relay.py --mod paket (/bap/hedef_rapor_role; LoRa ToA/duty/kayıp). YAKLASMA=1 ile
#                              uav1 lora_yaklasma.py --girdi paket (enlem/boylam → kendi EKF origin'i). PX4'e
#                              UXRCE_DDS_SYNCT=0 verilir (damgalar sim saatinde kalsın; kare damgasıyla aynı saat).
#                              Ek argümanlar: ARUCO_ARGS (geolocator), LORA_ARGS (röle), YAKLASMA_ARGS.
#                              ARUCO_EK_ARGS: YALNIZ keşif (uav0) geolocator'ına SONA eklenir (varsayılanları ezmeden;
#                              ör. --boresight-deg, --home-latlon, bias σ'ları — argparse'ta son değer geçerli).
#                              ARUCO_UAV1_EK: aynısının dalış İHA'sı (uav1) geolocator'ına karşılığı (ör. --methods pnp;
#                              varsayılan boş → uav1 geolocator davranışı değişmez).
#   GERCEKCI=1 (ARUCO=1 ile) → simin iyimser yanlarını kapatan hata kaynakları (2026-11-24; varsayılan KAPALI, değerler
#                              VARSAYIM — gerçek donanımda ölçülüp güncellenecek; test/aruco_tulpar_2026-11-24/sonuc.md):
#                              GERCEKCI_KAMERA=1  gs_kamera --gercekci (6 mm fıçı distorsiyonu, boresight 0,5/0,5/0,3°,
#                                                 bulanıklık σ 1 px, shot 8 / read 3 DN); bapp'e distorsiyonlu kalibrasyon
#                                                 (kalibrasyon/w_nadir_10_gercekci.json) verilir, boresight VERİLMEZ,
#                              GERCEKCI_GNSS=1    NavSat biası/gezinmesi/gürültüsü (gercekci_model.py; GERCEKCI_GNSS_ARGS),
#                              GERCEKCI_MAG=1     magnetometre sert demir kalıntısı (yöne bağlı yaw hatası),
#                              GERCEKCI_RUZGAR="vx vy"  dünya rüzgârı ENU [m/s] (varsayılan "-4 0": DOĞUDAN 4 m/s, pist/fırlatma
#                                                 yönüne karşı); "0 0" kapatır. Dünya kopyası gz_worlds/.gercekci_<dünya>.sdf.
#                                                 DİKKAT: gz LiftDrag rüzgârı yerdeki uçağa da uygular — yan rüzgâr yerdeki
#                                                 uçakları rüzgâra döndürür (2026-11-24 F2a: "3 3" ile uav1 −14,6°, uav0 −7,2°
#                                                 döndü → uav1 "pist yönü" denetimi kalkışı reddetti). Pist eksenine paralel tut.
#                              Alt düğmeler GERCEKCI=1'de varsayılan 1; tek tek 0 verilebilir ya da GERCEKCI olmadan açılabilir.
#                              Model kopyaları /tmp/iha_gercekci/ (kaynak modellere dokunulmaz). bapp raporlanan σ'sı için
#                              sim bias σ'ları VERİLMEZ (bapp gerçek uçak varsayılanları; yalnız --heading-beta0-deg).
#   SENARYO=senaryo.json (CAM=W10 ARUCO=1 ile) → görev senaryosu dünyası (2026-12-14): `python3 senaryo.py --tohum N
#                              --out senaryo.json` ile üretilen arama çemberi (halka) + çember içinde tohumlu rastgele
#                              ArUco; dünya gz_worlds/.senaryo_<ad>.sdf'ye üretilir (make_iha_arena.py --senaryo). Zemin
#                              dokulu (WORLD=iha_arena_gercek → ortofoto). Verilmezse davranış AYNI. Keşife yalnız
#                              senaryonun "gorev" bölümü verilmeli; "gercek" bölümü yalnız değerlendirme içindir.
#   GPU=1 ./launch_all.sh    → WSLg'de Windows GPU'su (Mesa D3D12; GPU_ADI=NVIDIA|AMD); varsayılan yazılım render.
#   Birleştirilebilir:  GUI=1 VIZ=1 WORLD=iha_arena ./launch_all.sh
#   ./launch_all.sh stop     → hepsini durdur
#
#   UAV0=tulpar ./launch_all.sh        → uav0 (tarama+tespit) Tulpar (gz_models_tulpar, PX4 4030); uav1 advanced_plane kalır.
#                              CAM verilmezse nocam/tulpar, CAM=T10 ile T10/tulpar (aşağı bakan 16 mm kamera), CAM=W10 ile
#                              W10/tulpar (BAP 6 mm; ARUCO=1 ile bapp zinciri, kamera kolu 0,30 0 0); CAM=1/T/T15 desteklenmez.
#                              UAV0 verilmezse (veya advanced_plane) davranış eskisiyle BİREBİR aynıdır (Adım 3, 2026-11-22).
#                              uav0'ın kalıcı PX4 parametreleri (rootfs/0/parameters*.bson) model değişince yedeklenip sıfırlanır
#                              (yedek/rootfs0_params_<tarih>/); işaret dosyası rootfs/0/.arac_modeli. RESET_UAV0_PARAMS=1 zorlar.
#
# Not: Orijinal server.config (GstCameraSystem yüklü) ile kameralı model ~1,4 GB/dk bellek sızdırıyor
#      (2026-10-29); CAM=1 bu yüzden kopya yapılandırmayı kullanır.
#      Konum değişkeni PX4_GZ_MODEL_POSE'dur; PX4_GZ_POSE PX4 tarafından okunmaz.
#      PX4 derlenmez; derleme gerekiyorsa önce: cd ~/PX4-Autopilot && make px4_sitl

SIM_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"   # depo kökü (eski: ~/iha_sim_v2 sabit)
PX4_DIR=${PX4_DIR:-~/PX4-Autopilot}
# ROS_DISTRO verilmemişse kurulu olanı seç: jazzy (24.04) varsa o, yoksa humble (22.04).
if [[ -z ${ROS_DISTRO:-} ]]; then
    [[ -d /opt/ros/jazzy ]] && ROS_DISTRO=jazzy || ROS_DISTRO=humble
fi
ROS_SETUP_FILE=/opt/ros/$ROS_DISTRO/setup.bash
ROS_WS=${ROS_WS:-~/ros2_ws}
# Jazzy: /opt/ros/jazzy/setup.bash gz_tools_vendor'ın `gz`'sini ve GZ_CONFIG_PATH'i öne koyar; orada sim8.yaml
# yok → `gz sim` "komut yok" der (2026-11-20). Sistem Harmonic yapılandırmasını öne al (ROS kaynaklansa da çalışsın).
export GZ_CONFIG_PATH=/usr/share/gz${GZ_CONFIG_PATH:+:$GZ_CONFIG_PATH}
# GPU=1: WSLg Mesa varsayılanı yazılım render (llvmpipe); D3D12 sürücüsü Windows GPU'sunu kullanır (sunucu kamerası +
# pencere). GPU_ADI: MESA_D3D12_DEFAULT_ADAPTER_NAME (varsayılan NVIDIA; bu laptopta RTX 4050 / Radeon 780M). 2026-11-20.
if [[ $GPU == 1 ]]; then
    export GALLIUM_DRIVER=d3d12 MESA_D3D12_DEFAULT_ADAPTER_NAME=${GPU_ADI:-NVIDIA}
fi
BAPP=${BAPP:-~/bapp}                                     # bapp deposu (aruco_geolocator düğümü, ARUCO=1)
PX4_BUILD=$PX4_DIR/build/px4_sitl_default
NOCAM_MODELS=$SIM_DIR/gz_models_nocam
# Araç modelleri (arac_modelleri.py ile aynı kural): UAV0=advanced_plane (varsayılan) | tulpar. uav1 her zaman advanced_plane.
UAV0=${UAV0:-advanced_plane}
UAV0_SIM_MODEL=gz_advanced_plane; UAV0_AUTOSTART=4008; UAV0_PX4_ENV=""
# ARUCO=1: aşağı bakan kameranın gövde (FRD) konumu [m] (arac_modelleri.kamera_kol_frd) ve düz uçuş yan kayması β₀ [°]
# (yaw izleyicisi, yalnız tanı). advanced_plane 2,7° (2026-11-20 ölçümü); Tulpar 4,4° (2026-11-24 F1, bapp heading_check:
# δ_hava +4,39 ± 0,42°, gerçek yaw hatası medyan 0,4°) → TULPAR_BETA0 ile değiştirilebilir.
UAV0_T_BODY_CAM="0.07 0 0.1"; UAV0_BETA0=2.7
case $UAV0 in
    advanced_plane) ;;
    tulpar)
        UAV0_SIM_MODEL=gz_tulpar; UAV0_AUTOSTART=4030
        UAV0_T_BODY_CAM="0.30 0 0"; UAV0_BETA0=${TULPAR_BETA0:-4.4}
        case ${CAM:-} in
            "") UAV0_VARYANT=nocam ;;
            T10) UAV0_VARYANT=T10 ;;
            W10) UAV0_VARYANT=W10 ;;   # BAP 6 mm (ARUCO=1); uav1 W_nadir_10 advanced_plane'i (kamikaze kamerası) kullanır
            *) echo "HATA: UAV0=tulpar yalnız CAM verilmeden (nocam), CAM=T10 veya CAM=W10 ile çalışır (CAM=$CAM desteklenmiyor)"; exit 1 ;;
        esac
        UAV0_MODELS=$SIM_DIR/gz_models_tulpar/$UAV0_VARYANT
        if [[ ! -f $UAV0_MODELS/tulpar/model.sdf ]]; then
            echo "HATA: model yok: $UAV0_MODELS/tulpar/model.sdf (python3 -I gz_models_tulpar/uret_model.py)"; exit 1
        fi
        UAV0_PX4_ENV="PX4_GZ_MODELS=$UAV0_MODELS"   # yalnız uav0 örneği için; uav1 genel PX4_GZ_MODELS'i kullanır
        ;;
    *) echo "HATA: UAV0=$UAV0 tanınmıyor (advanced_plane | tulpar)"; exit 1 ;;
esac
export UAV0_MODEL=$UAV0   # arac_modelleri.py (qr_online, viz_trails, gz_gercek_poz, cam.sh ...) aynı seçimi görür
CAM_BRIDGE_YAML=$SIM_DIR/camera_bridge.yaml
CAM_SERVER_CONFIG=$SIM_DIR/server_nogst.config   # PX4 gz_bridge/server.config kopyası, GstCameraSystem çıkarılmış
CAM_T_MODELS=$SIM_DIR/gz_models_cam_hw/T_nadir   # RPi GS Camera + 16 mm, 1456×1088, kamera dik aşağı
CAM_T15_MODELS=$SIM_DIR/gz_models_cam_hw/T_nadir_15   # T_nadir ile aynı, update_rate 15
CAM_T10_MODELS=$SIM_DIR/gz_models_cam_hw/T_nadir_10   # T_nadir ile aynı, update_rate 10
CAM_W10_MODELS=$SIM_DIR/gz_models_cam_hw/W_nadir_10   # BAP: 6 mm, dik aşağı, 10 Hz, gürültü + distorsiyon
PY_BAPP=${PY_BAPP:-$BAPP/.venv-ros/bin/python}         # OpenCV 5 + bap_geo (ARUCO=1 düğümleri)
# Raporlanan σ95'in ortak bias tabanı (bapp GeolocatorConfig.sigma_*_bias): bapp varsayılanı GERÇEK uçak (GNSS 1,5 m,
# yaw 2° …) → simde ~5 m σ95. Sim değerleri 6 sim koşusunun PX4 − gerçek poz biasından (bapp scripts/sim_replay.py, 2026-11-20);
# --heading-beta0-deg: advanced_plane düz uçuş yan kayması (bapp scripts/heading_check.py), yaw izleyicisi yalnız tanı.
GERCEKCI=${GERCEKCI:-0}
GERCEKCI_KAMERA=${GERCEKCI_KAMERA:-$GERCEKCI}; GERCEKCI_GNSS=${GERCEKCI_GNSS:-$GERCEKCI}; GERCEKCI_MAG=${GERCEKCI_MAG:-$GERCEKCI}
if [[ $GERCEKCI == 1 ]]; then GERCEKCI_RUZGAR=${GERCEKCI_RUZGAR:--4 0}; else GERCEKCI_RUZGAR=${GERCEKCI_RUZGAR:-0 0}; fi
ARUCO_KAMERA_JSON=$SIM_DIR/kalibrasyon/w_nadir_10_sim.json
if [[ $GERCEKCI_KAMERA == 1 ]]; then
    ARUCO_KAMERA_JSON=$SIM_DIR/kalibrasyon/w_nadir_10_gercekci.json
    GS_ARGS="--gercekci ${GS_ARGS:-}"
fi
if [[ $GERCEKCI == 1 ]]; then
    SIM_BIAS_ARGS=${SIM_BIAS_ARGS:---heading-beta0-deg $UAV0_BETA0}   # bapp gerçek uçak bias σ'ları (σ95 ~5 m)
fi
SIM_BIAS_ARGS=${SIM_BIAS_ARGS:---sigma-gnss-bias-m 0.3 --sigma-att-bias-deg 0.3 --sigma-yaw-bias-deg 0.5 --sigma-hag-bias-m 0.1 --heading-beta0-deg $UAV0_BETA0}
ARENA_WORLDS=$SIM_DIR/gz_worlds
VIZ_SCRIPT=$SIM_DIR/viz_trails.py
PGID_FILE=/tmp/iha_sim.pgids
LOG_MAX_BYTES=$((5 * 1024 * 1024))   # Log başına sınır; aşınca .1'e döner (tek yedek)

# UAV1_POSE: uav1'in doğma pozu (Gazebo ENU: x=Doğu, y=Kuzey, yaw 0 = Doğu'ya bakar). Yerden kalkış senaryosunda
# (2026-11-15) uav1 uzak bir üste doğar; aynı üs IHA_UAV1_SPAWN_NE="N,E" (ayrim.py) ve lora_yaklasma
# --kaynak-fark-n/-e ile de verilmelidir. Verilmezse eski konum.
UAV_POSES=("0,0,0.5,0,0,0" "${UAV1_POSE:--15,15,0.5,0,0,0}")   # uav0, uav1 (x,y,z,roll,pitch,yaw)

# stdin'i dosyaya yazar, LOG_MAX_BYTES aşılınca dosyayı .1'e taşır.
# read -n 4096: satır sonu gelmeyen akış (ör. pxh> istemi) belleği şişirmesin.
limit_log() {
    local file="$1" n=0 line
    : > "$file"
    while IFS= read -r -n 4096 line || [[ -n $line ]]; do
        printf '%s\n' "$line" >> "$file"
        if (( ++n % 100 == 0 )) && (( $(stat -c %s "$file") > LOG_MAX_BYTES )); then
            mv -f "$file" "$file.1"
        fi
    done
}
export -f limit_log
export LOG_MAX_BYTES

# Komutu yeni bir süreç grubunda başlatır; grup kimliği stop için kaydedilir.
start_bg() {
    setsid bash -c "$1" < /dev/null > /dev/null 2>&1 &
    echo $! >> "$PGID_FILE"
}

# Bu bölümdeki (GZ_PARTITION) gz sim süreçleri. Eski kalıp öldürmesi komut satırında "gz sim" geçen her süreci
# (çağıran kabuk, başka bölümdeki ayrı bir gz, ör. kalibrasyon) öldürüyordu (2026-11-20). Yalnız yürütülebilir
# dosyası ruby/gz olan ve GZ_PARTITION'ı bizimkiyle aynı süreçler seçilir.
gz_pids() {
    local p exe part
    for p in $(pgrep -f "gz sim"); do
        exe=$(readlink "/proc/$p/exe" 2>/dev/null) || continue
        [[ $exe == *ruby* || $exe == */gz || $exe == *gz-sim* ]] || continue
        part=$(tr '\0' '\n' < "/proc/$p/environ" 2>/dev/null | sed -n 's/^GZ_PARTITION=//p')
        [[ $part == "${GZ_PARTITION:-}" ]] && echo "$p"
    done
}

stop_all() {
    if [[ -f $PGID_FILE ]]; then
        while read -r pgid; do kill -- "-$pgid" 2>/dev/null; done < "$PGID_FILE"
        rm -f "$PGID_FILE"
    fi
    # Bu script dışında başlatılmış kalıntılar
    pkill -x px4 2>/dev/null
    pkill -x MicroXRCEAgent 2>/dev/null
    kill $(gz_pids) 2>/dev/null
    # Elle başlatılan yardımcı düğümler: qr_recorder.py / qr_online.py (ve qr_pass/qr_watch,
    # mavlink_takeoff, kamera köprüsü) PGID_FILE'a yazılmıyor ve px4/Agent/gz desenlerine
    # uymuyor → eski stop bunları yetim bırakıyordu (2026-10-31). Script adıyla hedefli öldür
    # (ERE; "launch_all.sh stop" komut satırına uymaz). Önce SIGTERM: kaydedici kuyruğunu
    # boşaltıp özetini, online özetini yazsın; 5 sn sonra kalanı zorla.
    local helper_pat='alan_tarama\.py|qr_recorder\.py|qr_online\.py|qr_pass\.py|qr_watch\.py|mavlink_takeoff\.py|camera_bridge\.yaml|kamikaze_bridge\.yaml|lora_relay\.py|lora_yaklasma\.py|yer_gorevi\.py|gs_kamera\.py|aruco_geolocator_node\.py|canli_kamera\.py|gz_gercek_poz\.py'
    pkill -f "$helper_pat" 2>/dev/null
    for _ in {1..5}; do pgrep -f "$helper_pat" > /dev/null || break; sleep 1; done
    pkill -9 -f "$helper_pat" 2>/dev/null
    # Bellek baskısı altındaki gz sunucusu SIGTERM'e geç yanıt verebilir; 15 sn bekle, sonra zorla.
    for _ in {1..15}; do
        pgrep -x px4 > /dev/null || [[ -n $(gz_pids) ]] || pgrep -x MicroXRCEAgent > /dev/null || return 0
        sleep 1
    done
    pkill -9 -x px4 2>/dev/null
    pkill -9 -x MicroXRCEAgent 2>/dev/null
    kill -9 $(gz_pids) 2>/dev/null
    sleep 1
}

# Log'da (veya döndürülmüş yedeğinde) desen çıkana kadar en fazla $3 sn bekler.
wait_for() {
    local file="$1" pattern="$2" timeout="$3" t=0
    until grep -qs "$pattern" "$file" "$file.1"; do
        (( t++ >= timeout )) && return 1
        sleep 1
    done
}

stop_all
if [[ $1 == stop ]]; then
    echo "Tüm süreçler durduruldu."
    exit 0
fi
rm -f /tmp/{dds,gz,gz_gui,viz_trails,px4_0,px4_1,gs_kamera,aruco_geolocator,gs_kamera_uav1,aruco_geolocator_uav1,kopru_uav1,lora_yaklasma}.log{,.1} /tmp/lora_yaklasma_sonuc.jsonl

# PX4'ün px4-rc.gzsim'deki ortamı: gz_env.sh model/world/plugin yollarını ayarlar.
source "$PX4_BUILD/rootfs/gz_env.sh"
if [[ $CAM == W10 ]]; then
    models=$CAM_W10_MODELS
    if [[ ! -f $models/advanced_plane/model.sdf ]]; then
        echo "HATA: model yok: $models/advanced_plane/model.sdf"
        exit 1
    fi
    export PX4_GZ_MODELS=$models
    WORLD=${WORLD:-iha_arena_aruco}
    echo "Model: 6 mm, aşağı bakan kamera (W_nadir_10) — $PX4_GZ_MODELS"
    export GZ_SIM_SERVER_CONFIG_PATH=$CAM_SERVER_CONFIG
    echo "Sunucu yapılandırması: $GZ_SIM_SERVER_CONFIG_PATH (GstCameraSystem yok)"
elif [[ $CAM == 1 || $CAM == T || $CAM == T15 || $CAM == T10 ]]; then
    if [[ $CAM == T || $CAM == T15 || $CAM == T10 ]]; then
        models=$CAM_T_MODELS
        [[ $CAM == T15 ]] && models=$CAM_T15_MODELS
        [[ $CAM == T10 ]] && models=$CAM_T10_MODELS
        if [[ ! -f $models/advanced_plane/model.sdf ]]; then
            echo "HATA: model yok: $models/advanced_plane/model.sdf"
            exit 1
        fi
        export PX4_GZ_MODELS=$models
        # iha_arena = özgün gri zemin (varsayılan); iha_arena_v2 = dokulu zemin (make_iha_arena.py --zemin dokulu).
        if [[ -n $WORLD && $WORLD != iha_arena && $WORLD != iha_arena_v2 && $WORLD != iha_arena_gercek ]]; then
            echo "  UYARI: CAM=$CAM yalnızca iha_arena / iha_arena_v2 / iha_arena_gercek ile çalışır (QR hedefi); WORLD=$WORLD yok sayıldı"
            WORLD=iha_arena
        fi
        WORLD=${WORLD:-iha_arena}
        echo "Model: 16 mm, aşağı bakan kamera ($(basename "$models")) — $PX4_GZ_MODELS"
    else
        echo "Model: orijinal (kameralı) — $PX4_GZ_MODELS"
    fi
    # GstCameraSystem yüklüyken sunucu kare başına ~1 RGB kare sızdırıyor (2026-10-29/30); kopyada bu satır yok.
    if [[ ! -f $CAM_SERVER_CONFIG ]]; then
        echo "HATA: sunucu yapılandırması yok: $CAM_SERVER_CONFIG"
        exit 1
    fi
    export GZ_SIM_SERVER_CONFIG_PATH=$CAM_SERVER_CONFIG
    echo "Sunucu yapılandırması: $GZ_SIM_SERVER_CONFIG_PATH (GstCameraSystem yok)"
else
    # px4-rc.gzsim çalışan bir dünya bulunca gz_env.sh'i yeniden yüklemez,
    # spawn için bu PX4_GZ_MODELS değerini kullanır.
    export PX4_GZ_MODELS=$NOCAM_MODELS
    echo "Model: kamerasız kopya — $PX4_GZ_MODELS"
fi

# GERCEKCI_GNSS / GERCEKCI_MAG: seçili model klasörlerinin sensör gürültülü kopyaları (kaynak modeller değişmez)
if [[ $GERCEKCI_GNSS == 1 || $GERCEKCI_MAG == 1 ]]; then
    gm_args="${GERCEKCI_GNSS_ARGS:-}"
    [[ $GERCEKCI_GNSS != 1 ]] && gm_args="$gm_args --gnss-yok"
    [[ $GERCEKCI_MAG != 1 ]] && gm_args="$gm_args --mag-yok"
    rm -rf /tmp/iha_gercekci && mkdir -p /tmp/iha_gercekci
    python3 "$SIM_DIR/gercekci_model.py" "$PX4_GZ_MODELS" /tmp/iha_gercekci/genel $gm_args || exit 1
    export PX4_GZ_MODELS=/tmp/iha_gercekci/genel
    if [[ -n ${UAV0_MODELS:-} ]]; then
        python3 "$SIM_DIR/gercekci_model.py" "$UAV0_MODELS" /tmp/iha_gercekci/uav0 $gm_args || exit 1
        UAV0_PX4_ENV="PX4_GZ_MODELS=/tmp/iha_gercekci/uav0"
    fi
    echo "Gerçekçilik: GNSS $GERCEKCI_GNSS, mag $GERCEKCI_MAG → modeller /tmp/iha_gercekci/ ($gm_args)"
fi
if [[ -n $WORLD && $WORLD != default ]]; then
    WORLD_FILE=$ARENA_WORLDS/$WORLD.sdf
    if [[ ! -f $WORLD_FILE ]]; then
        echo "HATA: dünya dosyası yok: $WORLD_FILE"
        exit 1
    fi
    export GZ_SIM_RESOURCE_PATH=$GZ_SIM_RESOURCE_PATH:$ARENA_WORLDS
    export PX4_GZ_NO_FOLLOW=1   # px4-rc.gzsim pencere kamerasını uçağa kilitlemesin
else
    WORLD_FILE=$PX4_GZ_WORLDS/default.sdf
fi
# SENARYO=<senaryo.json> (senaryo.py, 2026-12-14): arama çemberi + tohumlu ArUco dünyası üretilir ve O kullanılır
# (gz_worlds/.senaryo_<json adı>.sdf, git'e girmez; doku yolları göreli). WORLD=iha_arena_gercek → ortofoto zemin
# (--gercekci); başka WORLD yok sayılır. Dünya adı "default" kalır. SENARYO verilmezse davranış AYNI.
if [[ -n ${SENARYO:-} ]]; then
    if [[ ! -f $SENARYO ]]; then
        echo "HATA: senaryo dosyası yok: $SENARYO"
        exit 1
    fi
    [[ $CAM != W10 ]] && echo "  UYARI: SENARYO ArUco hedefli dünya üretir; ArUco tespiti için CAM=W10 gerekir (CAM=${CAM:-yok})"
    sn_args=""
    [[ ${WORLD:-} == iha_arena_gercek ]] && sn_args="--gercekci"
    WORLD_FILE=$ARENA_WORLDS/.senaryo_$(basename "$SENARYO" .json).sdf
    if ! python3 "$ARENA_WORLDS/make_iha_arena.py" --senaryo "$SENARYO" $sn_args --out "$WORLD_FILE" > /tmp/senaryo_dunya.log 2>&1; then
        echo "HATA: senaryo dünyası üretilemedi (/tmp/senaryo_dunya.log)"
        exit 1
    fi
    export GZ_SIM_RESOURCE_PATH=$GZ_SIM_RESOURCE_PATH:$ARENA_WORLDS
    export PX4_GZ_NO_FOLLOW=1
    echo "Senaryo: $SENARYO${sn_args:+ ($sn_args)} → $WORLD_FILE"
fi
# GERCEKCI_RUZGAR: dünyaya sabit rüzgâr (<wind>; gz LiftDrag/AdvancedLiftDrag bağıl hava hızını buna göre hesaplar).
# Kopya aynı klasörde (dokular göreli yolla bulunsun), gizli dosya; kaynak dünya değişmez.
if [[ $GERCEKCI_RUZGAR != "0 0" ]]; then
    read -r rz_x rz_y <<< "$GERCEKCI_RUZGAR"
    rz_file=$(dirname "$WORLD_FILE")/.gercekci_$(basename "$WORLD_FILE")
    python3 - "$WORLD_FILE" "$rz_file" "$rz_x" "$rz_y" <<'PYEOF' || exit 1
import re, sys
src, dst, vx, vy = sys.argv[1:5]
w = re.sub(r"<wind>.*?</wind>", "", open(src, encoding="utf-8").read(), flags=re.S)
w = re.sub(r'(<world name="[^"]*">)', rf"\1\n    <wind><linear_velocity>{vx} {vy} 0</linear_velocity></wind>", w, count=1)
open(dst, "w", encoding="utf-8").write(w)
PYEOF
    WORLD_FILE=$rz_file
    echo "Gerçekçilik: rüzgâr ENU ($rz_x, $rz_y) m/s"
fi
GZ_WORLD_NAME=$(sed -n 's/.*<world name="\([^"]*\)".*/\1/p' "$WORLD_FILE" | head -1)
echo "Dünya: $WORLD_FILE (ad: $GZ_WORLD_NAME)"

echo "[1/4] DDS Agent başlatılıyor..."
start_bg "MicroXRCEAgent udp4 -p 8888 2>&1 | limit_log /tmp/dds.log"

echo "[2/4] Gazebo sunucusu başlatılıyor$([[ $GUI == 1 ]] && echo " + pencere" || echo " (pencere yok)")..."
start_bg "gz sim --verbose=1 -r -s '$WORLD_FILE' 2>&1 | limit_log /tmp/gz.log"
for _ in {1..30}; do
    gz topic -l 2>/dev/null | grep -q "^/world/$GZ_WORLD_NAME/clock" && break
    sleep 1
done
if [[ $GUI == 1 ]]; then
    # Yalnızca arayüz; sunucuyla aynı ortam (gz_env.sh + PX4_GZ_MODELS), çalışan dünyaya bağlanır
    start_bg "gz sim -g 2>&1 | limit_log /tmp/gz_gui.log"
fi
if [[ $VIZ == 1 ]]; then
    if [[ $GUI == 1 ]]; then
        # İşaretçileri pencerenin MarkerManager'ı çizer; pencere hazır olana kadar istekler yanıtsız kalır
        echo "      + uçak işaretçileri (viz_trails.py)"
        start_bg "python3 -u '$VIZ_SCRIPT' --world '$GZ_WORLD_NAME' 2>&1 | limit_log /tmp/viz_trails.log"
    else
        echo "  UYARI: VIZ=1 için GUI=1 gerekli; işaretçiler başlatılmadı"
    fi
fi

# Kabuk açmadan (-d) çalışır; stdin gerekmez, pxh> istemi dönmez.
# ARUCO=1: DDS damgaları PX4 saatinde (= gz sim saati) kalsın; SYNCT=1'de ajan duvar saatine kaydırılır ve
# RTF < 1'de kare damgasıyla (sim saati) arasındaki fark büyür (CLAUDE.md "timestamp_sample 1–2 s geride").
PX4_EXTRA_ENV=""
[[ $ARUCO == 1 ]] && PX4_EXTRA_ENV="PX4_PARAM_UXRCE_DDS_SYNCT=0"
# Simülatör kaynaklı EKF hataları (2026-11-20 ölçümü, docs/aruco_sim.md; SIM_EKF_DUZELT=0 ile kapatılır):
#  - gz NavSat gecikmesiz, PX4 EKF2_GPS_DELAY 110 ms varsayıyor → konum gerçeğin ~100 ms önünde (15 m/s'de 1,3–1,5 m).
#  - Magnetometre: PX4 gz_bridge'in eksen eşlemesi gz-sim 8.15 çıktısıyla tutarsız (yöne bağlı ±10° yaw, ±4° tilt);
#    düzeltme PX4 kaynağında: px4_yamalar/gz_bridge_magnetometre.patch (uygulanmadan bu ortam eksik). Sapma
#    PX4'ün WMM tablosundan (EKF2_DECL_TYPE 3, varsayılan); gz alanı +2,68°, WMM +3,41° → ~0,7° gerçekçi kalıntı.
#    DECL_TYPE açıkça verilir: önceki bir koşunun parametre dosyasında (rootfs/<i>/parameters.bson) kalmasın.
if [[ ${SIM_EKF_DUZELT:-1} == 1 ]]; then
    PX4_EXTRA_ENV="$PX4_EXTRA_ENV PX4_PARAM_EKF2_GPS_DELAY=0 PX4_PARAM_EKF2_DECL_TYPE=3"
fi
# uav0 kalıcı parametreleri model değişince sıfırlanır: `param set-default` (airframe) kayıtlı değerleri ezmez, bir önceki
# modelin ayarları (ör. Tulpar'ın FW_LAUN_DETCN_ON=1'i) advanced_plane'e sızardı (2026-11-22'de yaşandı).
R0=$PX4_BUILD/rootfs/0
if [[ -d $R0 ]]; then
    onceki=$(cat "$R0/.arac_modeli" 2>/dev/null)
    if [[ ${RESET_UAV0_PARAMS:-0} == 1 || ( -n $onceki && $onceki != "$UAV0" ) || ( -z $onceki && $UAV0 != advanced_plane ) ]]; then
        if ls "$R0"/parameters*.bson >/dev/null 2>&1; then
            yd=$SIM_DIR/yedek/rootfs0_params_$(date +%Y-%m-%d_%H%M%S)
            mkdir -p "$yd" && cp -a "$R0"/parameters*.bson "$yd"/ && rm -f "$R0"/parameters*.bson
            echo "uav0 parametreleri yedeklendi ve sıfırlandı (${onceki:-işaretsiz} → $UAV0): $yd"
        fi
    fi
    echo "$UAV0" > "$R0/.arac_modeli"
fi
if [[ $UAV0 != advanced_plane ]]; then
    # kamera köprüsü yaml'ı: uav0 gz adı seçili modele göre (varsayılan yolda dosya olduğu gibi kullanılır)
    CAM_BRIDGE_YAML=/tmp/iha_camera_bridge.yaml
    python3 "$SIM_DIR/arac_modelleri.py" yaml "$SIM_DIR/camera_bridge.yaml" "$CAM_BRIDGE_YAML"
fi
for i in 0 1; do
    echo "[$((i + 3))/4] PX4 instance $i başlatılıyor (konum ${UAV_POSES[$i]})..."
    if [[ $i == 0 ]]; then inst_env=$UAV0_PX4_ENV; sim_model=$UAV0_SIM_MODEL; autostart=$UAV0_AUTOSTART
    else inst_env=""; sim_model=gz_advanced_plane; autostart=4008; fi
    start_bg "cd $PX4_DIR && env $PX4_EXTRA_ENV PX4_SIM_MODEL=$sim_model PX4_SYS_AUTOSTART=$autostart ${inst_env:+$inst_env }PX4_GZ_WORLD=$GZ_WORLD_NAME PX4_GZ_MODEL_POSE='${UAV_POSES[$i]}' $PX4_BUILD/bin/px4 -d -i $i 2>&1 | limit_log /tmp/px4_$i.log"
    wait_for /tmp/px4_$i.log "Startup script returned successfully" 60 \
        || echo "  UYARI: PX4-$i 60 sn içinde başlangıç betiğini bitirmedi"
done

echo "Kontrol ediliyor..."
# "Ready for takeoff" QGC bağlanmadan gelmez (No connection to the GCS); burada
# başlangıç betiğinin bittiği ve DDS topic'lerinin ROS 2'de göründüğü doğrulanır.
status=0
for i in 0 1; do
    if grep -qs "Startup script returned successfully" /tmp/px4_$i.log /tmp/px4_$i.log.1; then
        echo "  PX4-$i: başlangıç betiği tamamlandı"
    else
        echo "  PX4-$i: başlangıç betiği TAMAMLANMADI"
        status=1
    fi
done

source "$ROS_SETUP_FILE"
source "$ROS_WS/install/setup.bash"
# Başlangıç betiği DDS istemcisi topic'leri açmadan biter; 60 sn'ye kadar tekrar dene.
for ns in /fmu/out/ /px4_1/fmu/out/; do
    count=0
    for attempt in {1..6}; do
        count=$(ros2 topic list --no-daemon --spin-time 5 2>/dev/null | grep -c "^$ns")
        (( count > 0 )) && break
        sleep 5
    done
    if (( count > 0 )); then
        echo "  $ns: $count topic görünüyor"
    else
        echo "  $ns: topic YOK"
        status=1
    fi
done

# LoRa röle + çevrimiçi QR (opt-in, LORA=1; varsayılan kapalı → davranış değişmez). CAM=T* (aşağı bakan
# kamera) gerekir. Kamera köprüsü + qr_online (/hedef_konum) + lora_relay (/hedef_konum_role) birlikte
# başlar; üçü de start_bg ile PGID_FILE'a yazılır (stop temizler). ROS yukarıda source edildi.
# Röle parametreleri LORA_ARGS ile: LORA=1 LORA_ARGS="--gecikme-ort 60 --kayip-orani 5" ...
if [[ $LORA == 1 ]]; then
    if [[ $CAM != T && $CAM != T10 && $CAM != T15 ]]; then
        echo "  UYARI: LORA=1 için CAM=T/T10/T15 gerekir (aşağı bakan kamera); röle başlatılmadı"
    else
        echo "[LoRa] kamera köprüsü + qr_online + lora_relay başlatılıyor..."
        ROS_SETUP="source $ROS_SETUP_FILE && source $ROS_WS/install/setup.bash"
        mkdir -p /tmp/qr_online_log
        start_bg "$ROS_SETUP && ros2 run ros_gz_bridge parameter_bridge --ros-args \
            -p config_file:=$CAM_BRIDGE_YAML \
            -p qos_overrides./uav0/camera/image.publisher.reliability:=best_effort \
            -p qos_overrides./uav0/camera/image.publisher.depth:=5 \
            -p qos_overrides./uav0/camera/camera_info.publisher.reliability:=best_effort \
            -p qos_overrides./uav0/camera/camera_info.publisher.depth:=5 2>&1 | limit_log /tmp/kopru.log"
        start_bg "$ROS_SETUP && cd $SIM_DIR && python3 -u qr_online.py --log /tmp/qr_online_log 2>&1 | limit_log /tmp/qr_online.log"
        start_bg "$ROS_SETUP && cd $SIM_DIR && python3 -u lora_relay.py ${LORA_ARGS:-} 2>&1 | limit_log /tmp/lora_relay.log"
        echo "      /hedef_konum → /hedef_konum_role (varsayılan gecikme ~50 ms, kayıp %3); loglar /tmp/{kopru,qr_online,lora_relay}.log"
        # YAKLASMA=1 (LORA=1 gerektirir): uav1 yaklaşma düğümü. uav1 120 m Hold'da olunca /hedef_konum_role'ye
        # göre yönelir; düğüm uav1 hazır olana kadar bekler. Parametreler YAKLASMA_ARGS ile.
        if [[ $YAKLASMA == 1 ]]; then
            start_bg "$ROS_SETUP && cd $SIM_DIR && python3 -u lora_yaklasma.py --uav 1 --sonuc /tmp/lora_yaklasma_sonuc.jsonl ${YAKLASMA_ARGS:-} 2>&1 | limit_log /tmp/lora_yaklasma.log"
            echo "      + uav1 yaklaşma düğümü (lora_yaklasma.py); log /tmp/lora_yaklasma.log, sonuç /tmp/lora_yaklasma_sonuc.jsonl"
        fi
    fi
fi
# ArUco zinciri (ARUCO=1, CAM=W10): kamera köprüsü → gs_kamera (Bayer) → bapp aruco_geolocator → lora_relay (paket)
# [→ lora_yaklasma --girdi paket, YAKLASMA=1]. LORA=1 (QR zinciri) ile birlikte kullanılmaz.
if [[ $ARUCO == 1 ]]; then
    if [[ $CAM != W10 ]]; then
        echo "  UYARI: ARUCO=1 için CAM=W10 gerekir; ArUco zinciri başlatılmadı"
    elif [[ ! -f $BAPP/bap_ros/aruco_geolocator_node.py || ! -x $PY_BAPP ]]; then
        echo "  HATA: bapp bulunamadı ($BAPP/bap_ros/aruco_geolocator_node.py, $PY_BAPP)"; status=1
    else
        echo "[ArUco] kamera köprüsü + gs_kamera + aruco_geolocator + lora_relay (paket) başlatılıyor..."
        ROS_SETUP="source $ROS_SETUP_FILE && source $ROS_WS/install/setup.bash"
        rm -rf /tmp/aruco_log && mkdir -p /tmp/aruco_log
        start_bg "$ROS_SETUP && ros2 run ros_gz_bridge parameter_bridge --ros-args \
            -p config_file:=$CAM_BRIDGE_YAML \
            -p qos_overrides./uav0/camera/image.publisher.reliability:=best_effort \
            -p qos_overrides./uav0/camera/image.publisher.depth:=5 \
            -p qos_overrides./uav0/camera/camera_info.publisher.reliability:=best_effort \
            -p qos_overrides./uav0/camera/camera_info.publisher.depth:=5 2>&1 | limit_log /tmp/kopru.log"
        start_bg "$ROS_SETUP && cd $SIM_DIR && $PY_BAPP -u gs_kamera.py ${GS_ARGS:-} 2>&1 | limit_log /tmp/gs_kamera.log"
        start_bg "$ROS_SETUP && $PY_BAPP -u $BAPP/bap_ros/aruco_geolocator_node.py --log /tmp/aruco_log \
            --t-body-cam $UAV0_T_BODY_CAM ${ARUCO_ARGS:---corner-sensor color --camera-json $ARUCO_KAMERA_JSON $SIM_BIAS_ARGS} \
            ${ARUCO_EK_ARGS:-} 2>&1 | limit_log /tmp/aruco_geolocator.log"
        start_bg "$ROS_SETUP && cd $SIM_DIR && $PY_BAPP -u lora_relay.py --mod paket ${LORA_ARGS:-} 2>&1 | limit_log /tmp/lora_relay.log"
        echo "      loglar /tmp/{kopru,gs_kamera,aruco_geolocator,lora_relay}.log, kare günlüğü /tmp/aruco_log/"
        if [[ $YAKLASMA == 1 ]]; then
            # Kamikaze kamerası (uav1, ileri 15° aşağı) → gs_kamera → aruco_geolocator (2. örnek): dalışta marker okuma.
            # Okuma dalış hedefini DEĞİŞTİRMEZ (hedef = LoRa raporu); /bap/uav1/okuma'yı lora_yaklasma kaydeder.
            rm -rf /tmp/aruco_log_uav1 && mkdir -p /tmp/aruco_log_uav1
            start_bg "$ROS_SETUP && ros2 run ros_gz_bridge parameter_bridge --ros-args -r __node:=kamikaze_bridge \
                -p config_file:=$SIM_DIR/kamikaze_bridge.yaml \
                -p qos_overrides./uav1/camera/image.publisher.reliability:=best_effort \
                -p qos_overrides./uav1/camera/image.publisher.depth:=5 \
                -p qos_overrides./uav1/camera/camera_info.publisher.reliability:=best_effort \
                -p qos_overrides./uav1/camera/camera_info.publisher.depth:=5 2>&1 | limit_log /tmp/kopru_uav1.log"
            start_bg "$ROS_SETUP && cd $SIM_DIR && $PY_BAPP -u gs_kamera.py --giris /uav1/camera/image \
                --info /uav1/camera/camera_info --cikis /uav1/camera/image_gs --info-cikis /uav1/camera/camera_info_gs \
                --ad gs_kamera_uav1 ${GS_ARGS:-} 2>&1 | limit_log /tmp/gs_kamera_uav1.log"
            start_bg "$ROS_SETUP && $PY_BAPP -u $BAPP/bap_ros/aruco_geolocator_node.py --log /tmp/aruco_log_uav1 \
                --image /uav1/camera/image_gs --camera-info /uav1/camera/camera_info_gs --fmu /px4_1/fmu \
                --mount-deg 75 0 0 --t-body-cam 0.5 0 0 --report-topic /bap/uav1/hedef_rapor --json-topic /bap/uav1/okuma \
                ${ARUCO_UAV1_ARGS:---corner-sensor color --camera-json $ARUCO_KAMERA_JSON $SIM_BIAS_ARGS} \
                ${ARUCO_UAV1_EK:-} \
                --node-name aruco_geolocator_uav1 2>&1 | limit_log /tmp/aruco_geolocator_uav1.log"
            echo "      + uav1 kamera (ileri 15° aşağı) → gs_kamera → aruco_geolocator (uav1); log /tmp/aruco_geolocator_uav1.log"
            start_bg "$ROS_SETUP && cd $SIM_DIR && BAPP=$BAPP $PY_BAPP -u lora_yaklasma.py --uav 1 --girdi paket \
                --sonuc /tmp/lora_yaklasma_sonuc.jsonl ${YAKLASMA_ARGS:-} 2>&1 | limit_log /tmp/lora_yaklasma.log"
            echo "      + uav1 yaklaşma düğümü (lora_yaklasma.py --girdi paket); log /tmp/lora_yaklasma.log"
        fi
    fi
fi
if [[ $YAKLASMA == 1 && $LORA != 1 && $ARUCO != 1 ]]; then
    echo "  UYARI: YAKLASMA=1 için LORA=1 gerekir; yaklaşma düğümü başlatılmadı"
fi

echo ""
echo "Log dosyaları: /tmp/dds.log | /tmp/gz.log$([[ $GUI == 1 ]] && echo " | /tmp/gz_gui.log")$([[ $GUI == 1 && $VIZ == 1 ]] && echo " | /tmp/viz_trails.log")$([[ $LORA == 1 ]] && echo " | /tmp/kopru.log | /tmp/qr_online.log | /tmp/lora_relay.log") | /tmp/px4_0.log | /tmp/px4_1.log  (sınır: $((LOG_MAX_BYTES / 1024 / 1024)) MB, yedek .1)"
echo "Durdurmak için: $0 stop"
echo "Sonraki adım: QGC'yi kendin aç, kalkış yap, sonra orbit node'u başlat."
exit $status
