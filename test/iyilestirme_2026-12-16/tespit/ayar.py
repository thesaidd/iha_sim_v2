#!/usr/bin/env python3
"""ayar.py — "gerçekçi" kamera gürültüsünde ArUco tespitini artıran dedektör / ön işleme ayarlarının çevrimdışı taraması.

Girdi: kare_yakala.py'nin ham gz ROI kareleri (kareler/poz_*.npz; doğrulama kümesi kareler/dogrulama/). Her kareye
``--tohum`` farklı gürültü tohumuyla gs_kamera zinciri uygulanır: Gauss bulanıklık σ 1,0 px → RGGB mozaik → shot 8 / read
3 DN → 8 bit (gs_kamera.isle ile birebir; distorsiyon ROI'de ihmal, tam kare denetimi ``--tam``). Varyant = demozaik ×
gri dönüşüm × ön işleme × OpenCV DetectorParameters değişikliği. Aynı gürültülü ham mozaik tüm varyantlara verilir
(eşleştirilmiş karşılaştırma).

Ölçüler (varyant başına; doğru tespit = id 0 ve 4 köşe gerçeğe < 3 px, run_synth.OK_PX):
  tespit    : doğru tespitli (kare × tohum) / toplam,
  köşe RMS  : doğru tespitlerde köşe − gerçek (gz ideal iğne deliği; kare_yakala.K_GZ) kök ortalama kare [px],
  içe bias  : (gerçek kenar − ölçülen kenar)/2 ortalaması [px/köşe] (köşe RMS'in sistematik kısmı),
  titreşim  : aynı ham kare + farklı gürültü tohumları arası köşe std'si, havuzlanmış (köşe ve eksen başına) [px],
  sahte     : ROI'de id ≠ 0 tespit + id 0 ama köşe ≥ 3 px (dedektör target_ids'siz koşar).
ROI 200 px olduğundan minMarkerPerimeterRate / maxMarkerPerimeterRate tam kare (1456 px) eşdeğerine ölçeklenir.

Kullanım:
  ~/bapp/.venv-ros/bin/python test/iyilestirme_2026-12-16/tespit/ayar.py [--tohum 4] [--varyant grup] [--cikis sonuc_ayar.json]
  ... ayar.py --kume dogrulama --varyant aday --tohum 8      # ayrı doğrulama kümesi, yalnız aday varyantlar
  ... ayar.py --tam --tohum 4                                 # tam karelerde (tam_*.png) Geometri + ön ayar denetimi
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import cv2  # noqa: E402
import numpy as np  # noqa: E402

SIM = os.path.expanduser("~/sim/iha_sim_v2")
sys.path.insert(0, SIM)
sys.path.insert(0, os.path.expanduser(os.environ.get("BAPP", "~/bapp")))
import gs_kamera as g  # noqa: E402
from bap_geo import aruco as A  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
W_FULL = 1456
OK_PX = 3.0
SHOT, READ, BLUR = g.GERCEKCI_SHOT, g.GERCEKCI_READ, g.GERCEKCI_BULANIKLIK


# ---------------------------------------------------------------------------
# Varyantlar
# ---------------------------------------------------------------------------
def V(ad, demoz="bilineer", gri="bgr", on=None, p=None, incelt="ic", preset=None):
    """demoz: bilineer | ea | vng | bayergri;  gri: bgr (BGR2GRAY) | yesil;  on: None | ("gauss", σ) | ("bilateral", d, sc, ss)
    | ("median", k) | ("buyut", 2, interp);  p: DetectorParameters değişiklikleri;  incelt: ic (OpenCV, ön işlenmiş
    görüntüde) | ham (OpenCV inceltmesi kapalı, cv2.cornerSubPix ön işlenmemiş gride, OpenCV'nin kendi pencere kuralıyla);
    preset: bapp MarkerDetector(preset=...) ile (diğer alanlar yok sayılır)."""
    return {"ad": ad, "demoz": demoz, "gri": gri, "on": on, "p": p or {}, "incelt": incelt, "preset": preset}


TABAN = V("taban (varsayılan)")
GRUPLAR = {
    "esik": [
        TABAN,
        V("aTWin 3–23 adım 4", p=dict(adaptiveThreshWinSizeStep=4)),
        V("aTWin 5–15 adım 5", p=dict(adaptiveThreshWinSizeMin=5, adaptiveThreshWinSizeMax=15, adaptiveThreshWinSizeStep=5)),
        V("aTWin 7–35 adım 7", p=dict(adaptiveThreshWinSizeMin=7, adaptiveThreshWinSizeMax=35, adaptiveThreshWinSizeStep=7)),
        V("aTWin 3–43 adım 10", p=dict(adaptiveThreshWinSizeMax=43)),
        V("aTWin 13–33 adım 10", p=dict(adaptiveThreshWinSizeMin=13, adaptiveThreshWinSizeMax=33)),
        V("aTC 4", p=dict(adaptiveThreshConstant=4)),
        V("aTC 10", p=dict(adaptiveThreshConstant=10)),
        V("aTC 14", p=dict(adaptiveThreshConstant=14)),
        V("aTC 20", p=dict(adaptiveThreshConstant=20)),
    ],
    "aday_bit": [
        TABAN,
        V("polyApprox 0,05", p=dict(polygonalApproxAccuracyRate=0.05)),
        V("polyApprox 0,08", p=dict(polygonalApproxAccuracyRate=0.08)),
        V("ignoredMargin 0,25", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.25)),
        V("ignoredMargin 0,35", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.35)),
        V("pxPerCell 8", p=dict(perspectiveRemovePixelPerCell=8)),
        V("pxPerCell 8 + margin 0,3", p=dict(perspectiveRemovePixelPerCell=8, perspectiveRemoveIgnoredMarginPerCell=0.3)),
        V("minOtsuStdDev 2", p=dict(minOtsuStdDev=2.0)),
        V("minOtsuStdDev 15", p=dict(minOtsuStdDev=15.0)),
        V("borderBitsRate 0,5", p=dict(maxErroneousBitsInBorderRate=0.5)),
        V("minCornerDist 0,02", p=dict(minCornerDistanceRate=0.02)),
        V("minPerimRate 0,015", p=dict(minMarkerPerimeterRate=0.015)),
    ],
    "on_isleme": [
        TABAN,
        V("Gauss σ0,5", on=("gauss", 0.5)),
        V("Gauss σ0,7", on=("gauss", 0.7)),
        V("Gauss σ1,0", on=("gauss", 1.0)),
        V("Gauss σ1,5", on=("gauss", 1.5)),
        V("Gauss σ0,7 / ham incelt", on=("gauss", 0.7), incelt="ham"),
        V("Gauss σ1,0 / ham incelt", on=("gauss", 1.0), incelt="ham"),
        V("bilateral 5/25/3", on=("bilateral", 5, 25, 3)),
        V("bilateral 5/50/3", on=("bilateral", 5, 50, 3)),
        V("median 3", on=("median", 3)),
        V("median 3 / ham incelt", on=("median", 3), incelt="ham"),
        V("2× büyütme (lineer)", on=("buyut", 2, cv2.INTER_LINEAR)),
        V("2× büyütme (kübik)", on=("buyut", 2, cv2.INTER_CUBIC)),
        V("yeşil kanal", gri="yesil"),
    ],
    # OpenCV _extractBits: hücre = perspectiveRemovePixelPerCell px, kenar payı = int(hücre × IgnoredMarginPerCell) px
    # (varsayılan 4 × 0,13 → 0 px: hücrenin tamamı, geçiş bölgesi dahil, Otsu sayımına girer).
    "marj": [
        TABAN,
        V("ppc 4, marj 0,2 (0 px)", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.2)),
        V("ppc 4, marj 0,3 (1 px, iç 2/4)", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3)),
        V("ppc 4, marj 0,45 (1 px, iç 2/4)", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.45)),
        V("ppc 6, marj 0,13 (0 px)", p=dict(perspectiveRemovePixelPerCell=6)),
        V("ppc 6, marj 0,2 (1 px, iç 4/6)", p=dict(perspectiveRemovePixelPerCell=6, perspectiveRemoveIgnoredMarginPerCell=0.2)),
        V("ppc 6, marj 0,34 (2 px, iç 2/6)", p=dict(perspectiveRemovePixelPerCell=6, perspectiveRemoveIgnoredMarginPerCell=0.34)),
        V("ppc 8, marj 0,13 (1 px, iç 6/8)", p=dict(perspectiveRemovePixelPerCell=8)),
        V("ppc 8, marj 0,3 (2 px, iç 4/8)", p=dict(perspectiveRemovePixelPerCell=8, perspectiveRemoveIgnoredMarginPerCell=0.3)),
        V("ppc 8, marj 0,4 (3 px, iç 2/8)", p=dict(perspectiveRemovePixelPerCell=8, perspectiveRemoveIgnoredMarginPerCell=0.4)),
        V("ppc 10, marj 0,3 (3 px, iç 4/10)", p=dict(perspectiveRemovePixelPerCell=10, perspectiveRemoveIgnoredMarginPerCell=0.3)),
        V("marj 0,3 + aTWin 7–35/7", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3, adaptiveThreshWinSizeMin=7,
                                             adaptiveThreshWinSizeMax=35, adaptiveThreshWinSizeStep=7)),
        V("marj 0,3 + aTWin 3–43/10", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3, adaptiveThreshWinSizeMax=43)),
        V("marj 0,3 + demozaik VNG", demoz="vng", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3)),
    ],
    # marj 0,3 sabit; uyarlamalı eşik pencereleri (pencere sayısı = hız: varsayılan 3, 13, 23 → 3 pencere)
    "pencere": [
        TABAN,
        V("marj 0,3", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3)),
        V("marj 0,3 + aTWin 5–25/10", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3, adaptiveThreshWinSizeMin=5,
                                              adaptiveThreshWinSizeMax=25)),
        V("marj 0,3 + aTWin 7–27/10", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3, adaptiveThreshWinSizeMin=7,
                                              adaptiveThreshWinSizeMax=27)),
        V("marj 0,3 + aTWin 9–29/10", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3, adaptiveThreshWinSizeMin=9,
                                              adaptiveThreshWinSizeMax=29)),
        V("marj 0,3 + aTWin 7–23/8", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3, adaptiveThreshWinSizeMin=7,
                                             adaptiveThreshWinSizeMax=23, adaptiveThreshWinSizeStep=8)),
        V("marj 0,3 + aTWin 7–35/7", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3, adaptiveThreshWinSizeMin=7,
                                             adaptiveThreshWinSizeMax=35, adaptiveThreshWinSizeStep=7)),
        V("marj 0,3 + aTWin 13–33/10", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3, adaptiveThreshWinSizeMin=13,
                                               adaptiveThreshWinSizeMax=33)),
    ],
    "demozaik": [
        TABAN,
        V("demozaik EA", demoz="ea"),
        V("demozaik VNG", demoz="vng"),
        V("Bayer→gri (OpenCV)", demoz="bayergri"),
    ],
}


def _aday():
    return [
        TABAN,
        V("marj 0,3", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3)),
        V("marj 0,3 + aTWin 7–27/10", p=dict(perspectiveRemoveIgnoredMarginPerCell=0.3, adaptiveThreshWinSizeMin=7,
                                              adaptiveThreshWinSizeMax=27)),
        V("bapp preset gercekci", preset="gercekci"),
    ]


def varyantlar(ad: str) -> list[dict]:
    if ad == "hepsi":
        out, seen = [], set()
        for vs in GRUPLAR.values():
            for v in vs:
                if v["ad"] not in seen:
                    seen.add(v["ad"])
                    out.append(v)
        return out
    if ad == "aday":
        return _aday()
    if ad in GRUPLAR:
        return GRUPLAR[ad]
    raise SystemExit(f"bilinmeyen varyant grubu {ad}; {', '.join(['hepsi', 'aday', *GRUPLAR])}")


# ---------------------------------------------------------------------------
# İşleme ve tespit
# ---------------------------------------------------------------------------
def ham_mozaik(rgb: np.ndarray, rng: np.random.Generator, shot=SHOT, read=READ, blur=BLUR) -> np.ndarray:
    """gs_kamera.isle'nin demozaikten önceki kısmı (geo yok): bulanıklık → RGGB → shot/read gürültüsü."""
    x = cv2.GaussianBlur(rgb, (0, 0), blur) if blur > 0 else rgb
    return g.gurultu(g.bayer_rggb(x), shot, read, rng)


def gri_goruntu(raw: np.ndarray, v: dict) -> np.ndarray:
    if v["demoz"] == "bayergri":
        return cv2.cvtColor(raw, cv2.COLOR_BayerBG2GRAY)
    code = {"bilineer": cv2.COLOR_BayerBG2BGR, "ea": cv2.COLOR_BayerBG2BGR_EA, "vng": cv2.COLOR_BayerBG2BGR_VNG}[v["demoz"]]
    bgr = cv2.cvtColor(raw, code)
    return bgr[..., 1].copy() if v["gri"] == "yesil" else cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)


_DET: dict = {}


def dedektor(v: dict, roi_px: int):
    key = (v["ad"], roi_px)
    if key in _DET:
        return _DET[key]
    if v["preset"]:
        d = A.MarkerDetector(preset=v["preset"])
        p = d.detector.getDetectorParameters()
        olcek = W_FULL / roi_px
        p.minMarkerPerimeterRate *= olcek
        p.maxMarkerPerimeterRate *= olcek
        d.detector.setDetectorParameters(p)
        _DET[key] = ("bapp", d)
        return _DET[key]
    p = A.make_detector_params()
    for k, val in v["p"].items():
        setattr(p, k, val)
    olcek = W_FULL / roi_px
    p.minMarkerPerimeterRate *= olcek
    p.maxMarkerPerimeterRate *= olcek
    if v["incelt"] == "ham":
        p.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_NONE
    _DET[key] = ("cv", cv2.aruco.ArucoDetector(A.make_dictionary(), p), p)
    return _DET[key]


def tespit(gray: np.ndarray, v: dict) -> list[tuple[int, np.ndarray]]:
    """Varyantla tüm tespitler [(id, köşeler (4,2) — gray'in piksel koordinatında)]."""
    d = dedektor(v, gray.shape[1])
    if d[0] == "bapp":
        return d[1].detect_all(gray)
    det, p = d[1], d[2]
    on = v["on"]
    img, olcek = gray, 1.0
    if on is not None:
        if on[0] == "gauss":
            img = cv2.GaussianBlur(gray, (0, 0), on[1])
        elif on[0] == "bilateral":
            img = cv2.bilateralFilter(gray, on[1], on[2], on[3])
        elif on[0] == "median":
            img = cv2.medianBlur(gray, on[1])
        elif on[0] == "buyut":
            olcek = float(on[1])
            img = cv2.resize(gray, None, fx=olcek, fy=olcek, interpolation=on[2])
    corners, ids, _ = det.detectMarkers(img)
    out = []
    if ids is None:
        return out
    for c, i in zip(corners, ids.ravel()):
        c = c.reshape(4, 2).astype(np.float64)
        if olcek != 1.0:
            c = (c + 0.5) / olcek - 0.5
        if v["incelt"] == "ham":
            # OpenCV 5 CORNER_REFINE_SUBPIX pencere kuralı: max(1, round(rel·modül)) ∧ cornerRefinementWinSize
            side = float(np.linalg.norm(np.roll(c, -1, 0) - c, axis=1).mean())
            win = min(max(1, int(round(p.relativeCornerRefinmentWinSize * side / 6.0))), p.cornerRefinementWinSize)
            c = cv2.cornerSubPix(gray, c.reshape(-1, 1, 2).astype(np.float32), (win, win), (-1, -1),
                                 (cv2.TERM_CRITERIA_MAX_ITER | cv2.TERM_CRITERIA_EPS, p.cornerRefinementMaxIterations,
                                  p.cornerRefinementMinAccuracy)).reshape(4, 2).astype(np.float64)
        out.append((int(i), c))
    return out


def eslestir(c: np.ndarray, truth: np.ndarray) -> np.ndarray:
    k = min(range(4), key=lambda k: float(np.sum((np.roll(c, k, 0) - truth) ** 2)))
    return np.roll(c, k, 0)


# ---------------------------------------------------------------------------
# İş (süreç başına bir poz dosyası)
# ---------------------------------------------------------------------------
def poz_isi(job: dict) -> dict:
    cv2.setNumThreads(1)
    z = np.load(job["dosya"])
    roi, xy, kose = z["roi"], z["roi_xy"], z["kose"]
    truth = kose - xy
    vs = job["vs"]
    res = {v["ad"]: {"n": 0, "ok": 0, "err": [], "ice": [], "sahte": 0, "sahte_id": {}, "kose": {}} for v in vs}
    for fi, rgb in enumerate(roi):
        for s in range(job["tohum"]):
            rng = np.random.default_rng([job["seed"], job["poz"], fi, s])
            raw = ham_mozaik(rgb, rng, *job["gurultu"])
            grays = {}
            for v in vs:
                kk = (v["demoz"], v["gri"])
                if kk not in grays:
                    grays[kk] = gri_goruntu(raw, v)
                r = res[v["ad"]]
                r["n"] += 1
                found = False
                for i, c in tespit(grays[kk], v):
                    if i == 0:
                        cc = eslestir(c, truth)
                        if np.abs(cc - truth).max() < OK_PX and not found:
                            found = True
                            e = cc - truth
                            r["err"].append(e.tolist())
                            kt = np.linalg.norm(truth - np.roll(truth, -1, 0), axis=1).mean()
                            ko = np.linalg.norm(cc - np.roll(cc, -1, 0), axis=1).mean()
                            r["ice"].append(float((kt - ko) / 2))
                            r["kose"].setdefault(fi, []).append(cc.tolist())
                            continue
                    r["sahte"] += 1
                    r["sahte_id"][i] = r["sahte_id"].get(i, 0) + 1
                r["ok"] += found
    meta = {k: float(z[k]) for k in ("h", "dl", "da", "psi")}
    meta["egim"] = float(z["egim"]) if "egim" in z else 0.0
    meta["kenar_px"] = float(np.linalg.norm(truth - np.roll(truth, -1, 0), axis=1).mean())
    return {"poz": job["poz"], "meta": meta, "res": res}


def ozetle(sonuclar: list[dict], vs: list[dict]) -> list[dict]:
    rows = []
    taban_ok = None
    for v in vs:
        n = sum(s["res"][v["ad"]]["n"] for s in sonuclar)
        ok = sum(s["res"][v["ad"]]["ok"] for s in sonuclar)
        err = np.array([e for s in sonuclar for e in s["res"][v["ad"]]["err"]]).reshape(-1, 4, 2)
        ice = [x for s in sonuclar for x in s["res"][v["ad"]]["ice"]]
        sahte = sum(s["res"][v["ad"]]["sahte"] for s in sonuclar)
        # titreşim: aynı ham kare, tohumlar arası (≥ 2 tespit) köşe std'si → havuzlanmış varyans
        ss, dof = 0.0, 0
        # poz içi (kareler × tohumlar) titreşim: gercekci_olcum.py tanımı
        ssp, dofp = 0.0, 0
        for s in sonuclar:
            allp = []
            for fi, cs in s["res"][v["ad"]]["kose"].items():
                a = np.array(cs)
                allp.extend(cs)
                if len(a) >= 2:
                    ss += float(((a - a.mean(0)) ** 2).sum())
                    dof += (len(a) - 1) * 8
            if len(allp) >= 3:
                a = np.array(allp)
                ssp += float(((a - a.mean(0)) ** 2).sum())
                dofp += (len(a) - 1) * 8
        # poz başına tespit oranları → en kötü poz grubu
        okv = np.array([s["res"][v["ad"]]["ok"] / max(1, s["res"][v["ad"]]["n"]) for s in sonuclar])
        row = {"ad": v["ad"], "n": n, "ok": ok, "oran": ok / n if n else float("nan"),
               "kose_rms": float(np.sqrt(np.mean(np.sum(err ** 2, 2)))) if len(err) else float("nan"),
               "ice_bias": float(np.mean(ice)) if ice else float("nan"),
               "titresim_tohum": float(np.sqrt(ss / dof)) if dof else float("nan"),
               "titresim_poz": float(np.sqrt(ssp / dofp)) if dofp else float("nan"),
               "sahte": sahte, "en_kotu_poz": float(okv.min()) if len(okv) else float("nan"),
               "poz_lt_75": int((okv < 0.75).sum())}
        sid: dict = {}
        for s in sonuclar:
            for i, k in s["res"][v["ad"]]["sahte_id"].items():
                sid[i] = sid.get(i, 0) + k
        row["sahte_id"] = dict(sorted(sid.items(), key=lambda x: -x[1]))
        if taban_ok is None:
            taban_ok = {s["poz"]: s["res"][v["ad"]]["ok"] for s in sonuclar}
        # eşleştirilmiş fark: tabanın tespit edip bunun kaçırdığı / tersi (kare × tohum)
        row["kazanc"] = row["ok"] - sum(taban_ok.values())
        rows.append(row)
    return rows


def kirilim(sonuclar: list[dict], ad: str, anahtar: str) -> dict:
    out = {}
    for s in sonuclar:
        k = s["meta"][anahtar]
        k = round(k / 10) * 10 if anahtar == "dl" else k
        o = out.setdefault(k, [0, 0])
        o[0] += s["res"][ad]["ok"]
        o[1] += s["res"][ad]["n"]
    return {k: (v[0], v[1]) for k, v in sorted(out.items())}


def tam_kare(a, vs):
    """Tam karelerde (tam_*.png): gs_kamera.isle TAM gerçekçi zincir (distorsiyon + boresight + bulanıklık + gürültü)."""
    import json as _j
    kal = _j.load(open(os.path.join(SIM, "kalibrasyon/w_nadir_10_sim.json")))
    geo = g.Geometri(kal["K"], g.GERCEKCI_DISTORSIYON, kal["width"], kal["height"], g.GERCEKCI_BORESIGHT_DEG)
    dosyalar = sorted(glob.glob(os.path.join(a.kareler, "tam_*.png")) + glob.glob(os.path.join(a.kareler, "dogrulama", "tam_*.png")))
    sayac = {v["ad"]: [0, 0, 0] for v in vs}   # tespit id 0, n, diğer id
    t0 = time.perf_counter()
    for f in dosyalar:
        rgb = cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGB)
        for s in range(a.tohum):
            rng = np.random.default_rng([a.seed, 777, s, len(f)])
            bgr = g.isle(rgb, SHOT, READ, rng, geo, BLUR)
            gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
            for v in vs:
                if v["demoz"] != "bilineer" or v["gri"] != "bgr":
                    continue
                d = tespit(gray, v)
                sayac[v["ad"]][0] += any(i == 0 for i, _ in d)
                sayac[v["ad"]][1] += 1
                sayac[v["ad"]][2] += sum(i != 0 for i, _ in d)
    print(f"tam kare: {len(dosyalar)} kare × {a.tohum} tohum, {time.perf_counter() - t0:.0f} s")
    for ad, (k, n, o) in sayac.items():
        if n:
            print(f"  {ad:40s} id0 {k}/{n}  diğer id {o}")
    return {ad: {"id0": k, "n": n, "diger_id": o} for ad, (k, n, o) in sayac.items() if n}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kareler", default=os.path.join(HERE, "kareler"))
    ap.add_argument("--kume", choices=("ayar", "dogrulama"), default="ayar")
    ap.add_argument("--varyant", default="hepsi")
    ap.add_argument("--tohum", type=int, default=4, help="kare başına gürültü tohumu")
    ap.add_argument("--seed", type=int, default=20261216)
    ap.add_argument("--is", dest="isci", type=int, default=os.cpu_count())
    ap.add_argument("--tam", action="store_true", help="yalnız tam kare denetimi")
    ap.add_argument("--gurultu", type=float, nargs=3, default=(SHOT, READ, BLUR), metavar=("SHOT", "READ", "BULANIKLIK"),
                    help="gürültü/bulanıklık (stres testi); varsayılan gs_kamera --gercekci")
    ap.add_argument("--cikis", default=None, help="JSON (varsayılan sonuc_<kume>_<varyant>.json)")
    a = ap.parse_args()
    vs = varyantlar(a.varyant)
    if a.tam:
        r = tam_kare(a, vs)
        json.dump(r, open(a.cikis or os.path.join(HERE, f"sonuc_tam_{a.varyant}.json"), "w"), ensure_ascii=False, indent=1)
        return
    d = a.kareler if a.kume == "ayar" else os.path.join(a.kareler, "dogrulama")
    dosyalar = sorted(glob.glob(os.path.join(d, "poz_*.npz")))
    jobs = [{"dosya": f, "poz": i, "vs": vs, "tohum": a.tohum, "seed": a.seed, "gurultu": tuple(a.gurultu)}
            for i, f in enumerate(dosyalar)]
    t0 = time.perf_counter()
    with ProcessPoolExecutor(a.isci) as ex:
        sonuclar = list(ex.map(poz_isi, jobs))
    n_kare = sum(len(np.load(f)["roi"]) for f in dosyalar)
    rows = ozetle(sonuclar, vs)
    print(f"{a.kume}: {len(dosyalar)} poz, {n_kare} kare × {a.tohum} tohum, {len(vs)} varyant, gürültü {a.gurultu}, "
          f"{time.perf_counter() - t0:.0f} s")
    print(f"{'varyant':40s} {'tespit':>14s} {'kazanç':>7s} {'köşe RMS':>8s} {'içe':>6s} {'tit.toh':>7s} {'tit.poz':>7s} "
          f"{'sahte':>5s} {'kötü poz':>8s}")
    for r in rows:
        print(f"{r['ad']:40s} {r['ok']:5d}/{r['n']:5d} %{100 * r['oran']:4.1f} {r['kazanc']:+7d} {r['kose_rms']:8.3f} "
              f"{r['ice_bias']:6.3f} {r['titresim_tohum']:7.3f} {r['titresim_poz']:7.3f} {r['sahte']:5d} "
              f"%{100 * r['en_kotu_poz']:5.1f}/{r['poz_lt_75']}  {r['sahte_id'] if r['sahte'] else ''}")
    kir = {v["ad"]: {k: kirilim(sonuclar, v["ad"], k) for k in ("h", "psi", "dl", "egim")} for v in vs}
    for ad in (vs[0]["ad"], vs[-1]["ad"]):
        print(f"kırılım [{ad}]:", {k: {kk: f"{o}/{n}" for kk, (o, n) in vv.items()} for k, vv in kir[ad].items()})
    ek = "" if tuple(a.gurultu) == (SHOT, READ, BLUR) else "_g" + "_".join(f"{x:g}" for x in a.gurultu)
    out = a.cikis or os.path.join(HERE, f"sonuc_{a.kume}_{a.varyant}{ek}.json")
    json.dump({"kume": a.kume, "poz": len(dosyalar), "kare": n_kare, "tohum": a.tohum, "seed": a.seed,
               "gurultu": dict(zip(("shot", "read", "bulaniklik"), a.gurultu)),
               "satirlar": rows, "kirilim": {ad: {k: {str(kk): list(o) for kk, o in vv.items()} for k, vv in d_.items()}
                                              for ad, d_ in kir.items()}},
              open(out, "w"), ensure_ascii=False, indent=1)
    print("yazıldı:", out)


if __name__ == "__main__":
    main()
