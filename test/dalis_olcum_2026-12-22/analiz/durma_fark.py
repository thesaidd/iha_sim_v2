#!/usr/bin/env python3
"""durma_fark.py — Dalış durma mesafesinde PX4 kestirimi ile Gazebo gerçeği arasındaki farkın ayrıştırması.

Girdi: bir ya da daha çok tam görev koşu klasörü (tam_degerlendirme.json + senaryo.json + sonuc.jsonl +
aruco_log/gercek_poz.csv). Ölçülenler, hepsi gz ENU metrelerinde (harita izdüşümü yok):

  1. Durma anında (durma.t_sim) gerçek 3B/yatay mesafe ve PX4 kestirimi ile farkı,
  2. Farkın ayrıştırması: uav1'in kendi konum hatası, hedef kestirim hatası,
  3. uav1 EKF orijininin GNSS biası b1 = (PX4 ref_latlon) − (gerçek doğma noktası),
  4. Gerçek ıskalama vektörü (uçak − marker) ile e − b1 karşılaştırması; dalış eksenine göre boyuna/yanal ayrışım.

Kullanım: ~/bapp/.venv-ros/bin/python durma_fark.py <kosu...> [--spawn-enu -950 200 0.5] [--json cikti.json]
"""
import argparse
import importlib.util
import json
import math
import os
import sys

import numpy as np

SIM = os.path.expanduser("~/sim/iha_sim_v2")
sys.path[:0] = [SIM, os.path.join(SIM, "gz_worlds"), os.path.expanduser(os.environ.get("BAPP", "~/bapp"))]
import senaryo as sn  # noqa: E402
from bap_geo.geodesy import MapProjection  # noqa: E402

_spec = importlib.util.spec_from_file_location("dt", os.path.join(SIM, "test/gorev_tam_2026-12-15/degerlendir_tam.py"))
dt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dt)


def olc(K, spawn_enu):
    K = os.path.abspath(K)
    td = json.load(open(os.path.join(K, "tam_degerlendirme.json"), encoding="utf-8"))
    S = sn.oku(os.path.join(K, "senaryo.json"))
    gc = S["gercek"]
    orijin = sn.dunya_orijini(os.path.join(SIM, S["dunya"]["kaynak_sdf"]))
    son = json.loads(open(os.path.join(K, "sonuc.jsonl"), encoding="utf-8").readlines()[-1])
    durma = son.get("durma") or {}
    g1 = dt.gercek_oku(os.path.join(K, "aruco_log/gercek_poz.csv"), "advanced_plane_1", orijin)
    mk = np.array(gc["enu_gz"], float)
    o = {"kosu": os.path.basename(K), "tohum": gc["tohum"], "durum": td.get("durum")}
    o["durma_gercek"] = td.get("dalis_durma_gercek") or dt.durma_gercek(g1, durma, gc, orijin)

    # uav1 EKF orijininin GNSS biası: PX4'ün bildirdiği ref ile gerçek doğma noktası arasındaki fark
    ref = durma.get("ref_latlon_alt")
    b1 = None
    if ref and all(v is not None and math.isfinite(v) for v in ref):
        ref_enu = np.array(sn.latlon_enu(ref[0], ref[1], ref[2], orijin))
        b1 = ref_enu[:2] - np.array(spawn_enu[:2], float)
        o["uav1_ekf_orijin_biasi"] = {"dogu_m": round(float(b1[0]), 3), "kuzey_m": round(float(b1[1]), 3),
                                      "buyukluk_m": round(float(np.linalg.norm(b1)), 3),
                                      "ref_enu": [round(float(v), 2) for v in ref_enu],
                                      "gercek_spawn_enu": list(spawn_enu)}

    # Gerçek ıskalama: hedefe en yakın yatay geçiş anı (dalış + pull-up penceresi)
    t1, enu1, _, _ = g1
    yak = np.hypot(enu1[:, 0] - mk[0], enu1[:, 1] - mk[1]) < 250.0
    idx = np.where(yak)[0]
    i = idx[int(np.argmin(np.hypot(enu1[idx, 0] - mk[0], enu1[idx, 1] - mk[1])))]
    iska = enu1[i, :2] - mk[:2]
    o["gercek_en_yakin_yatay"] = {"m": round(float(np.linalg.norm(iska)), 2), "t_sim": round(float(t1[i]), 2),
                                 "irtifa_m": round(float(enu1[i, 2]), 2),
                                 "vektor_dogu_kuzey_m": [round(float(v), 2) for v in iska]}

    # e: son kilitli hedef kestiriminin gerçek marker'a göre hatası (dalışın nişan aldığı nokta)
    e = None
    hed = durma.get("hedef_ned")
    if hed and ref:
        la, lo = MapProjection(ref[0], ref[1]).reproject(hed[0], hed[1])
        h_enu = np.array(sn.latlon_enu(la, lo, ref[2], orijin))
        e = h_enu[:2] - mk[:2]
        o["hedef_kestirim_hatasi"] = {"m": round(float(np.linalg.norm(e)), 2),
                                     "vektor_dogu_kuzey_m": [round(float(v), 2) for v in e]}

    # Model: gerçek ıskalama ≈ e − b1 (uav1 kendi EKF çerçevesinde nişan aldığı için orijin biası eklenir)
    if e is not None and b1 is not None:
        tahmin = e - b1
        o["model_e_eksi_b1"] = {"m": round(float(np.linalg.norm(tahmin)), 2),
                               "vektor_dogu_kuzey_m": [round(float(v), 2) for v in tahmin],
                               "olculen_iskalama_ile_fark_m": round(float(np.linalg.norm(tahmin - iska)), 2)}
        yon = math.radians(90.0 - (son.get("plan") or {}).get("yon_deg", 0.0))   # NED kerteriz → ENU açısı
        d_hat = np.array([math.cos(yon), math.sin(yon)])
        n_hat = np.array([-d_hat[1], d_hat[0]])
        o["iskalama_dalis_ekseninde"] = {"boyuna_m": round(float(iska @ d_hat), 2),
                                        "yanal_m": round(float(iska @ n_hat), 2)}
    return o


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kosular", nargs="+")
    ap.add_argument("--spawn-enu", nargs=3, type=float, default=[-950.0, 200.0, 0.5],
                    help="uav1 gerçek doğma noktası gz ENU (UAV1_POSE): x_e y_n z_u")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    cikti = [olc(k, a.spawn_enu) for k in a.kosular]
    print(json.dumps(cikti, ensure_ascii=False, indent=1))
    if a.json:
        json.dump(cikti, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
