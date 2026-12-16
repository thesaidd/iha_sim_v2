import csv, sys, numpy as np
from pyulog import ULog
for K in sys.argv[1:]:
    g = [x for x in csv.DictReader(open(K + "/aruco_log/gercek_poz.csv")) if x["ad"].startswith("tulpar")]
    tg = np.array([float(x["t_sim"]) for x in g]); zg = np.array([float(x["z_u"]) for x in g])
    q = np.array([[float(x[k]) for k in ("qw","qx","qy","qz")] for x in g])
    yt = np.unwrap(np.pi/2 - np.arctan2(2*(q[:,0]*q[:,3]+q[:,1]*q[:,2]), 1-2*(q[:,2]**2+q[:,3]**2)))
    u = ULog(K + "/uav0.ulg", ["vehicle_attitude","estimator_status_flags"])
    a = u.get_dataset("vehicle_attitude").data
    t = a["timestamp_sample"]*1e-6; qa = np.stack([a[f"q[{i}]"] for i in range(4)],1)
    yp = np.arctan2(2*(qa[:,0]*qa[:,3]+qa[:,1]*qa[:,2]), 1-2*(qa[:,2]**2+qa[:,3]**2))
    m = (t>tg[0])&(t<tg[-1]); t, yp = t[m], yp[m]
    e = np.degrees((yp-np.interp(t,tg,yt)+np.pi)%(2*np.pi)-np.pi); alt = np.interp(t,tg,zg)
    t0 = t[np.argmax(alt>20)]
    r = [float(x["t_px4_s"]) for x in csv.DictReader(open(K + "/aruco_log/kareler.csv")) if x["t_px4_s"] and x["n_det"] != "0"]
    print(K.split("/")[-2][:6]+"/"+K.split("/")[-1], "ilk tespit t0+%.0f s" % (min(r)-t0) if r else "")
    print("   t0+(s):e  ", " ".join(f"{int(s)}:{np.median(e[(t>=t0+s)&(t<t0+s+20)]):+.1f}" for s in range(0, 240, 20)))
    f = u.get_dataset("estimator_status_flags").data; tf = f["timestamp"]*1e-6
    ch = []
    for k in ("cs_mag_3d","cs_mag_hdg","cs_mag","cs_yaw_align","cs_mag_aligned_in_flight","cs_gnss_pos"):
        if k in f:
            v = f[k]; idx = np.nonzero(np.diff(v.astype(int)))[0]
            ch.append(k + "@" + ",".join(f"{tf[i+1]-t0:+.0f}" for i in idx[:4]))
    print("   bayrak değişimi (t0'a göre s):", " ".join(ch))
