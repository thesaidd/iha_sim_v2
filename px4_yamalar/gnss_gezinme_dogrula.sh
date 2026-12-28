#!/bin/bash
# GNSS gezinme yamasının doğrulanması (2026-12-28). Ayrıntı: px4_yamalar/README.md
# 0) Koşan deney varsa ÇIKAR (derleme, koşan px4 ikilisini değiştirir). 1) PX4 derlenir.
# 2) Gezinme KAPALI kısa koşu (geriye uyumluluk denetimi). 3) Gezinme AÇIK, tau=60 s — 400 s'lik
#    görevde ~6,7 zaman sabiti sığar, böylece durağan sigma güvenilir kestirilir (üretimde tau=300 s;
#    o değer tek görevde yalnız ~1,3 tau eder). 4) analiz/gnss_gezinme.py ile ölçülür.
# BEKLENEN: KAPALI'da yumuşatılmış yatay artık ~0,014 m (yama öncesiyle aynı); AÇIK'ta ~SIGMA
#    mertebesinde (yumuşatma gezinmeyi söndürmez, çünkü tau >> pencere). Gerçek poz iki kolda da temiz.
set -u
cd ~/sim/iha_sim_v2
R=test/gnss_gezinme_$(date +%Y-%m-%d)
GOREV=test/gorev_tam_2026-12-15/gorev_tam.sh
SIGMA_M=${SIGMA_M:-0.7}
TAU_S=${TAU_S:-60}
PY=~/bapp/.venv-ros/bin/python

# DİKKAT: "calistir.sh" örüntüsü, o betiği BEKLEYEN zincir süreçlerinin komut satırına da uyar
# (2026-12-28'de tam bu yüzden yanlış alarm verdi ve doğrulama atlandı). Bu yüzden betik adı değil,
# gerçekten koşan PX4/Gazebo süreçleri aranır.
if pgrep -x "px4" > /dev/null || pgrep -f "[g]z sim" > /dev/null || pgrep -f "[r]uby.*gz" > /dev/null; then
    echo "HATA: PX4/Gazebo koşuyor. Derleme çalışan ikiliyi değiştirir; bitmesini bekleyin."
    exit 1
fi

echo "=== 1) PX4 derleniyor ==="
(cd ~/PX4-Autopilot && make px4_sitl_default -j"$(nproc)") || { echo "HATA: derleme başarısız"; exit 1; }

mkdir -p "$R"
echo "=== 2) gezinme KAPALI ==="
GERCEKCI=1 IYILESTIRME=1 GPU=1 TOHUM=1 bash "$GOREV" "$R/kapali" > "$R/kapali.out" 2>&1
echo "   DURUM: $(cat "$R/kapali/DURUM" 2>/dev/null || echo YOK)"

echo "=== 3) gezinme AÇIK (sigma=$SIGMA_M m, tau=$TAU_S s) ==="
PX4_GPS_DRIFT_SIGMA_M=$SIGMA_M PX4_GPS_DRIFT_TAU_S=$TAU_S \
    GERCEKCI=1 IYILESTIRME=1 GPU=1 TOHUM=1 bash "$GOREV" "$R/acik" > "$R/acik.out" 2>&1
echo "   DURUM: $(cat "$R/acik/DURUM" 2>/dev/null || echo YOK)"
grep -h "GNSS gezinmesi ACIK" "$R/acik"/*.log 2>/dev/null | head -1

echo "=== 4) ölçüm ==="
for K in kapali acik; do
    echo "--- $K"
    $PY analiz/gnss_gezinme.py --kosu "$R/$K" --out "$R/$K/gnss" 2>&1 | tail -20
done
echo "=== BİTTİ: $R ==="
