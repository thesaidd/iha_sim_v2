"""Dalış geçişi kötüleşmesi: e (keşif raporu hatası), b0/b1 (GNSS biasları), yanal bileşen, kilit, dalış füzyonu."""
import sys, os, json, csv, math, numpy as np
from pyulog import ULog
sys.path.insert(0, os.path.expanduser("~/bapp")); sys.path.insert(0, os.path.expanduser("~/sim/iha_sim_v2"))
from bap_geo.geodesy import MapProjection
import senaryo as sn
T = os.path.expanduser("~/sim/iha_sim_v2/test/")
GRUP = {"eski": [T + f"gorev_tam_gercekci_2026-12-15/t{i}" for i in range(1, 7)],
        "yeni": [T + f"iyilestirme_2026-12-16/t{i}" for i in range(1, 7)]}

def gps_bias(ulg, lat, lon):
    g = ULog(ulg, ["sensor_gps"]).get_dataset("sensor_gps").data
    t = g["timestamp"] * 1e-6; s = t < t[0] + 10
    return np.array([(g["latitude_deg"][s].mean() - lat) * 111195.0,
                     (g["longitude_deg"][s].mean() - lon) * 111195.0 * math.cos(math.radians(lat))])

def yan(v, psi):  # dalış yönüne dik (yanal) / paralel (boyuna) bileşen
    return abs(v[0] * math.sin(psi) - v[1] * math.cos(psi)), v[0] * math.cos(psi) + v[1] * math.sin(psi)

rows = []
for g, ks in GRUP.items():
    for K in ks:
        S = json.load(open(K + "/senaryo.json")); o = S["dunya"]["orijin"]; gc = S["gercek"]
        td = json.load(open(K + "/tam_degerlendirme.json")); sr = json.loads(open(K + "/sonuc.jsonl").readlines()[-1])
        lat1, lon1, _ = sn.enu_latlon(-950.0, 200.0, 0.0, (o["lat"], o["lon"], o.get("alt_m", 0.0)))
        b0 = gps_bias(K + "/uav0.ulg", o["lat"], o["lon"]); b1 = gps_bias(K + "/uav1.ulg", lat1, lon1)
        kr = list(csv.DictReader(open(K + "/aruco_log/rapor.csv")))
        # son rapor hatası (uav0 hedef NED kareden değil: LoRa'daki lat/lon → gerçek çerçevede)
        rp = json.loads(open(K + "/sonuc.jsonl").readlines()[-1])
        # keşif son raporu: kosular.csv yerine tam_degerlendirme/rapor.csv son satır
        r = kr[-1]; dn, de = MapProjection(gc["lat"], gc["lon"]).project(float(r["lat"]), float(r["lon"]))
        e = np.array([dn, de])
        T1 = np.array(MapProjection(lat1, lon1).project(gc["lat"], gc["lon"]))
        hed = np.array(sr["plan"]["hedef"]); psi = math.radians(sr["plan"]["gelis_yonu_deg"])
        kilit_hata = hed - T1                       # kilitlenen hedefin gerçeğe farkı (uav1 yerel çerçevesi)
        gh = sr.get("hedef_guncellemeleri") or td["hedef_dinamik_guncelleme"]
        ilk = td["hedef_dinamik_guncelleme"]
        gecis = td["guvenlik_gercek_poz"]["uav1_hedefe_gercek_en_yakin_yatay_m"]
        ok = td["dalis_okuma"]
        fuz = ok.get("son", {}).get("kestirim_hedef_farki_m")
        ec = e - b1 if g == "eski" else e - b1
        # karşı-olgusal: eskiye bias düzeltmesi / yeniye düzeltmesizlik (b0 işareti: düzeltmesiz hata = e_düz + b0)
        e_duz = e - b0 if g == "eski" else e          # düzeltmeli eşdeğer
        e_ham = e if g == "eski" else e + b0          # düzeltmesiz eşdeğer
        rows.append(dict(g=g, k=os.path.basename(K), e=e, b0=b0, b1=b1, psi=math.degrees(psi), gecis=gecis,
                         e_b1=e - b1, kilit_hata=kilit_hata, yanal_eb1=yan(e - b1, psi)[0], boy_eb1=yan(e - b1, psi)[1],
                         yanal_e=yan(e, psi)[0], yanal_kilit=yan(kilit_hata, psi)[0],
                         yanal_duz=yan(e_duz - b1, psi)[0], yanal_ham=yan(e_ham - b1, psi)[0],
                         n_obs_ilk=ilk["ilk_rapor_n_obs"], ilk_hata=ilk["ilk_rapor_hata_m"], son_kilit=ilk["son_kilitli_rapor_hata_m"],
                         gunc=ilk["guncelleme_sayisi"], fuz=fuz, n_okuma=ok["n"]))
f = lambda v: f"({v[0]:+.2f},{v[1]:+.2f})"
print("grp kosu |e| |b0| |b1| |b1-b0| | yanal(e-b1) yanal(kilit) | yanal düzeltmeli yanal düzeltmesiz | geçiş | ilk n_obs/hata kilit-hata | füzyon farkı")
for x in rows:
    print(f"{x['g']:4s} {x['k']} e{f(x['e'])}={np.hypot(*x['e']):.2f} b0={np.hypot(*x['b0']):.2f} b1{f(x['b1'])}={np.hypot(*x['b1']):.2f} |b1-b0|={np.hypot(*(x['b1']-x['b0'])):.2f} | "
          f"yan(e-b1)={x['yanal_eb1']:.2f} boy={x['boy_eb1']:+.2f} yan(kilit)={x['yanal_kilit']:.2f} | duz={x['yanal_duz']:.2f} ham={x['yanal_ham']:.2f} | geçiş={x['gecis']:.2f} | "
          f"ilk n={x['n_obs_ilk']} h={x['ilk_hata']:.2f} son_kilit={x['son_kilit']:.2f} gunc={x['gunc']} | fuz={x['fuz']} okuma={x['n_okuma']}")
print()
for g in ("eski", "yeni"):
    R = [x for x in rows if x["g"] == g]; m = lambda k: np.median([x[k] for x in R])
    mv = lambda k: np.median([np.hypot(*x[k]) for x in R])
    print(f"{g}: medyan |e| {mv('e'):.2f} |b0| {mv('b0'):.2f} |b1| {mv('b1'):.2f} |b1-b0| {np.median([np.hypot(*(x['b1']-x['b0'])) for x in R]):.2f} "
          f"|e-b1| {mv('e_b1'):.2f} | yanal(e-b1) {m('yanal_eb1'):.2f} yanal(e) {m('yanal_e'):.2f} yanal(kilit-gerçek) {m('yanal_kilit'):.2f} "
          f"| düzeltmeli-eşdeğer {m('yanal_duz'):.2f} düzeltmesiz-eşdeğer {m('yanal_ham'):.2f} | geçiş {m('gecis'):.2f}  ort {np.mean([x['gecis'] for x in R]):.2f}")
    a = np.array([x["yanal_eb1"] for x in R]); b = np.array([x["gecis"] for x in R])
    print(f"   korelasyon yanal(e-b1) ↔ geçiş: {np.corrcoef(a, b)[0,1]:+.2f};  geçiş − yanal(e-b1) medyan {np.median(b - a):+.2f}")
    print(f"   bias bileşenleri medyan |b1|²: {np.median([np.dot(x['b1'], x['b1']) for x in R]):.2f}  |b0|²: {np.median([np.dot(x['b0'], x['b0']) for x in R]):.2f}")
