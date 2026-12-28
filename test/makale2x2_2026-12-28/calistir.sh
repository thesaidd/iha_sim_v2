#!/bin/bash
# 2x2 tasarımın EKSİK iki hücresi (2026-12-28). Mevcut iki hücre test/makale_2026-12-23'te:
#   A = ideal   + iyileştirme KAPALI  (GERCEKCI=0 IYILESTIRME=0)  — var, n=10
#   D = gerçekçi+ iyileştirme AÇIK    (GERCEKCI=1 IYILESTIRME=1)  — var, n=10
# Burada koşulan:
#   B = gerçekçi+ iyileştirme KAPALI  → A ile farkı SAF SENSÖR ETKİSİ (Öz'deki "2,3 kat" iddiasının geçerli ölçümü)
#   C = ideal   + iyileştirme AÇIK    → yazılım iyileştirmelerinin hatasız sensörde etkisi (etkileşim terimi)
# C'de BORESIGHT="0 0 0": ölçülmüş boresight düzeltmesi GERCEKCI=1 kamerasına aittir; ideal kamerada
# uygulanırsa düzeltme DÜZELTİLECEK HATA OLMADAN hata ENJEKTE eder. Bu hücrede "iyileştirme" =
# home-latlon GNSS ofset düzeltmesi + bias σ'ları + gerçekçi dedektör ön ayarı + dalışta yanal düzeltme.
# Kod sürümü makale_2026-12-23 ile AYNI olmalı (koşu sırasında simülasyonu etkileyen dosya değiştirilmez).
# Tohumlar sırayla ve ÇAPRAZLANMIŞ koşulur: kesilirse iki hücrede de aynı tohum kümesi kalır.
# Kullanım: SEEDS="1 2 3" bash test/makale2x2_2026-12-28/calistir.sh   (varsayılan 1..10)
set -u
cd ~/sim/iha_sim_v2
R=test/makale2x2_2026-12-28
GOREV=test/gorev_tam_2026-12-15/gorev_tam.sh
SEEDS="${SEEDS:-1 2 3 4 5 6 7 8 9 10}"
SIGMA="--sigma-gnss-bias-m 1.0 --sigma-att-bias-deg 0.45 --sigma-yaw-bias-deg 1.5 --sigma-hag-bias-m 1.0 --detector-preset gercekci"
mkdir -p "$R/gercekci_kapali" "$R/ideal_acik"
LOG="$R/calistir.log"
echo "=== 2x2 EKSİK HÜCRELER başladı $(date) | tohumlar: $SEEDS ===" | tee -a "$LOG"
for T in $SEEDS; do
    echo "$(date +%T) [B gercekci_kapali] tohum $T başladı" | tee -a "$LOG"
    GERCEKCI=1 IYILESTIRME=0 GPU=1 TOHUM=$T bash "$GOREV" "$R/gercekci_kapali/t$T" > "$R/gercekci_kapali/t$T.out" 2>&1
    echo "$(date +%T) [B gercekci_kapali] tohum $T -> $(cat $R/gercekci_kapali/t$T/DURUM 2>/dev/null || echo DURUM-YOK)" | tee -a "$LOG"

    echo "$(date +%T) [C ideal_acik] tohum $T başladı" | tee -a "$LOG"
    GERCEKCI=0 IYILESTIRME=1 BORESIGHT="0 0 0" GPU=1 TOHUM=$T KESIF_SIGMA="$SIGMA" bash "$GOREV" "$R/ideal_acik/t$T" > "$R/ideal_acik/t$T.out" 2>&1
    echo "$(date +%T) [C ideal_acik] tohum $T -> $(cat $R/ideal_acik/t$T/DURUM 2>/dev/null || echo DURUM-YOK)" | tee -a "$LOG"
done
echo "=== HEPSİ BİTTİ $(date) ===" | tee -a "$LOG"
