#!/bin/bash
# Makale/rapor koşu paketi (2026-12-23): tam görev, ideal (GERCEKCI=0) + iyileştirilmiş gerçekçi
# (GERCEKCI=1 IYILESTIRME=1, YANAL=1 varsayılan: Aşama 2b yanal düzeltme dahil), 10'ar tohum.
# Gerçekçi kol 16 Aralık "iyileştirilmiş gerçekçi" koşusuyla aynı keşif ayarını kullanır
# (boresight + home-latlon gorev_tam.sh içinde; detector-preset gercekci KESIF_SIGMA ile eklenir).
# Her koşu ~7 dk; 20 koşu ~2,5 s. gorev_tam.sh abort'ta exit 0 verir → döngü devam eder.
# Kullanım: SEEDS="1 2 3" bash test/makale_2026-12-23/calistir.sh   (varsayılan 1..10)
set -u
cd ~/sim/iha_sim_v2
R=test/makale_2026-12-23
GOREV=test/gorev_tam_2026-12-15/gorev_tam.sh
SEEDS="${SEEDS:-1 2 3 4 5 6 7 8 9 10}"
# 16 Aralık iyileştirilmiş gerçekçi keşif ayarı (calistir.sh ile aynı): bias σ'ları + gerçekçi dedektör ön ayarı
SIGMA="--sigma-gnss-bias-m 1.0 --sigma-att-bias-deg 0.45 --sigma-yaw-bias-deg 1.5 --sigma-hag-bias-m 1.0 --detector-preset gercekci"
mkdir -p "$R/ideal" "$R/gercekci"
LOG="$R/calistir.log"
echo "=== MAKALE KOŞU PAKETİ başladı $(date) | tohumlar: $SEEDS ===" | tee -a "$LOG"
for T in $SEEDS; do
    echo "$(date +%T) [ideal]    tohum $T başladı" | tee -a "$LOG"
    GPU=1 TOHUM=$T bash "$GOREV" "$R/ideal/t$T" > "$R/ideal/t$T.out" 2>&1
    echo "$(date +%T) [ideal]    tohum $T -> $(cat $R/ideal/t$T/DURUM 2>/dev/null || echo DURUM-YOK)" | tee -a "$LOG"

    echo "$(date +%T) [gercekci] tohum $T başladı" | tee -a "$LOG"
    GERCEKCI=1 IYILESTIRME=1 GPU=1 TOHUM=$T KESIF_SIGMA="$SIGMA" bash "$GOREV" "$R/gercekci/t$T" > "$R/gercekci/t$T.out" 2>&1
    echo "$(date +%T) [gercekci] tohum $T -> $(cat $R/gercekci/t$T/DURUM 2>/dev/null || echo DURUM-YOK)" | tee -a "$LOG"
done
echo "=== HEPSİ BİTTİ $(date) ===" | tee -a "$LOG"
