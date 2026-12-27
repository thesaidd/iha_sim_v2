#!/bin/bash
# 2x2 koşuları bittikten SONRA kendiliğinden çalışacak işler (2026-12-28 gecesi).
# 1) 2x2 istatistiği  2) PX4 derleme + GNSS gezinme doğrulaması
# Çıktılar dosyaya yazılır; oturum kesilse bile ilerler.
set -u
cd ~/sim/iha_sim_v2
R=test/makale2x2_2026-12-28
PY=~/bapp/.venv-ros/bin/python
L="$R/zincir_sonrasi.log"
echo "=== zincir_sonrasi başladı $(date) ===" | tee -a "$L"

echo "--- 1) 2x2 istatistiği" | tee -a "$L"
$PY analiz/istatistik.py \
    --ideal-kapali    "$R/ideal_kapali" \
    --gercekci-kapali "$R/gercekci_kapali" \
    --ideal-acik      "$R/ideal_acik" \
    --gercekci-acik   "$R/gercekci_acik" \
    --out docs/sonuclar/2x2 >> "$L" 2>&1
echo "   istatistik çıkış kodu: $?" | tee -a "$L"

# Ekip üyesinin makinesindeki A ve D ile bu makinedekini karşılaştır (makine etkisi)
echo "--- 1b) makine etkisi: yusuf24 A/D ile bu makinenin A/D'si" | tee -a "$L"
$PY analiz/istatistik.py \
    --ideal-kapali    test/makale_2026-12-23/ideal \
    --gercekci-kapali "$R/ideal_kapali" \
    --ideal-acik      test/makale_2026-12-23/gercekci \
    --gercekci-acik   "$R/gercekci_acik" \
    --out docs/sonuclar/2x2_makine >> "$L" 2>&1
echo "   makine karşılaştırması çıkış kodu: $?" | tee -a "$L"

echo "--- 2) GNSS gezinme doğrulaması (derleme dahil)" | tee -a "$L"
bash px4_yamalar/gnss_gezinme_dogrula.sh >> "$L" 2>&1
echo "   gnss doğrulama çıkış kodu: $?" | tee -a "$L"

echo "=== zincir_sonrasi BİTTİ $(date) ===" | tee -a "$L"
