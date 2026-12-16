import csv, sys, numpy as np
sys.path.insert(0, "/tmp/claude-1000/-home-bap-bapp/c751ad8d-1bb9-4938-be63-4dea47f6bc6f/scratchpad")
from pyulog import ULog
for K in sys.argv[1:]:
    g = [x for x in csv.DictReader(open(K + "/aruco_log/gercek_poz.csv")) if x["ad"].startswith("tulpar")]
    tg = np.array([float(x["t_sim"]) for x in g]); zg = np.array([float(x["z_u"]) for x in g])
    q = np.array([[float(x[k]) for k in ("qw","qx","qy","qz")] for x in g])
    yt = np.unwrap(np.pi/2 - np.arctan2(2*(q[:,0]*q[:,3]+q[:,1]*q[:,2]), 1-2*(q[:,2]**2+q[:,3]**2)))
    roll_t = np.arctan2(2*(q[:,0]*q[:,1]+q[:,2]*q[:,3]), 1-2*(q[:,1]**2+q[:,2]**2))
    a = ULog(K + "/uav0.ulg", ["vehicle_attitude"]).get_dataset("vehicle_attitude").data
    t = a["timestamp_sample"]*1e-6; qa = np.stack([a[f"q[{i}]"] for i in range(4)],1)
    yp = np.arctan2(2*(qa[:,0]*qa[:,3]+qa[:,1]*qa[:,2]), 1-2*(qa[:,2]**2+qa[:,3]**2))
    m = (t>tg[0])&(t<tg[-1]); t, yp = t[m], yp[m]
    ytt = np.interp(t,tg,yt); e = np.degrees((yp-ytt+np.pi)%(2*np.pi)-np.pi); alt = np.interp(t,tg,zg)
    rate = np.gradient(np.degrees(np.unwrap(ytt)), t)   # gerçek dönüş hızı °/s
    roll = np.degrees(np.interp(t, tg, roll_t))
    s = alt > 80
    print(K.split("/")[-2][:6]+"/"+K.split("/")[-1], "| 80m üstü: |e| medyan %.2f; e–dönüş hızı korelasyonu %.2f; e–roll korelasyonu %.2f; düz uçuşta(|rate|<2°/s) e medyan %+.2f (n=%d), dönüşte(|rate|>5) %+.2f (n=%d)" % (
        np.median(abs(e[s])), np.corrcoef(e[s], rate[s])[0,1], np.corrcoef(e[s], roll[s])[0,1],
        np.median(e[s&(abs(rate)<2)]) if (s&(abs(rate)<2)).any() else np.nan, (s&(abs(rate)<2)).sum(),
        np.median(e[s&(abs(rate)>5)]) if (s&(abs(rate)>5)).any() else np.nan, (s&(abs(rate)>5)).sum()))
    # tespit kareleri
    r = [x for x in csv.DictReader(open(K + "/aruco_log/kareler.csv")) if x["t_px4_s"] and x["n_det"] != "0"]
    td = np.array([float(x["t_px4_s"]) for x in r])
    i = np.clip(np.searchsorted(t, td), 0, len(t)-1)
    print("      tespit kareleri: n=%d, e medyan %+.2f, aralık %+.1f…%+.1f; dönüş hızı medyan %.1f°/s; roll medyan %+.1f°" % (len(r), np.median(e[i]), e[i].min(), e[i].max(), np.median(rate[i]), np.median(roll[i])))
