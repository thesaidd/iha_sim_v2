#!/bin/bash
# Rapor için çoklu tohum tam görev koşusu (başsız, GPU): tohum 2..6 → t2..t6 (tohum 1 = görsel koşu t1).
# Kullanım: bash test/gorev_tam_rapor_2026-12-15/calistir.sh [tohumlar...]
cd ~/sim/iha_sim_v2
R=test/gorev_tam_rapor_2026-12-15
for T in ${@:-2 3 4 5 6}; do
    echo "$(date +%T) tohum $T başladı"
    GPU=1 TOHUM=$T bash test/gorev_tam_2026-12-15/gorev_tam.sh $R/t$T > $R/t$T.out 2>&1
    echo "$(date +%T) tohum $T bitti: $(cat $R/t$T/DURUM 2>/dev/null)"
done
echo "HEPSI BITTI"
