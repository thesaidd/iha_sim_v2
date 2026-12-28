#!/bin/bash
# Makale paketi üreticisi (2026-12-23): ideal + iyileştirilmiş gerçekçi tam görev koşularından
#   - tek birleşik kosular.csv (mod sütunlu)
#   - öncesi/sonrası tablolar + şekiller (karsilastir.py: karsilastirma.md/json, kars1-4 .png/.pdf 300 dpi)
#   - mod başına ayrıntı (rapor_analiz.py: sekil1-8, tablolar.md) → makale/{ideal,gercekci}/
# Yöntem notu (yontem.md) ve çözülmeyenler (acik.md) ayrıca elle yazılır.
# ROS kaynaklanır (rapor_analiz → gorev_durum → rclpy). Kullanım: bash test/makale_2026-12-23/paket.sh
cd ~/sim/iha_sim_v2
source /opt/ros/jazzy/setup.bash 2>/dev/null; source ~/ros2_ws/install/setup.bash 2>/dev/null
set -u   # ROS setup.bash tanımsız değişken kullanıyor → sourcelamadan SONRA
PY=~/bapp/.venv-ros/bin/python
R=${R:-test/makale_2026-12-23}
OUT=${OUT:-docs/sonuclar/makale}
mkdir -p "$OUT"

# Yalnız değerlendirmesi olan koşu dizinleri (t<N>), tohum sırasında
secdir() { find "$1" -maxdepth 1 -type d -regex '.*/t[0-9]+$' 2>/dev/null \
    | while read d; do [ -f "$d/tam_degerlendirme.json" ] && echo "$d"; done | sort -V; }
# UYARI (2026-12-28): secdir regexi t<N> ile BITMEYEN dizinleri sessizce atlar. Bir kosuyu
# "t6 -> t6_rtf_abort_haric" gibi yeniden adlandirarak dislamak, onu DALIS istatistiginden degil
# TUM istatistiklerden (kapsama, tespit, kosular.csv) dusurur. Ideal t6'da tam bu olmus:
# kapsama 2318/2902 = %79,9 yerine 2317/2610 = %88,8, tespit 255/267 yerine 226/238 uretilmisti.
# Bir kosuyu tek bir olcutten cikarmak gerekiyorsa dizin adini DEGISTIRMEYIN; analizde olcut
# bazinda dislayin. Asagidaki kontrol, atlanan boyle bir dizin varsa yuksek sesle uyarir.
atlanan() { find "$1" -maxdepth 1 -type d -regex '.*/t[0-9]+_.*' 2>/dev/null \
    | while read d; do [ -f "$d/tam_degerlendirme.json" ] && echo "$d"; done | sort -V; }
for kol in ideal gercekci; do
    A=$(atlanan "$R/$kol")
    if [ -n "$A" ]; then
        echo "UYARI: $kol kolunda degerlendirmesi OLAN ama adi t<N> ile bitmedigi icin ATLANAN dizin(ler):"
        echo "$A" | sed 's/^/    /'
        echo "    -> Bu kosular TUM istatistiklerden dusuyor. Kasitli degilse dizini t<N> yapin."
    fi
done

IDEAL=$(secdir "$R/ideal")
GERC=$(secdir "$R/gercekci")
echo "ideal koşular:"; echo "$IDEAL" | sed 's/^/  /'
echo "gerçekçi koşular:"; echo "$GERC" | sed 's/^/  /'
[ -z "$IDEAL" ] || [ -z "$GERC" ] && { echo "HATA: her iki kolda da değerlendirilmiş koşu gerekli"; exit 1; }

# 1-2) Mod başına ayrıntı (CSV + sekil1-8 + tablolar.md)
$PY test/gorev_tam_rapor_2026-12-15/rapor_analiz.py --out "$OUT/ideal"    --etiket " (ideal)"            $IDEAL
$PY test/gorev_tam_rapor_2026-12-15/rapor_analiz.py --out "$OUT/gercekci" --etiket " (iyileştirilmiş gerçekçi)" $GERC

# 3) Öncesi/sonrası karşılaştırma (tablolar K1-K3 + kars1-4 şekiller)
$PY test/gorev_tam_gercekci_2026-12-15/karsilastir.py --ideal $IDEAL --gercekci $GERC --out "$OUT" \
    --etiket-ideal "İdeal (GERCEKCI=0)" --etiket-gercekci "İyileştirilmiş gerçekçi (IYILESTIRME=1)"

# 4) Tek birleşik CSV (mod sütunlu)
$PY - "$OUT/ideal/kosular.csv" "$OUT/gercekci/kosular.csv" "$OUT/kosular.csv" <<'PYEOF'
import csv, sys
ideal_csv, gerc_csv, out_csv = sys.argv[1], sys.argv[2], sys.argv[3]
rows = []
alanlar = []
for mod, yol in (("ideal", ideal_csv), ("gercekci", gerc_csv)):
    for r in csv.DictReader(open(yol, encoding="utf-8")):
        for k in r:
            if k not in alanlar:
                alanlar.append(k)
        r = {"mod": mod, **r}
        rows.append(r)
with open(out_csv, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["mod"] + alanlar)
    w.writeheader()
    w.writerows(rows)
print(f"birleşik CSV: {out_csv} ({len(rows)} satır, {len(alanlar)+1} sütun)")
PYEOF

echo "=== MAKALE PAKETİ HAZIR: $OUT ==="
ls -1 "$OUT"
