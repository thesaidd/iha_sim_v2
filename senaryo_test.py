#!/usr/bin/env python3
"""
senaryo_test.py — senaryo.py + make_iha_arena.py --senaryo kuru testi (sim gerekmez, gz başlatmaz).

1. Tohum tekrarlanabilirliği (aynı tohum → bayt bayt aynı JSON; farklı tohum → farklı marker).
2. Marker HEP çember içinde: merkez r ≤ R − pay; levhanın 4 köşesi PX4 NED'de ve gz ENU'da (çizilen halkanın iç
   kenarı R − 0,6 m) çember içinde (4000 tohum).
3. Çerçeve tutarlılığı: enlem/boylam ↔ NED (PX4 map_projection) gidiş-dönüş < 1 cm; gz ENU ↔ enlem/boylam (WGS84)
   gidiş-dönüş < 1 mm; WGS84 uygulaması gz-math7 LOCAL2 ile (< 1 mm) ve gerçek gz NavSat ölçümüyle (< 1 cm) aynı.
4. Dağılım düzgünlüğü (kaba): (r/(R−pay))², açı, yaw ~ U(0,1) — KS istatistiği < 1,63/√N (α ≈ 0,01); dörtte bir
   daire sayıları %25 ± 2.
5. Sızıntı yok: "gorev" bölümü tohumdan bağımsız (51 tohumda aynı), beklenen anahtarlar dışında alan yok, marker
   koordinatları gorev metninde geçmiyor.
6. Denetim: varsayılan merkezde ihlal yok; direğe yakın merkez ihlal verir; levhayı taşıran kenar payı reddedilir.
7. Dünya: senaryo dünyasında marker/halka MODEL pozları senaryodaki gz ENU/yaw, dünya adı "default", orijin aynı,
   doku yolları göreli ve var, varlık ≤ 150; argümansız/eski bayraklı üretim depodaki dünyalarla BAYT BAYT aynı.
Kullanım: python3 senaryo_test.py
"""
import json
import math
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import senaryo as sn  # noqa: E402
from bap_geo.geodesy import MapProjection  # noqa: E402

n_ok = 0
hata = []


def ok(kosul, ad):
    global n_ok
    print(("✔ " if kosul else "✘ ") + ad, flush=True)
    if kosul:
        n_ok += 1
    else:
        hata.append(ad)


def ks_uniform(x):
    x = sorted(x)
    n = len(x)
    return max(max((i + 1) / n - v, v - i / n) for i, v in enumerate(x))


def main():
    W = os.path.join(HERE, "gz_worlds")
    tmp = tempfile.mkdtemp(prefix="senaryo_test_")
    print("1. tohum tekrarlanabilirliği")
    a, b = os.path.join(tmp, "a.json"), os.path.join(tmp, "b.json")
    sn.yaz(sn.uret(7), a)
    sn.yaz(sn.uret(7), b)
    ok(open(a, "rb").read() == open(b, "rb").read(), "aynı tohum → bayt bayt aynı JSON")
    r = subprocess.run([sys.executable, os.path.join(HERE, "senaryo.py"), "--tohum", "7", "--out", b], capture_output=True, text=True)
    ok(r.returncode == 0 and open(a, "rb").read() == open(b, "rb").read(), "komut satırı çıktısı da aynı")
    ok(sn.uret(7)["gercek"]["ned"] != sn.uret(8)["gercek"]["ned"], "farklı tohum → farklı marker")

    print("2. marker çember içinde (4000 tohum)")
    S = [sn.uret(t) for t in range(4000)]
    s0 = S[0]
    R, pay = s0["gorev"]["yaricap_m"], s0["gercek"]["kenar_payi_m"]
    cn, ce = s0["gorev"]["merkez_ned"]
    cx, cy = s0["dunya"]["cember_enu_gz"]
    rmax = max(math.dist(s["gercek"]["ned"], (cn, ce)) for s in S)
    ok(rmax <= R - pay + 1e-6, f"merkez r ≤ R − pay ({rmax:.3f} ≤ {R - pay:g})")
    lv = s0["gercek"]["levha_m"]
    kmax_ned = kmax_enu = 0.0
    for s in S:
        g = s["gercek"]
        for kn, ke in sn.kose_ned(*g["ned"], g["yaw_ned_deg"], lv):           # levha (beyaz boşluk dahil) köşeleri
            kmax_ned = max(kmax_ned, math.dist((kn, ke), (cn, ce)))
        x, y = g["enu_gz"][:2]
        th = g["yaw_gz_rad"]
        for dx, dy in ((-lv / 2, lv / 2), (lv / 2, lv / 2), (lv / 2, -lv / 2), (-lv / 2, -lv / 2)):
            kmax_enu = max(kmax_enu, math.hypot(x + dx * math.cos(th) - dy * math.sin(th) - cx,
                                                y + dx * math.sin(th) + dy * math.cos(th) - cy))
    ok(kmax_ned < R, f"levha köşeleri PX4 NED'de çember içinde (en uzak {kmax_ned:.3f} m < {R:g})")
    ok(kmax_enu < R - 0.6, f"levha köşeleri gz ENU'da çizilen halkanın iç kenarında (en uzak {kmax_enu:.3f} m < {R - 0.6:g})")
    ok(all(s["gercek"]["merkeze_r_m"] <= R - pay for s in S), "merkeze_r_m alanı da sınırda")

    print("3. çerçeve tutarlılığı")
    ref = s0["gorev"]["ned_referansi"]
    mp = MapProjection(ref["lat"], ref["lon"])
    org = (ref["lat"], ref["lon"], ref["alt_m"])
    e1 = max(math.dist(mp.project(s["gercek"]["lat"], s["gercek"]["lon"]), s["gercek"]["ned"]) for s in S[:500])
    e2 = math.dist(mp.project(s0["gorev"]["lat"], s0["gorev"]["lon"]), s0["gorev"]["merkez_ned"])
    ok(max(e1, e2) < 0.01, f"enlem/boylam → NED gidiş-dönüş < 1 cm (marker en çok {e1 * 1e3:.3f} mm, merkez {e2 * 1e3:.3f} mm)")
    e3 = 0.0
    for s in S[:500]:
        g = s["gercek"]
        la, lo, _ = sn.enu_latlon(g["enu_gz"][0], g["enu_gz"][1], 0.0, org)
        e3 = max(e3, math.dist(mp.project(la, lo), g["ned"]))
    ok(e3 < 0.01, f"gz ENU → (WGS84) enlem/boylam → NED = gercek.ned (< 1 cm; en çok {e3 * 1e3:.3f} mm)")
    e4 = 0.0
    for x, y in ((0, 0), (-361.06, 359.95), (500, -800), (-950, 200), (1200, 1200)):
        la, lo, h = sn.enu_latlon(x, y, 0.3, org)
        e4 = max(e4, math.dist(sn.latlon_enu(la, lo, h, org)[:2], (x, y)))
    ok(e4 < 1e-3, f"gz ENU ↔ enlem/boylam gidiş-dönüş < 1 mm ({e4 * 1e6:.3f} µm)")
    try:
        import gz.math7 as gm
        SC = gm.SphericalCoordinates
        sc = SC(SC.EARTH_WGS84, gm.Angle(math.radians(org[0])), gm.Angle(math.radians(org[1])), org[2], gm.Angle(0))
        e5 = 0.0
        for x, y in ((-360, 360), (-950, 200), (800, -600), (-60, -60), (1500, 1500)):
            v = sc.position_transform(gm.Vector3d(x, y, 0), SC.LOCAL2, SC.SPHERICAL)
            la, lo, _ = sn.enu_latlon(x, y, 0.0, org)
            e5 = max(e5, math.dist(mp.project(la, lo), mp.project(math.degrees(v.x()), math.degrees(v.y()))))
        ok(e5 < 1e-3, f"WGS84 uygulaması = gz-math7 SphericalCoordinates LOCAL2 (en çok {e5 * 1e6:.2f} µm)")
    except ImportError:
        print("  (gz.math7 yok — gz-math karşılaştırması atlandı)")
    # 2026-12-14 gerçek gz NavSat sensörü (gz-sim 8.15, ENU (−360, 360) ve (−950, 200)'deki statik modeller)
    navsat = {(-360.0, 360.0): (47.40120899080226, 8.5413945671679912), (-950.0, 200.0): (47.399769274002963, 8.5335787660029716)}
    e6 = max(math.dist(mp.project(*sn.enu_latlon(x, y, 0.0, org)[:2]), mp.project(*ll)) for (x, y), ll in navsat.items())
    ok(e6 < 0.01, f"WGS84 uygulaması = ölçülen gz NavSat (en çok {e6 * 1e3:.3f} mm)")
    fark = mp.project(*navsat[(-360.0, 360.0)])
    ok(abs(fark[1] - (-360.0)) > 0.9, f"(bilgi) ENU (−360, 360) PX4 NED'de ({fark[0]:.3f}, {fark[1]:.3f}): naif varsayım "
                                       f"{math.dist(fark, (360.0, -360.0)):.2f} m yanılır")
    try:
        import numpy as np
        from bap_geo.pose import marker_corners_ned
        g = s0["gercek"]
        k = marker_corners_ned(np.array([*g["ned"], 0.0]), g["boyut_m"], math.radians(g["yaw_ned_deg"]))[:, :2]
        ok(float(np.abs(k - np.array(g["kose_ned"])).max()) < 1e-3, "kose_ned = bap_geo.pose.marker_corners_ned (yaw kuralı aynı)")
    except ImportError:
        print("  (bap_geo.pose yok — köşe kuralı karşılaştırması atlandı)")

    print("4. dağılım (4000 tohum)")
    N = len(S)
    u = [(s["gercek"]["merkeze_r_m"] / (R - pay)) ** 2 for s in S]
    v = [(s["gercek"]["merkeze_aci_deg"] % 360.0) / 360.0 for s in S]
    w = [(s["gercek"]["yaw_ned_deg"] % 360.0) / 360.0 for s in S]
    sinir = 1.63 / math.sqrt(N)
    for ad, x in (("(r/(R−pay))² (alan düzgünlüğü)", u), ("açı", v), ("yaw", w)):
        d = ks_uniform(x)
        ok(d < sinir, f"KS {ad}: D = {d:.4f} < {sinir:.4f}")
    q = [0, 0, 0, 0]
    for s in S:
        dn, de = s["gercek"]["ned"][0] - cn, s["gercek"]["ned"][1] - ce
        q[(dn < 0) * 2 + (de < 0)] += 1
    ok(all(abs(c / N - 0.25) < 0.02 for c in q), f"dörtte bir daireler {q}")
    ic = sum(1 for x in u if x <= 0.25)
    ok(abs(ic / N - 0.25) < 0.02, f"iç yarı yarıçap diski alanın %25'i: {100 * ic / N:.1f} %")

    print("5. sızıntı yok")
    gorevler = {json.dumps(sn.uret(t)["gorev"], sort_keys=True) for t in range(51)}
    ok(len(gorevler) == 1, "gorev bölümü 51 tohumda aynı (tohumdan bağımsız)")
    ok(set(s0["gorev"]) == {"_not", "lat", "lon", "yaricap_m", "merkez_ned", "ned_referansi"}, f"gorev anahtarları {sorted(s0['gorev'])}")
    try:
        import gorev_alani as ga                         # keşif tarafının okuyucusu (varsa): yalnız gorev bölümü
        y = os.path.join(tmp, "ga.json")
        sn.yaz(s0, y)
        oku = ga.senaryo_gorev_oku(y)
        ok(abs(oku["lat"] - s0["gorev"]["lat"]) < 1e-12 and oku["yaricap_m"] == R and
           math.dist(ga.latlon_to_ne(oku["lat"], oku["lon"], ref["lat"], ref["lon"]), s0["gorev"]["merkez_ned"]) < 0.01,
           f"gorev_alani.senaryo_gorev_oku uyumlu: {sorted(oku)}")
    except ImportError:
        print("  (gorev_alani.py yok — okuyucu uyumu atlandı)")
    sizinti = 0
    for s in S[:200]:
        gt = json.dumps(s["gorev"])
        g = s["gercek"]
        for val, fmt in ((g["lat"], ".7f"), (g["lon"], ".7f"), *((v, ".2f") for v in (*g["ned"], *g["enu_gz"][:2], g["yaw_ned_deg"]))):
            if format(val, fmt) in gt:       # enlem/boylam ~1 cm, metre/derece 0,01 çözünürlükte
                sizinti += 1
    ok(sizinti == 0, "marker koordinatları/yaw gorev metninde geçmiyor (200 tohum)")
    ok("OKUMAZ" in s0["gercek"]["_not"], "gercek bölümünde 'keşif/kamikaze kodu okumaz' notu var")

    print("6. denetim")
    ok(s0["denetim"]["ihlaller"] == [], f"varsayılan merkez {s0['gorev']['merkez_ned']}: ihlal yok")
    d = sn.denetim((160.0, 40.0), 100.0)
    ok(len(d["ihlaller"]) > 0, f"direk K'ya yakın merkez reddedilir: {d['ihlaller']}")
    try:
        sn.uret(1, kenar_payi=1.0)
        ok(False, "levhayı taşıran kenar payı reddedilir")
    except ValueError:
        ok(True, "levhayı taşıran kenar payı (1 m < 1,886 m) reddedilir")
    r = subprocess.run([sys.executable, os.path.join(HERE, "senaryo.py"), "--tohum", "1", "--cember-n", "160", "--cember-e", "40",
                        "--out", os.path.join(tmp, "kotu.json")], capture_output=True, text=True)
    ok(r.returncode != 0 and not os.path.exists(os.path.join(tmp, "kotu.json")), "ihlalli senaryo --zorla olmadan yazılmaz")

    print("7. dünya üretimi")
    MIA = os.path.join(W, "make_iha_arena.py")
    out = os.path.join(W, f".senaryo_test_{os.getpid()}.sdf")
    try:
        r = subprocess.run([sys.executable, MIA, "--senaryo", a, "--out", out], capture_output=True, text=True)
        ok(r.returncode == 0, "make_iha_arena --senaryo çalıştı")
        t = open(out, encoding="utf-8").read()
        g = sn.oku(a)
        m = re.search(r"<model name='arena_aruco_hedef'><static>true</static><pose>([^<]+)</pose>", t)
        p = [float(x) for x in m.group(1).split()] if m else []
        ok(bool(p) and math.dist(p[:3], g["gercek"]["enu_gz"]) < 1e-5 and abs(p[5] - g["gercek"]["yaw_gz_rad"]) < 1e-6,
           f"marker model pozu = senaryo gz ENU/yaw {p}")
        m = re.search(r"<model name='arena_halka'><static>true</static><pose>([^<]+)</pose>", t)
        p = [float(x) for x in m.group(1).split()] if m else []
        ok(bool(p) and math.dist(p[:2], g["dunya"]["cember_enu_gz"]) < 1e-5, f"halka model pozu = çember merkezi {p[:2]}")
        ok(t.count("<model name='arena_halka'>") == 1, "tek halka (eski merkez halkası yok)")
        ok('<world name="default">' in t, "dünya adı 'default'")
        ok(sn.dunya_orijini(out) == sn.dunya_orijini(os.path.join(W, "iha_arena_aruco.sdf")), "spherical_coordinates aynı")
        dokular = set(re.findall(r"<albedo_map>([^<]+)</albedo_map>", t))
        ok(dokular and all(not d.startswith("/") and os.path.isfile(os.path.join(W, d)) for d in dokular),
           f"doku yolları göreli ve dosyalar var: {sorted(dokular)}")
        sayi = re.search(r"= (\d+) varlık", r.stdout)
        ok(sayi and int(sayi.group(1)) <= 150, f"varlık {sayi.group(1) if sayi else '?'} ≤ 150")
        r = subprocess.run([sys.executable, MIA, "--senaryo", a, "--gercekci", "--out", out], capture_output=True, text=True)
        t = open(out, encoding="utf-8").read()
        ok(r.returncode == 0 and "arena_halka" not in t and "arena_aruco_hedef" in t and "zemin_gercek_" in t,
           "--gercekci senaryo dünyası (ortofoto karoları, halkasız)")
        r = subprocess.run([sys.executable, MIA, "--senaryo", a, "--hedef", "qr", "--out", out], capture_output=True, text=True)
        ok(r.returncode != 0, "--senaryo ile --hedef qr reddedilir")
        subprocess.run([sys.executable, MIA, "--senaryo", a, "--out", out], capture_output=True, text=True)
        try:
            r = subprocess.run(["gz", "sdf", "-k", out], capture_output=True, text=True,
                               env={**os.environ, "GZ_CONFIG_PATH": "/usr/share/gz"}, timeout=60)
            ok("Valid" in r.stdout, "gz sdf -k: Valid")
        except FileNotFoundError:
            print("  (gz yok — gz sdf -k atlandı)")
        for argv, hedef in (([], "iha_arena.sdf"), (["--zemin", "dokulu"], "iha_arena_v2.sdf"),
                            (["--zemin", "dokulu", "--hedef", "aruco"], "iha_arena_aruco.sdf"), (["--gercekci"], "iha_arena_gercek.sdf")):
            r = subprocess.run([sys.executable, MIA, *argv, "--out", out], capture_output=True, text=True)
            ok(r.returncode == 0 and open(out, "rb").read() == open(os.path.join(W, hedef), "rb").read(),
               f"eski üretim {argv or '(argümansız)'} → {hedef} ile BAYT BAYT aynı")
    finally:
        if os.path.exists(out):
            os.remove(out)

    print(f"\n{n_ok} ✔, {len(hata)} ✘")
    for h in hata:
        print("  ✘", h)
    sys.exit(1 if hata else 0)


if __name__ == "__main__":
    main()
