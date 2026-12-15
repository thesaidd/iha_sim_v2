#!/bin/bash
# İyileştirilmiş gerçekçi koşular (2026-12-16): GERCEKCI=1 + IYILESTIRME=1 (keşif: ölçülmüş boresight, ölçülmüş kalkış
# noktasıyla GNSS ofset düzeltmesi, bias σ'ları) + kalkış Hold merkezi (0, 300) + rüzgâra duyarlı keşif inişi.
# Eşi: test/gorev_tam_gercekci_2026-12-15 (aynı tohumlar, iyileştirmesiz). Ek keşif argümanı: KESIF_EK (varsayılan
# --detector-preset gercekci: tespit/sonuc.md). Tarama: dönüş payı 60 + taşıma süpürme denetimi (tarama_payi.md).
# Kullanım: bash test/iyilestirme_2026-12-16/calistir.sh [tohumlar...]
cd ~/sim/iha_sim_v2
R=test/iyilestirme_2026-12-16
for T in ${@:-1 2 3 4 5 6}; do
    echo "$(date +%T) tohum $T başladı"
    GERCEKCI=1 IYILESTIRME=1 GPU=1 TOHUM=$T KESIF_SIGMA="${KESIF_SIGMA:---sigma-gnss-bias-m 1.0 --sigma-att-bias-deg 0.45 --sigma-yaw-bias-deg 1.5 --sigma-hag-bias-m 1.0} ${KESIF_EK:---detector-preset gercekci}" \
        bash test/gorev_tam_2026-12-15/gorev_tam.sh $R/t$T > $R/t$T.out 2>&1
    echo "$(date +%T) tohum $T bitti: $(cat $R/t$T/DURUM 2>/dev/null)"
done
echo "HEPSI BITTI"
