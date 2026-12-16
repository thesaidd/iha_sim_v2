import csv, sys, numpy as np
from pyulog import ULog
def yukle(K):
    g = [x for x in csv.DictReader(open(K + "/aruco_log/gercek_poz.csv")) if x["ad"].startswith("tulpar")]
    tg = np.array([float(x["t_sim"]) for x in g]); zg = np.array([float(x["z_u"]) for x in g])
    q = np.array([[float(x[k]) for k in ("qw","qx","qy","qz")] for x in g])
    yt = np.unwrap(np.pi/2 - np.arctan2(2*(q[:,0]*q[:,3]+q[:,1]*q[:,2]), 1-2*(q[:,2]**2+q[:,3]**2)))
    u = ULog(K + "/uav0.ulg", ["vehicle_attitude","estimator_innovations","estimator_status_flags","vehicle_local_position"])
    a = u.get_dataset("vehicle_attitude").data
    t = a["timestamp_sample"]*1e-6; qa = np.stack([a[f"q[{i}]"] for i in range(4)],1)
    yp = np.arctan2(2*(qa[:,0]*qa[:,3]+qa[:,1]*qa[:,2]), 1-2*(qa[:,2]**2+qa[:,3]**2))
    return u, tg, zg, yt, t, yp
for K in sys.argv[1:]:
    u, tg, zg, yt, t, yp = yukle(K)
    m = (t>tg[0])&(t<tg[-1]); t, yp = t[m], yp[m]
    e = np.degrees((yp-np.interp(t,tg,yt)+np.pi)%(2*np.pi)-np.pi); alt = np.interp(t,tg,zg)
    t0 = t[np.argmax(alt>20)]
    s = " ".join(f"{int((a-t0)//60)}dk:{np.median(e[(t>=a)&(t<a+60)&(alt>50)]):+.1f}" for a in np.arange(t0, t[-1]-60, 60) if ((t>=a)&(t<a+60)&(alt>50)).sum()>50)
    # mag innovation
    try:
        inn = u.get_dataset("estimator_innovations").data
        mi = np.stack([inn[f"mag_field[{i}]"] for i in range(3)],1)
        ti = inn["timestamp"]*1e-6
        print(K[-30:], "mag inov rms", np.sqrt(np.nanmean(mi**2,0)).round(3))
    except Exception as ex: print("inov yok", ex)
    print(K[-30:], "yaw hatası/dk:", s)
