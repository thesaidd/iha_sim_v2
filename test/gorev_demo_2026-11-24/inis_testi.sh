#!/bin/bash
# Keşif (Tulpar) yalnız dönüş + iniş denemesi: el fırlatma → 100 m Hold → kesif_inis.py → yerde + disarm. Hedef/kamikaze yok.
# Kullanım: bash inis_testi.sh <çıktı> [kesif_inis ek argümanları]      (≈ 6–8 dk, penceresiz)
set -u
SIM=~/sim/iha_sim_v2
D=${1:?çıktı klasörü}; shift; mkdir -p "$D"; D=$(cd "$D" && pwd); cd "$D"
ROS="source /opt/ros/jazzy/setup.bash && source $HOME/ros2_ws/install/setup.bash"
export UAV0=tulpar UAV0_MODEL=tulpar UAV1_POSE="-950,200,0.5,0,0,0"
rm -f olaylar.jsonl kesif_inis.json DURUM
(cd $SIM && ./launch_all.sh stop) > kapatma0.log 2>&1
(cd $SIM && env CAM=W10 ./launch_all.sh) > baslatma.log 2>&1
grep -q "PX4-0: başlangıç betiği tamamlandı" baslatma.log || { echo "BASLATMA BASARISIZ" > DURUM; (cd $SIM && ./launch_all.sh stop) > kapatma.log 2>&1; exit 1; }
mkdir -p gp
setsid bash -c "source /opt/ros/jazzy/setup.bash; cd $SIM && exec python3 -u gz_gercek_poz.py --out $D/gp/gercek_poz.csv" > gercek.log 2>&1 < /dev/null &
setsid bash -c "export GZ_CONFIG_PATH=/usr/share/gz; exec python3 -u $SIM/test/gorev_demo_2026-11-24/rtf_kayit.py $D/rtf.txt 5" > rtf.log 2>&1 < /dev/null &
setsid bash -c "$ROS && cd $SIM && exec python3 -u mavlink_takeoff.py --uav 0 --el-firlatma --alt 100 --watch 20" > kalkis0.log 2>&1 < /dev/null &
for i in $(seq 1 60); do grep -q "Turlama başladı" kalkis0.log 2>/dev/null && break; sleep 5; done
grep -q "Turlama başladı" kalkis0.log || { echo "KALKIS YOK" > DURUM; (cd $SIM && ./launch_all.sh stop) > kapatma.log 2>&1; exit 1; }
sleep 25
setsid -w bash -c "$ROS && cd $SIM && exec python3 -u kesif_inis.py --olay-dosya $D/olaylar.jsonl --sonuc $D/kesif_inis.json $*" \
    > kesif_inis.log 2>&1 < /dev/null
echo "kod $?" > DURUM
sleep 5
kill $(pgrep -f "[g]z_gercek_poz.py") $(pgrep -f "[r]tf_kayit.py") 2>/dev/null
(cd $SIM && ./launch_all.sh stop) > kapatma.log 2>&1
R=$HOME/PX4-Autopilot/build/px4_sitl_default/rootfs
cp "$(ls -t $R/0/log/*/*.ulg | head -1)" uav0.ulg 2>/dev/null
