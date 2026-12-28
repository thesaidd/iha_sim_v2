#!/bin/bash
# BAĞIMSIZ YİNELEME KOHORTU: tohum 11-20, iki kol (2026-12-28).
#
# NEDEN HAVUZLANMIYOR. Ana paket (test/makale_2026-12-23, tohum 1-10) ekip üyesinin makinesinde
# üretildi; bu koşular bu makinede koşuyor. İkisini tek havuzda toplamak makine farkını örneklem
# büyüklüğüne karıştırır. Bunun yerine tohum 11-20 AYRI bir kohort olarak raporlanır:
# "bulgular 10 taze tohumda ve farklı bir makinede yinelendi" — havuzlamaktan bilimsel olarak
# daha güçlü bir ifadedir, çünkü hem örneklemi hem yinelenebilirliği aynı anda sınar.
#
# NEYİ GÜÇLENDİRİR (en zayıf üç iddia):
#   1. n_obs > 12 kapısı — şu an kapının ALTINDA yalnız 5 koşu var, 3'ü başarısız. Wilson GA çok geniş.
#   2. sigma95 kapsaması — şu an 16/20; GA kabaca %56-94.
#   3. 2x2 etkileşim terimi — hücre başına n = 10.
#
# Ayarlar ana paketle BİREBİR aynı (gorev_tam.sh varsayılanları + gerçekçi kolda KESIF_SIGMA),
# yalnız tohumlar farklı. Aksi hâlde kohortlar karşılaştırılamaz.
# Kullanım: SEEDS="11 12" bash test/yineleme_2026-12-28/calistir.sh
set -u
cd ~/sim/iha_sim_v2
R=test/yineleme_2026-12-28
GOREV=test/gorev_tam_2026-12-15/gorev_tam.sh
SEEDS="${SEEDS:-11 12 13 14 15 16 17 18 19 20}"
SIGMA="--sigma-gnss-bias-m 1.0 --sigma-att-bias-deg 0.45 --sigma-yaw-bias-deg 1.5 --sigma-hag-bias-m 1.0 --detector-preset gercekci"
mkdir -p "$R/ideal" "$R/gercekci"
LOG="$R/calistir.log"
echo "=== yineleme kohortu başladı $(date) | tohumlar: $SEEDS ===" | tee -a "$LOG"
for T in $SEEDS; do
    echo "$(date +%T) [ideal] tohum $T başladı" | tee -a "$LOG"
    GERCEKCI=0 IYILESTIRME=0 GPU=1 TOHUM=$T bash "$GOREV" "$R/ideal/t$T" > "$R/ideal/t$T.out" 2>&1
    echo "$(date +%T) [ideal] tohum $T -> $(cat "$R/ideal/t$T/DURUM" 2>/dev/null || echo DURUM-YOK)" | tee -a "$LOG"

    echo "$(date +%T) [gerçekçi] tohum $T başladı" | tee -a "$LOG"
    GERCEKCI=1 IYILESTIRME=1 GPU=1 TOHUM=$T KESIF_SIGMA="$SIGMA" bash "$GOREV" "$R/gercekci/t$T" > "$R/gercekci/t$T.out" 2>&1
    echo "$(date +%T) [gerçekçi] tohum $T -> $(cat "$R/gercekci/t$T/DURUM" 2>/dev/null || echo DURUM-YOK)" | tee -a "$LOG"
done
echo "=== yineleme kohortu BİTTİ $(date) ===" | tee -a "$LOG"
