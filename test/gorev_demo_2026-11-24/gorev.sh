#!/bin/bash
# Görev demosu (2026-11-24): keşif İHA (uav0 = Tulpar, RPi GS + 6 mm aşağı bakan) el fırlatma → 100 m → R = 100 m halka
# içinde şeritli tarama → bapp aruco_geolocator (2 m DICT_4X4_50 id 0; piksel + PX4 pozu → enlem/boylam, füzyon) →
# 24 bayt TargetReport → lora_relay --mod paket (868 MHz g1, duty %1) → keşif İHA KALKTIĞI YERE DÖNÜP İNER (kesif_inis.py)
# → disarm olunca kamikaze (uav1, üs NED 200, −950) YERDEN kalkar (lora_yaklasma --baslat-dosya) → en yeni rapora dalış
# (3B 20 m durma) + kendi kamerasıyla marker OKUMA → tırmanış → üsse dönüş → iniş → disarm.
# Fazlar: gorev_durum.py → /gorev/durum (std_msgs/String JSON) + $D/olaylar.jsonl + $D/durum.json.
#
# Kullanım:
#   bash gorev.sh <çıktı>                         penceresiz doğrulama (~20–25 dk), sonunda sim kapatılır
#   GOR=1 GPU=1 bash gorev.sh <çıktı>             görsel: Gazebo penceresi + iki kamera penceresi; sonunda sim AÇIK
#                                                  kalır (KAPAT=1 ile kapatılır; elle: ./launch_all.sh stop)
# Kancalar (görsel modda isteğe bağlı; ayrı süreç, setsid, çıktı $D/*.log):
#   PANEL_CMD="..."    görev paneli komutu (ör. python3 -u gorev_paneli.py --durum-dosya $D/durum.json); SIM klasöründe
#   TAKIP_CMD="..."    Gazebo arayüz kamerası takibi (verilmezse: uav0'ı izle, kamikaze kalkış komutunda uav1'e geç)
#   KAMERA_PENCERE=0   canli_kamera.py pencerelerini açma (panel kameraları kendisi gösteriyorsa)
set -u
SIM=~/sim/iha_sim_v2
D=${1:?çıktı klasörü}; mkdir -p "$D"; D=$(cd "$D" && pwd); cd "$D"
GOR=${GOR:-0}; GPU=${GPU:-0}; KAPAT=${KAPAT:-$([[ $GOR == 1 ]] && echo 0 || echo 1)}
ROS="source /opt/ros/jazzy/setup.bash && source $HOME/ros2_ws/install/setup.bash"
PY=$HOME/bapp/.venv-ros/bin/python
export UAV0=tulpar UAV0_MODEL=tulpar
export UAV1_POSE="-950,200,0.5,0,0,0"          # Gazebo ENU, yaw 0 → NED 90° (advanced_plane kısıtı)
export IHA_UAV1_SPAWN_NE="200,-950"            # ayrim.py: uav1 doğma noktası (uav0 NED)
US_ARGS="--kaynak-fark-n 200 --kaynak-fark-e -950 --pist-yonu 90"
OLAY=$D/olaylar.jsonl
rm -f "$OLAY" durum.json sonuc.jsonl tarama_sonuc.jsonl tarama.done tarama.abort abort kamikaze_izin kesif_inis.json DURUM
rm -f /tmp/lora_yaklasma_sonuc.jsonl /tmp/lora_yaklasma.log /tmp/lora_yaklasma.log.1 /tmp/kesif_inis.abort

faz() {   # faz <ad> <açıklama>
    printf '{"t": %s, "faz": "%s", "aciklama": "%s", "kaynak": "gorev.sh"}\n' "$(date +%s.%N)" "$1" "$2" >> "$OLAY"
    echo "$(date +%T) [$1] $2"
}
bitir() {   # bitir <DURUM>
    echo "$1" > DURUM
    sleep 3
    cp -r /tmp/aruco_log /tmp/aruco_log_uav1 . 2>/dev/null
    cp /tmp/lora_yaklasma_sonuc.jsonl sonuc.jsonl 2>/dev/null
    cp /tmp/{aruco_geolocator,aruco_geolocator_uav1,gs_kamera,gs_kamera_uav1,lora_relay,lora_yaklasma,px4_0,px4_1}.log . 2>/dev/null
    kill $(pgrep -f "[g]z_gercek_poz.py") $(pgrep -f "[r]tf_kayit.py") 2>/dev/null
    if [[ $KAPAT == 1 ]]; then
        kill $(pgrep -f "[g]orev_durum.py") 2>/dev/null
        (cd $SIM && ./launch_all.sh stop) > kapatma.log 2>&1
    fi
    R=$HOME/PX4-Autopilot/build/px4_sitl_default/rootfs
    cp "$(ls -t $R/0/log/*/*.ulg | head -1)" uav0.ulg 2>/dev/null
    cp "$(ls -t $R/1/log/*/*.ulg | head -1)" uav1.ulg 2>/dev/null
    (cd $SIM && $PY test/gorev_demo_2026-11-24/degerlendir.py "$D" > "$D/degerlendirme.txt" 2>&1)
    echo "$(date +%T) bitti: $1"
    exit 0
}

GORSEL_ENV=""
if [[ $GOR == 1 ]]; then
    GORSEL_ENV="GUI=1 VIZ=1"
    [[ $GPU == 1 ]] && GORSEL_ENV="$GORSEL_ENV GPU=1"
elif [[ $GPU == 1 ]]; then
    GORSEL_ENV="GPU=1"
fi
(cd $SIM && ./launch_all.sh stop) > kapatma0.log 2>&1
# YAKLASMA_ARGS: kamikaze üste yerde; --baslat-dosya ile keşif inip disarm olana dek KALKMAZ; keşif yerde olduğu için
# uav0 Hold çemberi engeli yok (--uav0-yaricap 0).
(cd $SIM && env CAM=W10 ARUCO=1 YAKLASMA=1 $GORSEL_ENV \
    YAKLASMA_ARGS="--profil dalis --alcalma-siniri 4.0 --baslangic yer $US_ARGS --guvenli-irtifa 120 \
                   --uav0-yaricap 0 --baslat-dosya $D/kamikaze_izin --bekleme-asimi 600 --abort-file $D/abort" \
    ./launch_all.sh) > baslatma.log 2>&1
if ! grep -q "PX4-0: başlangıç betiği tamamlandı" baslatma.log || ! grep -q "PX4-1: başlangıç betiği tamamlandı" baslatma.log; then
    faz hata "başlatma başarısız (baslatma.log)"; bitir "BASLATMA BASARISIZ"
fi
setsid bash -c "$ROS && cd $SIM && exec python3 -u gorev_durum.py --olay-dosya $OLAY --durum-dosya $D/durum.json" \
    > gorev_durum.log 2>&1 < /dev/null &
setsid bash -c "source /opt/ros/jazzy/setup.bash; cd $SIM && exec python3 -u gz_gercek_poz.py --out /tmp/aruco_log/gercek_poz.csv" \
    > gercek.log 2>&1 < /dev/null &
setsid bash -c "export GZ_CONFIG_PATH=/usr/share/gz; exec python3 -u $SIM/test/gorev_demo_2026-11-24/rtf_kayit.py $D/rtf.txt 5" \
    > rtf.log 2>&1 < /dev/null &
sleep 3
faz hazirlik "simülasyon hazır: keşif (Tulpar, uav0) orijinde, kamikaze (uav1) üste (N 200, E −950) yerde"
if [[ $GOR == 1 ]]; then
    export GALLIUM_DRIVER=d3d12 MESA_D3D12_DEFAULT_ADAPTER_NAME=${GPU_ADI:-NVIDIA}
    if [[ ${KAMERA_PENCERE:-1} == 1 ]]; then
        setsid bash -c "$ROS && cd $SIM && exec $PY -u canli_kamera.py --uav 0 --gercek-ne -60 -60" > canli_kamera.log 2>&1 < /dev/null &
        setsid bash -c "$ROS && cd $SIM && exec $PY -u canli_kamera.py --uav 1" > canli_kamera_uav1.log 2>&1 < /dev/null &
    fi
    if [[ -n ${TAKIP_CMD:-} ]]; then
        setsid bash -c "$ROS && cd $SIM && $TAKIP_CMD" > takip.log 2>&1 < /dev/null &
    else
        setsid bash -c "export GZ_CONFIG_PATH=/usr/share/gz; cd $SIM
            for i in \$(seq 1 60); do ./cam.sh uav0 > /dev/null 2>&1 && break; sleep 2; done
            until grep -q 'KALKIŞ KOMUTU' /tmp/lora_yaklasma.log 2>/dev/null; do sleep 2; done
            ./cam.sh uav1" > takip.log 2>&1 < /dev/null &
    fi
    [[ -n ${PANEL_CMD:-} ]] && setsid bash -c "$ROS && cd $SIM && $PANEL_CMD" > panel.log 2>&1 < /dev/null &
fi

# 1) Keşif kalkışı (el fırlatma → 100 m Hold). --watch 20: Hold'dan 20 sn sonra çıkar (14540'ı kesif_inis'e bırakır)
faz kesif_kalkis "keşif İHA el fırlatma → 100 m"
setsid bash -c "$ROS && cd $SIM && exec python3 -u mavlink_takeoff.py --uav 0 --el-firlatma --alt 100 --watch 20" \
    > kalkis0.log 2>&1 < /dev/null &
for i in $(seq 1 60); do grep -q "Turlama başladı" kalkis0.log 2>/dev/null && break; sleep 5; done
grep -q "Turlama başladı" kalkis0.log || { faz hata "keşif İHA 100 m Hold'a çıkmadı (kalkis0.log)"; bitir "KALKIS YOK"; }
sleep 20

# 2) Tarama (tespitte uçulan hat bitirilir, çıkış Hold'u)
KAMERA_JSON=kalibrasyon/w_nadir_10_sim.json
faz tarama "R = 100 m halka içinde kameradan şeritli tarama, 100 m"
setsid bash -c "$ROS && cd $SIM && exec python3 -u alan_tarama.py --alt 100 --serit-kamera $KAMERA_JSON --kenar-px 15 \
    --daire 100 --uzatma 60 --icerik ARUCO-0 --koridor-yok \
    --iz $D/tarama_iz.csv --done-file $D/tarama.done --abort-file $D/tarama.abort --result $D/tarama_sonuc.jsonl" \
    > tarama.log 2>&1 < /dev/null &
for i in $(seq 1 240); do [ -f tarama.done ] && break; [ -f tarama.abort ] && break; sleep 5; done
[ -f tarama.done ] || { faz hata "tarama bitmedi"; bitir "TARAMA YOK"; }
grep -q "tespit" tarama.done || { faz hata "tarama tespitsiz bitti ($(cat tarama.done))"; bitir "TESPIT YOK"; }
# en az 2 LoRa raporu kamikazeye ulaşsın (duty %1 ≈ 6,7 s aralık) ve tarama Hold'u otursun
for i in $(seq 1 60); do
    n=$(grep -o '"gonderilen": [0-9]*' /tmp/lora_relay.log 2>/dev/null | tail -1 | grep -o '[0-9]*$')
    [[ ${n:-0} -ge 2 ]] && break; sleep 2
done
sleep 10

# 3) Keşif dönüşü + iniş (kesif_donus / kesif_inis / kesif_disarm fazlarını kesif_inis.py yazar)
setsid -w bash -c "$ROS && cd $SIM && exec python3 -u kesif_inis.py --tarama-sonuc $D/tarama_sonuc.jsonl \
    --olay-dosya $OLAY --sonuc $D/kesif_inis.json --abort-file $D/abort" > kesif_inis.log 2>&1 < /dev/null
kod=$?
if [[ $kod != 0 ]]; then
    faz hata "keşif inişi başarısız (kod $kod, kesif_inis.log) — kamikaze kalkmıyor"; bitir "KESIF INIS YOK"
fi

# 4) Kamikaze: kalkış izni (fazları gorev_durum.py lora_yaklasma.log'dan çıkarır)
touch kamikaze_izin
echo "$(date +%T) kamikaze kalkış izni verildi"
for i in $(seq 1 240); do [ -s /tmp/lora_yaklasma_sonuc.jsonl ] && break; sleep 5; done
if grep -q '"sonuc": "indi"' /tmp/lora_yaklasma_sonuc.jsonl 2>/dev/null; then
    faz tamam "görev tamamlandı: iki İHA da yerde, disarmed"
    bitir TAMAM
fi
faz hata "kamikaze görevi tamamlanmadı ($(grep -o '"sonuc": "[^"]*"' /tmp/lora_yaklasma_sonuc.jsonl 2>/dev/null))"
bitir "KAMIKAZE TAMAMLANMADI"
