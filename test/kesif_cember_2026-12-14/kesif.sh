#!/bin/bash
# Keşif görevi, uzak arama çemberi (2026-12-14): keşif İHA (uav0 = Tulpar, RPi GS + 6 mm aşağı bakan) el fırlatma →
# 100 m → keşife YALNIZ çember merkezi (enlem/boylam) + yarıçap verilir → çembere transit → çim biçme deseniyle tarama →
# bapp aruco_geolocator (piksel + PX4 pozu → enlem/boylam, füzyon) → 24 bayt TargetReport → lora_relay (868 MHz, duty %1)
# → tespitte çemberden üs yönüne çıkış → kalkış noktasına dönüş + iniş → disarm.
# Marker konumu senaryo.py ile tohumlu rastgele (çember içinde düzgün; senaryo.json "gercek" bölümünü yalnız
# değerlendirme ve görselleştirme okur). uav1 üste yerde, kullanılmaz (YAKLASMA verilmez).
# --koridor-yok: doğu kalkış koridoru eski düzen içindi (öteki araç orijin pistinde); burada öteki araç uzak üste.
# k1–k5 bu bayraksız uçtu (k4 transitte ~1,3 km dolambaç, bkz. ucussonuc.md); k4b ve sonrası bayraklı.
#
# Kullanım:
#   TOHUM=7 bash kesif.sh <çıktı>                 penceresiz doğrulama, sonunda sim kapatılır
#   GOR=1 GPU=1 TOHUM=7 bash kesif.sh <çıktı>     görsel: Gazebo penceresi (uav0 takip) + görev paneli (keşif kamerası,
#                                                  kuşbakışı harita, fazlar); sonunda sim AÇIK kalır (KAPAT=1 ile kapanır)
#   PANEL=0 → panel yerine yalnız canli_kamera.py (keşif kamerası penceresi)
set -u
SIM=~/sim/iha_sim_v2
D=${1:?çıktı klasörü}; mkdir -p "$D"; D=$(cd "$D" && pwd); cd "$D"
GOR=${GOR:-0}; GPU=${GPU:-0}; KAPAT=${KAPAT:-$([[ $GOR == 1 ]] && echo 0 || echo 1)}; PANEL=${PANEL:-1}
TOHUM=${TOHUM:?TOHUM gerekli (senaryo tohumu)}
ROS="source /opt/ros/jazzy/setup.bash && source $HOME/ros2_ws/install/setup.bash"
PY=$HOME/bapp/.venv-ros/bin/python
export UAV0=tulpar UAV0_MODEL=tulpar
export UAV1_POSE="-950,200,0.5,0,0,0"          # uav1 üste yerde (görev demosu düzeni; bu koşuda uçmaz)
export IHA_UAV1_SPAWN_NE="200,-950"
OLAY=$D/olaylar.jsonl
rm -f "$OLAY" durum.json tarama_sonuc.jsonl tarama.done tarama.abort abort kesif_inis.json DURUM

faz() {   # faz <ad> <açıklama>
    printf '{"t": %s, "faz": "%s", "aciklama": "%s", "kaynak": "kesif.sh"}\n' "$(date +%s.%N)" "$1" "$2" >> "$OLAY"
    echo "$(date +%T) [$1] $2"
}
bitir() {   # bitir <DURUM>
    echo "$1" > DURUM
    sleep 3
    cp -r /tmp/aruco_log . 2>/dev/null
    cp /tmp/{aruco_geolocator,gs_kamera,lora_relay,px4_0,px4_1,senaryo_dunya}.log . 2>/dev/null
    kill $(pgrep -f "[g]z_gercek_poz.py") $(pgrep -f "[r]tf_kayit.py") 2>/dev/null
    if [[ $KAPAT == 1 ]]; then
        kill $(pgrep -f "[g]orev_durum.py") $(pgrep -f "[g]orev_paneli.py") $(pgrep -f "[c]anli_kamera.py") 2>/dev/null
        (cd $SIM && ./launch_all.sh stop) > kapatma.log 2>&1
    fi
    R=$HOME/PX4-Autopilot/build/px4_sitl_default/rootfs
    cp "$(ls -t $R/0/log/*/*.ulg | head -1)" uav0.ulg 2>/dev/null
    (cd $SIM && $PY test/gorev_demo_2026-11-24/degerlendir.py "$D" --senaryo "$D/senaryo.json" > "$D/degerlendirme.txt" 2>&1)
    (cd $SIM && $PY aruco_degerlendir.py --log "$D/aruco_log" --senaryo "$D/senaryo.json" --md "$D/aruco_degerlendirme.md" \
        > "$D/aruco_degerlendirme.txt" 2>&1)
    echo "$(date +%T) bitti: $1"
    exit 0
}

# 0) Senaryo: çember (görev bilgisi) + tohumlu marker (gerçek)
(cd $SIM && $PY senaryo.py --tohum "$TOHUM" --out "$D/senaryo.json") > senaryo.log 2>&1 \
    || { echo "senaryo üretilemedi (senaryo.log)"; echo "SENARYO YOK" > DURUM; exit 1; }
# Keşife giden bilgi: YALNIZ gorev bölümü (lat, lon, yarıçap) — orkestratör geçirir, keşif senaryo dosyasını okumaz
read GLAT GLON GR < <($PY -c "import json,sys; g=json.load(open(sys.argv[1]))['gorev']; print(g['lat'], g['lon'], g['yaricap_m'])" "$D/senaryo.json")
echo "görev: çember merkezi $GLAT, $GLON  R $GR m (tohum $TOHUM)"

GORSEL_ENV=""
if [[ $GOR == 1 ]]; then
    GORSEL_ENV="GUI=1 VIZ=1"
    [[ $GPU == 1 ]] && GORSEL_ENV="$GORSEL_ENV GPU=1"
elif [[ $GPU == 1 ]]; then
    GORSEL_ENV="GPU=1"
fi
# Önceki görsel koşudan açık kalan panel / durum / kamera süreçleri (launch_all stop bunları kapatmaz): açık kalırlarsa
# aynı 4,7 MB görüntü konusuna abone olup DDS kare kaybına yol açar (2026-12-14 k3–k5: geolocator'a iletim %64→%22).
kill $(pgrep -f "[g]orev_paneli.py") $(pgrep -f "[g]orev_durum.py") $(pgrep -f "[c]anli_kamera.py") 2>/dev/null
(cd $SIM && ./launch_all.sh stop) > kapatma0.log 2>&1
(cd $SIM && env CAM=W10 ARUCO=1 SENARYO="$D/senaryo.json" $GORSEL_ENV ./launch_all.sh) > baslatma.log 2>&1
if ! grep -q "PX4-0: başlangıç betiği tamamlandı" baslatma.log; then
    faz hata "başlatma başarısız (baslatma.log)"; bitir "BASLATMA BASARISIZ"
fi
setsid bash -c "$ROS && cd $SIM && exec python3 -u gorev_durum.py --olay-dosya $OLAY --durum-dosya $D/durum.json" \
    > gorev_durum.log 2>&1 < /dev/null &
setsid bash -c "source /opt/ros/jazzy/setup.bash; cd $SIM && exec python3 -u gz_gercek_poz.py --out /tmp/aruco_log/gercek_poz.csv" \
    > gercek.log 2>&1 < /dev/null &
setsid bash -c "export GZ_CONFIG_PATH=/usr/share/gz; exec python3 -u $SIM/test/gorev_demo_2026-11-24/rtf_kayit.py $D/rtf.txt 5" \
    > rtf.log 2>&1 < /dev/null &
sleep 3
faz hazirlik "simülasyon hazır: keşif (Tulpar, uav0) orijinde; arama çemberi R $GR m, merkez $GLAT, $GLON"
if [[ $GOR == 1 ]]; then
    export GALLIUM_DRIVER=d3d12 MESA_D3D12_DEFAULT_ADAPTER_NAME=${GPU_ADI:-NVIDIA}
    if [[ $PANEL == 1 ]]; then
        setsid bash -c "$ROS && cd $SIM && exec $PY -u gorev_paneli.py --senaryo $D/senaryo.json --olcek 0.8" \
            > panel.log 2>&1 < /dev/null &
    else
        setsid bash -c "$ROS && cd $SIM && exec $PY -u canli_kamera.py --uav 0 --senaryo $D/senaryo.json" \
            > canli_kamera.log 2>&1 < /dev/null &
    fi
    setsid bash -c "export GZ_CONFIG_PATH=/usr/share/gz; cd $SIM
        for i in \$(seq 1 60); do ./cam.sh uav0 > /dev/null 2>&1 && break; sleep 2; done" > takip.log 2>&1 < /dev/null &
fi

# 1) Keşif kalkışı (el fırlatma → 100 m Hold). --watch 20: Hold'dan 20 sn sonra çıkar (14540'ı kesif_inis'e bırakır)
faz kesif_kalkis "keşif İHA el fırlatma → 100 m"
setsid bash -c "$ROS && cd $SIM && exec python3 -u mavlink_takeoff.py --uav 0 --el-firlatma --alt 100 --watch 20" \
    > kalkis0.log 2>&1 < /dev/null &
for i in $(seq 1 60); do grep -q "Turlama başladı" kalkis0.log 2>/dev/null && break; sleep 5; done
grep -q "Turlama başladı" kalkis0.log || { faz hata "keşif İHA 100 m Hold'a çıkmadı (kalkis0.log)"; bitir "KALKIS YOK"; }
sleep 20

# 2) Transit + tarama (yalnız lat/lon + R; tespitte üs yönüne çıkış, kesif_cikis / kesif_cember_disi fazları)
KAMERA_JSON=kalibrasyon/w_nadir_10_sim.json
faz tarama "çembere transit + çim biçme taraması, 100 m (R $GR m)"
setsid bash -c "$ROS && cd $SIM && exec python3 -u alan_tarama.py --alt 100 --serit-kamera $KAMERA_JSON --kenar-px 15 \
    --merkez-lat $GLAT --merkez-lon $GLON --daire $GR --uzatma 60 --icerik ARUCO-0 --koridor-yok --olay-dosya $OLAY \
    --iz $D/tarama_iz.csv --done-file $D/tarama.done --abort-file $D/tarama.abort --result $D/tarama_sonuc.jsonl" \
    > tarama.log 2>&1 < /dev/null &
for i in $(seq 1 240); do [ -f tarama.done ] && break; [ -f tarama.abort ] && break; sleep 5; done
[ -f tarama.done ] || { faz hata "tarama bitmedi"; bitir "TARAMA YOK"; }
TESPIT=1
grep -q "tespit" tarama.done || { TESPIT=0; faz hata "tarama tespitsiz bitti ($(cat tarama.done)) — keşif yine de üsse dönüyor"; }

# 3) Keşif dönüşü + iniş (tarama biter bitmez; seyirde tırmanış, kısa iniş yönü)
setsid -w bash -c "$ROS && cd $SIM && exec python3 -u kesif_inis.py --tarama-sonuc $D/tarama_sonuc.jsonl \
    --tirmanis seyir --yon-tercihi kisa --olay-dosya $OLAY --sonuc $D/kesif_inis.json --abort-file $D/abort" \
    > kesif_inis.log 2>&1 < /dev/null
kod=$?
if [[ $kod != 0 ]]; then
    faz hata "keşif inişi başarısız (kod $kod, kesif_inis.log)"; bitir "KESIF INIS YOK"
fi
if [[ $TESPIT == 1 ]]; then
    faz tamam "keşif görevi tamamlandı: marker bulundu, konum LoRa ile raporlandı, keşif yerde disarmed"
    bitir TAMAM
fi
bitir "TESPIT YOK (keşif indi)"
