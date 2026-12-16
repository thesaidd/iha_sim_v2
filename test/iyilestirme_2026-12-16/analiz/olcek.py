import sys, os, json, csv, numpy as np
from pyulog import ULog
sys.path.insert(0, os.path.expanduser("~/bapp"))
from bap_geo.geodesy import MapProjection
K = sys.argv[1]; ad = sys.argv[2]; ulg = sys.argv[3]
o = json.load(open(K + "/senaryo.json"))["dunya"]["orijin"]; mp = MapProjection(o["lat"], o["lon"])
g = [x for x in csv.DictReader(open(K + "/aruco_log/gercek_poz.csv")) if x["ad"] == ad]
tg = np.array([float(x["t_sim"]) for x in g]); E = np.array([float(x["x_e"]) for x in g]); N = np.array([float(x["y_n"]) for x in g])
s = ULog(K + "/" + ulg, ["sensor_gps"]).get_dataset("sensor_gps").data
t = s["timestamp_sample"] * 1e-6 if "timestamp_sample" in s else s["timestamp"] * 1e-6
m = (t > tg[0]) & (t < tg[-1])
nn, ee = [], []
for la, lo in zip(s["latitude_deg"][m], s["longitude_deg"][m]):
    n_, e_ = mp.project(la, lo); nn.append(n_); ee.append(e_)
nn, ee = np.array(nn), np.array(ee)
Nt, Et = np.interp(t[m], tg, N), np.interp(t[m], tg, E)
dE, dN = ee - Et, nn - Nt
A = np.c_[Et, np.ones_like(Et)]; kE = np.linalg.lstsq(A, dE, rcond=None)[0]
A = np.c_[Nt, np.ones_like(Nt)]; kN = np.linalg.lstsq(A, dN, rcond=None)[0]
print(f"{ad}: E aralığı {Et.min():.0f}…{Et.max():.0f}, N {Nt.min():.0f}…{Nt.max():.0f}; ΔE = {kE[0]*1000:+.2f}‰·E {kE[1]:+.2f};  ΔN = {kN[0]*1000:+.2f}‰·N {kN[1]:+.2f}")
