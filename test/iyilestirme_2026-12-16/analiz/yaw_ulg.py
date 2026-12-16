import csv, sys, numpy as np
from pyulog import ULog
for K in sys.argv[1:]:
    g = [x for x in csv.DictReader(open(K + "/aruco_log/gercek_poz.csv")) if x["ad"].startswith("tulpar")]
    tg = np.array([float(x["t_sim"]) for x in g]); zg = np.array([float(x["z_u"]) for x in g])
    q = np.array([[float(x[k]) for k in ("qw", "qx", "qy", "qz")] for x in g])
    yt = np.unwrap(np.radians(90) - np.arctan2(2 * (q[:, 0] * q[:, 3] + q[:, 1] * q[:, 2]), 1 - 2 * (q[:, 2]**2 + q[:, 3]**2)))
    a = ULog(K + "/uav0.ulg", ["vehicle_attitude"]).get_dataset("vehicle_attitude").data
    t = a["timestamp_sample"] * 1e-6
    qa = np.stack([a[f"q[{i}]"] for i in range(4)], 1)
    yp = np.arctan2(2 * (qa[:, 0] * qa[:, 3] + qa[:, 1] * qa[:, 2]), 1 - 2 * (qa[:, 2]**2 + qa[:, 3]**2))
    m = (t > tg[0]) & (t < tg[-1]); t, yp = t[m], yp[m]
    ytt = np.interp(t, tg, yt); alt = np.interp(t, tg, zg)
    e = np.degrees((yp - ytt + np.pi) % (2 * np.pi) - np.pi)
    s = alt > 80
    hd = np.degrees(ytt[s]) % 360; es = e[s]
    bins = "  ".join(f"{b:3d}:{np.median(es[((hd - b) % 360) < 45]):+4.1f}" for b in range(0, 360, 45) if (((hd - b) % 360) < 45).sum() > 50)
    # zamana göre: ilk/son çeyrek
    n = len(es); q4 = [np.median(es[i * n // 4:(i + 1) * n // 4]) for i in range(4)]
    print(f"{K.split('/')[-2][:6]}/{K.split('/')[-1]}: uçuş medyan {np.median(es):+.2f}°, çeyrekler {' '.join(f'{v:+.1f}' for v in q4)} | baş: {bins}")
