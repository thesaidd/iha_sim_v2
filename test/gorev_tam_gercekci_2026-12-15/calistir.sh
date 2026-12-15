#!/bin/bash
# Gerçekçi hata modeliyle (GERCEKCI=1: distorsiyon + boresight + bulanıklık, GNSS biası/gezinmesi, mag kalıntısı,
# doğudan 4 m/s rüzgâr) çoklu tohum tam görev koşusu, başsız. İdeal eşi: test/gorev_tam_rapor_2026-12-15.
# Kullanım: bash test/gorev_tam_gercekci_2026-12-15/calistir.sh [tohumlar...]
cd ~/sim/iha_sim_v2
R=test/gorev_tam_gercekci_2026-12-15
for T in ${@:-1 2 3 4 5 6}; do
    echo "$(date +%T) tohum $T başladı"
    GERCEKCI=1 GPU=1 TOHUM=$T bash test/gorev_tam_2026-12-15/gorev_tam.sh $R/t$T > $R/t$T.out 2>&1
    echo "$(date +%T) tohum $T bitti: $(cat $R/t$T/DURUM 2>/dev/null)"
done
echo "HEPSI BITTI"
