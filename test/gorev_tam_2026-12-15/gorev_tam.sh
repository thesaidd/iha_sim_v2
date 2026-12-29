#!/bin/bash
# Tam BAP Görevi — Uzak arama çemberi + LoRa anında kalkışlı dalış İHA + dalışta ArUco okuma + eşzamanlı dönüş/iniş (2026-12-15)
#
# Görev çizelgesi (19 faz, gorev_durum.FAZLAR):
#   1. hazirlik          : keşif İHA (uav0 = Tulpar, RPi GS 6 mm dik aşağı) orijinde; dalış İHA (uav1 = advanced_plane,
#                          RPi GS 6 mm burunda 15° aşağı) uzak üste (N 200, E −950, pist 90°) yerde disarmed.
#   2. kesif_kalkis      : keşif İHA el fırlatma → 100 m Hold.
#   3. tarama            : keşife YALNIZ arama çemberi merkezi (enlem/boylam) + yarıçap (R = 100 m) verilir; çembere
#                          transit + 100 m'de şeritli tarama.
#   4. tespit            : bapp aruco_geolocator yerdeki tohumlu rastgele 2×2 m ArUco (DICT_4X4_50 id 0) işaretini
#                          okur, ray-cast + RLS füzyon ile enlem/boylam + kovaryans kestirir.
#   5. rapor_gonderildi  : 24 bayt TargetReport LoRa üzerinden (868 MHz g1, duty %1, Semtech ToA) dalış İHA'sına ulaşır.
#   6. kamikaze_kalkis   : LoRa'dan ilk paket ulaştığı AN dalış İHA'sı yerde beklemeden planını doğrular, iniş görevini
#                          yükler ve pistten kalkar (--uav0-kaynak aninda).
#   7. kesif_cikis       : keşif İHA dalış koridorundan uzaklaşacak yönde (--kamikaze-us 200 -950) üsse yönlü çıkış yapar.
#   8. yaklasma          : dalış İHA'sı kalkış irtifasını geçip OFFBOARD yaklaşma hattına katılır; yaklaşma boyunca
#                          gelen yeni LoRa füzyon raporlarıyla hedef konumunu dinamik iyileştirir.
#   9. kesif_cember_disi : keşif İHA marker kestiriminden ≥ 250 m ve çember dışına çıkar.
#  10. dalis             : dalış İHA'sı canlı 4B trafik kapısını doğrulayıp A noktasından kararlı süzülme açısıyla dalar.
#  11. okuma             : dalış esnasında dalış İHA'sının burun kamerası (aruco_geolocator_uav1) ArUco marker'ı okur.
#  12. tirmanis          : 3B 20 m (@ ~15 m irtifa, öngörülü çökme korumalı) sınırında dalış bitirilir, 120 m'ye tırmanılır.
#  13. kesif_donus       : keşif İHA 160 m seyir irtifasında (dalış İHA'sından dikey + yatay ayrık) üssüne döner.
#  14. kamikaze_donus    : dalış İHA'sı 120 m güvenli irtifada engellerden ayrık rotayla kendi üssüne döner.
#  15. kesif_inis        : keşif İHA son yaklaşma ve iniş.
#  16. kesif_disarm      : keşif İHA kalktığı yerde disarmed.
#  17. kamikaze_inis     : dalış İHA'sı iniş deseni (LOITER_TO_ALT → LAND) ile pist ekseninde iniş.
#  18. kamikaze_disarm   : dalış İHA'sı kalktığı yerde disarmed.
#  19. tamam             : tüm görev çizelgesi eksiksiz tamamlandı.
#
# Kullanım:
#   GPU=1 TOHUM=1 bash test/gorev_tam_2026-12-15/gorev_tam.sh test/gorev_tam_2026-12-15/t1
#   GOR=1 GPU=1 TOHUM=1 bash test/gorev_tam_2026-12-15/gorev_tam.sh test/gorev_tam_2026-12-15/t1_gorsel
#
# 2026-12-16 ekleri:
#   HOLD_MERKEZ="0 300" (varsayılan): keşif kalkış Hold'u bu NED noktasına taşınır (mavlink_takeoff --hold-merkez);
#     rüzgârda PX4 kalkış turlaması 140 m direk D'ye 5,5 m yaklaşıyordu. HOLD_MERKEZ=yok → eski davranış.
#   IYILESTIRME=1 (GERCEKCI=1 ile): keşif geolocator'ına ölçülmüş boresight (BORESIGHT, 3 kalibrasyon uçuşu:
#     test/iyilestirme_2026-12-16/boresight_h2_k1_k2_rzsabit.json), ölçülmüş kalkış noktasıyla GNSS ofset düzeltmesi
#     (--home-latlon = senaryo "dunya.orijin", uav0 kalkış noktası) ve buna göre bias σ'ları (KESIF_SIGMA).
set -u
SIM=~/sim/iha_sim_v2
D=${1:?çıktı klasörü}; mkdir -p "$D"; D=$(cd "$D" && pwd); cd "$D"
HOLD_MERKEZ=${HOLD_MERKEZ:-0 300}; IYILESTIRME=${IYILESTIRME:-0}
YANAL=${YANAL:-1}   # IYILESTIRME=1 iken dalışta uav1 kendi kamerasıyla yanal düzeltme (1=açık varsayılan; 0=ölçüm temeli)
BORESIGHT=${BORESIGHT:-0.845 0.396 0.000}
KESIF_SIGMA=${KESIF_SIGMA:---sigma-gnss-bias-m 1.0 --sigma-att-bias-deg 0.45 --sigma-yaw-bias-deg 1.5 --sigma-hag-bias-m 1.0}
GOR=${GOR:-0}; GPU=${GPU:-1}; KAPAT=${KAPAT:-$([[ $GOR == 1 ]] && echo 0 || echo 1)}; PANEL=${PANEL:-1}
TOHUM=${TOHUM:-1}
RD=${ROS_DISTRO:-$([ -d /opt/ros/jazzy ] && echo jazzy || echo humble)}  # bu makine (Humble) icin yerel uyarlama
export PX4_DURUM_HAM=${PX4_DURUM_HAM:-1}  # yerel: ros2_ws px4_msgs PX4 ile uyusmuyor (vehicle_status 87!=88) -> ham CDR nav_state okuyucu
ROS="source /opt/ros/$RD/setup.bash && source $HOME/ros2_ws/install/setup.bash"
PY=$HOME/bapp/.venv-ros/bin/python
export UAV0=tulpar UAV0_MODEL=tulpar
export UAV1_POSE="-950,200,0.5,0,0,0"          # Gazebo ENU, yaw 0 → NED 90° (advanced_plane pist kısıtı)
export IHA_UAV1_SPAWN_NE="200,-950"            # ayrim.py: uav1 doğma noktası (uav0 NED)
US_ARGS="--kaynak-fark-n 200 --kaynak-fark-e -950 --pist-yonu 90"
OLAY=$D/olaylar.jsonl
rm -f "$OLAY" durum.json sonuc.jsonl tarama_sonuc.jsonl tarama.done tarama.abort abort kesif_inis.json DURUM
rm -f /tmp/lora_yaklasma_sonuc.jsonl /tmp/lora_yaklasma.log /tmp/lora_yaklasma.log.1 /tmp/kesif_inis.abort

faz() {   # faz <ad> <açıklama>
    local a=${2//\\/\\\\}; a=${a//\"/\\\"}   # JSON kaçışı (açıklamada tırnak olabilir: "sonuc": ...)
    printf '{"t": %s, "faz": "%s", "aciklama": "%s", "kaynak": "gorev_tam.sh"}\n' "$(date +%s.%N)" "$1" "$a" >> "$OLAY"
    echo "$(date +%T) [$1] $2"
}

bitir() {   # bitir <DURUM>
    echo "$1" > DURUM
    sleep 3
    rm -rf aruco_log aruco_log_uav1
    cp -r /tmp/aruco_log /tmp/aruco_log_uav1 . 2>/dev/null
    if [[ -f aruco_log/gercek_poz.csv && -d aruco_log_uav1 ]]; then
        cp aruco_log/gercek_poz.csv aruco_log_uav1/gercek_poz.csv 2>/dev/null
    fi
    cp /tmp/lora_yaklasma_sonuc.jsonl sonuc.jsonl 2>/dev/null
    cp /tmp/{aruco_geolocator,aruco_geolocator_uav1,gs_kamera,gs_kamera_uav1,lora_relay,lora_yaklasma,px4_0,px4_1,senaryo_dunya}.log . 2>/dev/null
    printf '{"hold_merkez": "%s", "iyilestirme": %s, "aruco_ek": "%s", "yaklasma_ek": "%s", "gercekci": "%s"}\n' "$HOLD_MERKEZ" "$IYILESTIRME" "$ARUCO_EK" "$YAKLASMA_EK" "${GERCEKCI:-0}" > ayarlar_gorev.json
    kill $(pgrep -f "[g]z_gercek_poz.py") $(pgrep -f "[r]tf_kayit.py") 2>/dev/null
    if [[ $KAPAT == 1 ]]; then
        kill $(pgrep -f "[g]orev_durum.py") $(pgrep -f "[g]orev_paneli.py") $(pgrep -f "[c]anli_kamera.py") 2>/dev/null
        (cd $SIM && ./launch_all.sh stop) > kapatma.log 2>&1
    fi
    R=$HOME/PX4-Autopilot/build/px4_sitl_default/rootfs
    cp "$(ls -t $R/0/log/*/*.ulg | head -1)" uav0.ulg 2>/dev/null
    cp "$(ls -t $R/1/log/*/*.ulg | head -1)" uav1.ulg 2>/dev/null
    (cd $SIM && $PY test/gorev_demo_2026-11-24/degerlendir.py "$D" --senaryo "$D/senaryo.json" > "$D/degerlendirme.txt" 2>&1)
    (cd $SIM && $PY aruco_degerlendir.py --log "$D/aruco_log" --senaryo "$D/senaryo.json" --md "$D/aruco_degerlendirme.md" \
        > "$D/aruco_degerlendirme.txt" 2>&1)
    if [[ -f "$D/aruco_log_uav1/kareler.csv" ]]; then
        (cd $SIM && $PY aruco_degerlendir.py --log "$D/aruco_log_uav1" --model advanced_plane_1 --t-body-cam 0.5 0 0 \
            --senaryo "$D/senaryo.json" --md "$D/aruco_uav1_degerlendirme.md" > "$D/aruco_uav1_degerlendirme.txt" 2>&1)
    fi
    (cd $SIM && $PY test/gorev_tam_2026-12-15/degerlendir_tam.py "$D" --senaryo "$D/senaryo.json" \
        > "$D/tam_degerlendirme.txt" 2>&1)
    (cd $SIM && $PY test/gorev_tam_2026-12-15/iz_tam_ciz.py "$D" > "$D/iz_ciz.log" 2>&1)
    echo "$(date +%T) bitti: $1"
    exit 0
}

# 0) Senaryo üretimi: keşife yalnız "gorev" bölümü (lat, lon, R) verilir; "gercek" yalnız değerlendirme içindir
(cd $SIM && $PY senaryo.py --tohum "$TOHUM" --out "$D/senaryo.json") > senaryo.log 2>&1 \
    || { echo "senaryo üretilemedi (senaryo.log)"; echo "SENARYO YOK" > DURUM; exit 1; }
read GLAT GLON GR < <($PY -c "import json,sys; g=json.load(open(sys.argv[1]))['gorev']; print(g['lat'], g['lon'], g['yaricap_m'])" "$D/senaryo.json")
echo "görev: arama çemberi merkezi ($GLAT, $GLON), R=$GR m (tohum $TOHUM)"

ARUCO_EK=""
YAKLASMA_EK=""
ARUCO_UAV1_EK=""
if [[ $IYILESTIRME == 1 ]]; then
    [[ ${GERCEKCI:-0} == 1 ]] || echo "UYARI: IYILESTIRME=1 gerçekçi mod için ayarlandı (boresight GERCEKCI=1 kamerasına ait)"
    read HLAT HLON < <($PY -c "import json,sys; o=json.load(open(sys.argv[1]))['dunya']['orijin']; print(o['lat'], o['lon'])" "$D/senaryo.json")
    ARUCO_EK="--boresight-deg $BORESIGHT --home-latlon $HLAT $HLON $KESIF_SIGMA"
    echo "iyileştirme: keşif geolocator ek argümanları: $ARUCO_EK"
    # Dalış İHA'sının KENDİ kalkış noktası (UAV1_POSE gz ENU) → enlem/boylam: yaklaşma düğümü hedefin
    # enlem/boylamını yerel NED'e çevirirken EKF origin'indeki GNSS biasını giderir (2026-12-22, Aşama 2).
    read ULAT ULON < <(cd $SIM && $PY -c "
import json, sys
sys.path.insert(0, '.')
import senaryo as sn
o = json.load(open(sys.argv[1]))['dunya']['orijin']
e, n = [float(v) for v in sys.argv[2].split(',')[:2]]
la, lo, _ = sn.enu_latlon(e, n, 0.0, (o['lat'], o['lon'], o.get('alt_m', 0.0)))
print(repr(la), repr(lo))" "$D/senaryo.json" "$UAV1_POSE")
    # Aşama 2'nin kalanı (2026-12-23): dalışın son fazında uav1 KENDİ burun kamerası okumasıyla YANAL hat düzeltmesi
    # (kestirim uçağın kendi pozundan türediğinden GNSS biası kapalı çevrimde söner, Aşama 2 §4) + dalış İHA'sı
    # geolocator füzyonu PnP (kare-başı 0,46–0,68 m; ray-cast füzyonu t1_homeref'te 1,99 m ile güvenilmez ölçüldü).
    # Yalnız IYILESTIRME=1'de açılır; ideal mod ve launch_all.sh varsayılanı değişmez.
    # YANAL=0 → yalnız b1 düzeltmesi (yanal düzeltme kapalı), ölçüm temeli (before).
    YAKLASMA_EK="--home-latlon $ULAT $ULON"
    if [[ $YANAL == 1 ]]; then
        YAKLASMA_EK="$YAKLASMA_EK --yanal-duzeltme 1"
        ARUCO_UAV1_EK="--methods pnp"
    fi
    echo "iyileştirme: dalış yaklaşma düğümü ek argümanları: $YAKLASMA_EK (YANAL=$YANAL)"
    echo "iyileştirme: dalış İHA'sı geolocator ek argümanları: ${ARUCO_UAV1_EK:-(yok)}"
fi
HOLD_ARG=""
[[ $HOLD_MERKEZ != yok ]] && HOLD_ARG="--hold-merkez $HOLD_MERKEZ"

GORSEL_ENV=""
if [[ $GOR == 1 ]]; then
    GORSEL_ENV="GUI=1 VIZ=1"
    [[ $GPU == 1 ]] && GORSEL_ENV="$GORSEL_ENV GPU=1"
elif [[ $GPU == 1 ]]; then
    GORSEL_ENV="GPU=1"
fi

# Önceki koşulardan kalan görsel abonelikleri temizle (DDS kare iletimini korumak için)
kill $(pgrep -f "[g]orev_paneli.py") $(pgrep -f "[g]orev_durum.py") $(pgrep -f "[c]anli_kamera.py") 2>/dev/null
(cd $SIM && ./launch_all.sh stop) > kapatma0.log 2>&1

# Dalış İHA'sı: --uav0-kaynak aninda ile LoRa'dan ilk TargetReport ulaştığı AN yerde beklemeden kalkar!
(cd $SIM && env CAM=W10 ARUCO=1 YAKLASMA=1 SENARYO="$D/senaryo.json" ARUCO_EK_ARGS="$ARUCO_EK" ARUCO_UAV1_EK="$ARUCO_UAV1_EK" $GORSEL_ENV \
    YAKLASMA_ARGS="--profil dalis --alcalma-siniri 4.0 --baslangic yer $US_ARGS --guvenli-irtifa 120 \
                   --uav0-kaynak aninda --hedef-guncelle 1 --bekleme-asimi 1200 --abort-file $D/abort $YAKLASMA_EK" \
    ./launch_all.sh) > baslatma.log 2>&1
if ! grep -q "PX4-0: başlangıç betiği tamamlandı" baslatma.log || ! grep -q "PX4-1: başlangıç betiği tamamlandı" baslatma.log; then
    faz hata "başlatma başarısız (baslatma.log)"; bitir "BASLATMA BASARISIZ"
fi

setsid bash -c "$ROS && cd $SIM && exec python3 -u gorev_durum.py --olay-dosya $OLAY --durum-dosya $D/durum.json" \
    > gorev_durum.log 2>&1 < /dev/null &
setsid bash -c "source /opt/ros/$RD/setup.bash; cd $SIM && exec python3 -u gz_gercek_poz.py --out /tmp/aruco_log/gercek_poz.csv" \
    > gercek.log 2>&1 < /dev/null &
setsid bash -c "export GZ_CONFIG_PATH=/usr/share/gz; exec python3 -u $SIM/test/gorev_demo_2026-11-24/rtf_kayit.py $D/rtf.txt 5" \
    > rtf.log 2>&1 < /dev/null &
sleep 3
faz hazirlik "simülasyon hazır: keşif (Tulpar, uav0) orijinde, dalış İHA (uav1) üste (N 200, E −950); çember R $GR m ($GLAT, $GLON)"

if [[ $GOR == 1 ]]; then
    export GALLIUM_DRIVER=d3d12 MESA_D3D12_DEFAULT_ADAPTER_NAME=${GPU_ADI:-NVIDIA}
    if [[ $PANEL == 1 ]]; then
        setsid bash -c "$ROS && cd $SIM && exec $PY -u gorev_paneli.py --senaryo $D/senaryo.json --olcek 0.85" \
            > panel.log 2>&1 < /dev/null &
    else
        setsid bash -c "$ROS && cd $SIM && exec $PY -u canli_kamera.py --uav 0 --senaryo $D/senaryo.json" > canli_kamera.log 2>&1 < /dev/null &
        setsid bash -c "$ROS && cd $SIM && exec $PY -u canli_kamera.py --uav 1 --senaryo $D/senaryo.json" > canli_kamera_uav1.log 2>&1 < /dev/null &
    fi
    setsid bash -c "export GZ_CONFIG_PATH=/usr/share/gz; cd $SIM
        for i in \$(seq 1 60); do ./cam.sh uav0 > /dev/null 2>&1 && break; sleep 2; done
        until grep -q 'KALKIŞ KOMUTU' /tmp/lora_yaklasma.log 2>/dev/null; do sleep 1; done
        ./cam.sh uav1" > takip.log 2>&1 < /dev/null &
fi

# 1) Keşif İHA kalkışı (el fırlatma → 100 m Hold; --watch 20 sonrası 14540 kesif_inis'e bırakılır)
faz kesif_kalkis "keşif İHA el fırlatma → 100 m"
setsid bash -c "$ROS && cd $SIM && exec python3 -u mavlink_takeoff.py --uav 0 --el-firlatma --alt 100 $HOLD_ARG --watch 20" \
    > kalkis0.log 2>&1 < /dev/null &
for i in $(seq 1 60); do grep -q "Turlama başladı" kalkis0.log 2>/dev/null && break; sleep 5; done
grep -q "Turlama başladı" kalkis0.log || { faz hata "keşif İHA 100 m Hold'a çıkmadı (kalkis0.log)"; bitir "KALKIS YOK"; }
sleep 20

# 2) Keşif transit + tarama (tespit anında LoRa raporu gider → uav1 ANINDA kalkar; keşif dalış koridorundan uzaklaşır)
KAMERA_JSON=kalibrasyon/w_nadir_10_sim.json
[[ ${GERCEKCI:-0} == 1 ]] && KAMERA_JSON=kalibrasyon/w_nadir_10_gercekci.json
faz tarama "çembere transit + şeritli tarama, 100 m (R $GR m)"
setsid bash -c "$ROS && cd $SIM && exec python3 -u alan_tarama.py --alt 100 --serit-kamera $KAMERA_JSON --kenar-px 15 \
    --merkez-lat $GLAT --merkez-lon $GLON --daire $GR --uzatma 60 --icerik ARUCO-0 --koridor-yok \
    --kamikaze-us 200 -950 --olay-dosya $OLAY \
    --iz $D/tarama_iz.csv --done-file $D/tarama.done --abort-file $D/tarama.abort --result $D/tarama_sonuc.jsonl" \
    > tarama.log 2>&1 < /dev/null &
for i in $(seq 1 ${TARAMA_TIMEOUT_IT:-240}); do [ -f tarama.done ] && break; [ -f tarama.abort ] && break; sleep 3; done
[ -f tarama.done ] || { faz hata "tarama bitmedi"; bitir "TARAMA YOK"; }
if ! grep -q "tespit" tarama.done; then
    faz hata "tarama tespitsiz bitti ($(cat tarama.done))"
    bitir "TESPIT YOK"
fi

# 3) Eşzamanlı: Keşif İHA dönüş + iniş (160 m seyir, kamikaze koridorundan ayrık) || Dalış İHA dalış + okuma + dönüş + iniş
setsid bash -c "$ROS && cd $SIM && exec python3 -u kesif_inis.py --tarama-sonuc $D/tarama_sonuc.jsonl \
    --tirmanis seyir --yon-tercihi kisa --kamikaze-us 200 -950 \
    --olay-dosya $OLAY --sonuc $D/kesif_inis.json --abort-file $D/abort" \
    > kesif_inis.log 2>&1 < /dev/null &
KESIF_PID=$!

# İki aracın da iniş + disarm süreçlerinin tamamlanmasını bekle (en çok 10 dk)
KESIF_BITTI=0
KAMIKAZE_BITTI=0
for i in $(seq 1 200); do
    if ! kill -0 "$KESIF_PID" 2>/dev/null; then
        KESIF_BITTI=1
    fi
    if [[ -s /tmp/lora_yaklasma_sonuc.jsonl ]]; then
        KAMIKAZE_BITTI=1
    fi
    [[ $KESIF_BITTI == 1 && $KAMIKAZE_BITTI == 1 ]] && break
    sleep 3
done

wait "$KESIF_PID" 2>/dev/null
kesif_kod=$?

if [[ $kesif_kod != 0 ]]; then
    faz hata "keşif İHA inişi başarısız (kod $kesif_kod, kesif_inis.log)"
    bitir "KESIF INIS YOK"
fi
if ! grep -q '"sonuc": "indi"' /tmp/lora_yaklasma_sonuc.jsonl 2>/dev/null; then
    faz hata "dalış İHA görevi tamamlanmadı ($(grep -o '"sonuc": "[^"]*"' /tmp/lora_yaklasma_sonuc.jsonl 2>/dev/null))"
    bitir "DALIS IHA TAMAMLANMADI"
fi
OKUMA_N=$($PY -c "import json,sys; d=json.loads(open(sys.argv[1]).readlines()[-1]); print((d.get('okuma') or {}).get('n', 0))" /tmp/lora_yaklasma_sonuc.jsonl 2>/dev/null || echo 0)
if [[ ${OKUMA_N:-0} -le 0 ]]; then
    faz hata "dalış İHA dalış esnasında ArUco marker okumadı (okuma n=0)"
    bitir "DALISTA OKUMA YOK"
fi

sleep 2
faz tamam "görev çizelgesi eksiksiz tamamlandı: iki İHA da görevini bitirip kalktığı yere indi ve disarm oldu (dalış okuması: $OKUMA_N kare)"
bitir TAMAM
