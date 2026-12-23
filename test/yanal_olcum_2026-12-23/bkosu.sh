#!/bin/bash
# Aşama 2'nin kalanı — yanal düzeltme SITL ölçümü (2026-12-23)
# Gerçekçi mod, IYILESTIRME=1. Her tohum için eşli: önce KAPALI (YANAL=0, yalnız b1) sonra AÇIK (YANAL=1).
# Ölçüm tuzağı: gz NavSat gürültüsü TOHUM'a bağlı değil → medyan çok tohumdan; eşli tohum hedef geometrisini eşler.
# İsim helper_pat'e uymaz (launch_all.sh stop bunu öldürmez). Çalışan betiği DÜZENLEME.
set -u
SIM=~/sim/iha_sim_v2
BASE=$SIM/test/yanal_olcum_2026-12-23
GOREV=$SIM/test/gorev_tam_2026-12-15/gorev_tam.sh
SEEDS="${SEEDS:-1 2 3 4 5 6}"
LOG=$BASE/bkosu.log
echo "=== parti başladı $(date +%F' '%T) — tohumlar: $SEEDS ===" | tee -a "$LOG"

ilk=1
for s in $SEEDS; do
    for mode in kapali acik; do
        [[ $mode == kapali ]] && YN=0 || YN=1
        OUT=$BASE/t${s}_${mode}
        echo "=== tohum $s $mode (YANAL=$YN) başlıyor $(date +%T) ===" | tee -a "$LOG"
        GERCEKCI=1 IYILESTIRME=1 YANAL=$YN GPU=1 TOHUM=$s \
            bash "$GOREV" "$OUT" >> "$LOG" 2>&1
        D=$(cat "$OUT/DURUM" 2>/dev/null || echo "DURUM-YOK")
        echo "    -> tohum $s $mode: $D  $(date +%T)" | tee -a "$LOG"
        # Yalnız ilk koşuda başlatma/senaryo hatası → tüm partiyi erken durdur (yapılandırma hatası)
        if [[ $ilk == 1 ]]; then
            ilk=0
            if [[ "$D" == "SENARYO YOK" || "$D" == "BASLATMA BASARISIZ" || "$D" == "DURUM-YOK" ]]; then
                echo "ERKEN DURDURMA: ilk koşu başlatma/yapılandırma hatası ($D)" | tee -a "$LOG"
                exit 1
            fi
        fi
    done
done
echo "HEPSI BİTTİ $(date +%F' '%T)" | tee -a "$LOG"
