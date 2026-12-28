#!/bin/bash
# 2x2 tasarımın MEVCUT iki hücresinin BU MAKİNEDE yeniden koşulması (2026-12-28).
#   A = ideal    + iyileştirme KAPALI (GERCEKCI=0 IYILESTIRME=0)
#   D = gerçekçi + iyileştirme AÇIK   (GERCEKCI=1 IYILESTIRME=1)
# NEDEN: test/makale_2026-12-23'teki A ve D hücrelerinin ONU DA ekip üyesinin makinesinde üretildi
# (tam_degerlendirme.json "klasor" alanı: /home/yusuf24/...), B ve C ise bu makinede. Dört hücreli
# karşılaştırmada makine farkı sensör/iyileştirme etkileriyle karışır. A ve D burada yeniden
# koşulursa 2x2 tek makinede iç tutarlı olur; ayrıca ekip üyesinin sonuçlarının yinelenebilirliği
# bağımsız olarak doğrulanmış olur (iki makine arasındaki fark ayrıca raporlanabilir).
# D'de BORESIGHT makale paketiyle aynı: gorev_tam.sh varsayılanı (0.845 0.396 0.000).
# Kullanım: SEEDS="1 2 3" bash test/makale2x2_2026-12-28/calistir_ad.sh
#
# VARSAYILAN DÖRT TOHUM (1 4 5 7), on değil — gece koşusu için konan 4 saatlik bütçeye sığsın diye.
# Tohumlar rastgele değil, TANI DEĞERİ EN YÜKSEK olanlar seçildi; makine etkisi denetiminin asıl
# sorusu "anomaliler başka makinede de çıkıyor mu?" olduğundan:
#   t1 = sorunsuz referans koşu
#   t4 = gerçekçi kolda sigma95 kapsaması başarısız (5,25 m hata)
#   t5 = -110 ms saat hizasızlığı anomalisi (makale Bölüm VI-D)
#   t7 = HER İKİ kolda sigma95 kapsaması başarısız (tek böyle tohum)
# Bu dört tohum yinelenirse, anomaliler makineye değil tohuma bağlıdır; yinelenmezse makine
# etkisi vardır ve ana paketin tek makinede üretilmiş olması ciddi bir kısıttır.
# Tam on tohum isteniyorsa: SEEDS="1 2 3 4 5 6 7 8 9 10" bash .../calistir_ad.sh
set -u
cd ~/sim/iha_sim_v2
R=test/makale2x2_2026-12-28
GOREV=test/gorev_tam_2026-12-15/gorev_tam.sh
SEEDS="${SEEDS:-1 4 5 7}"
SIGMA="--sigma-gnss-bias-m 1.0 --sigma-att-bias-deg 0.45 --sigma-yaw-bias-deg 1.5 --sigma-hag-bias-m 1.0 --detector-preset gercekci"
mkdir -p "$R/ideal_kapali" "$R/gercekci_acik"
LOG="$R/calistir_ad.log"
echo "=== 2x2 A+D (bu makinede) başladı $(date) | tohumlar: $SEEDS ===" | tee -a "$LOG"
for T in $SEEDS; do
    echo "$(date +%T) [A ideal_kapali] tohum $T başladı" | tee -a "$LOG"
    GERCEKCI=0 IYILESTIRME=0 GPU=1 TOHUM=$T bash "$GOREV" "$R/ideal_kapali/t$T" > "$R/ideal_kapali/t$T.out" 2>&1
    echo "$(date +%T) [A ideal_kapali] tohum $T -> $(cat $R/ideal_kapali/t$T/DURUM 2>/dev/null || echo DURUM-YOK)" | tee -a "$LOG"

    echo "$(date +%T) [D gercekci_acik] tohum $T başladı" | tee -a "$LOG"
    GERCEKCI=1 IYILESTIRME=1 GPU=1 TOHUM=$T KESIF_SIGMA="$SIGMA" bash "$GOREV" "$R/gercekci_acik/t$T" > "$R/gercekci_acik/t$T.out" 2>&1
    echo "$(date +%T) [D gercekci_acik] tohum $T -> $(cat $R/gercekci_acik/t$T/DURUM 2>/dev/null || echo DURUM-YOK)" | tee -a "$LOG"
done
echo "=== A+D BİTTİ $(date) ===" | tee -a "$LOG"
