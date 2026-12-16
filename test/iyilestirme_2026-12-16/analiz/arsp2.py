import sys, numpy as np
from pyulog import ULog
u = ULog(sys.argv[1] + "/uav0.ulg", ["airspeed", "airspeed_validated", "vehicle_local_position"])
p = u.get_dataset("vehicle_local_position").data
for nm, fld in (("airspeed", "true_airspeed_m_s"), ("airspeed_validated", "true_airspeed_m_s")):
    a = u.get_dataset(nm).data
    ta = a["timestamp"]; alt = np.interp(ta, p["timestamp"], -p["z"])
    sel = alt > 90
    vx = np.interp(ta, p["timestamp"], p["vx"])[sel]; vy = np.interp(ta, p["timestamp"], p["vy"])[sel]
    tas = a[fld][sel]
    k = 25; sm = lambda x: np.convolve(x, np.ones(k) / k, "valid")
    T = sm(tas)
    for lab, wn, we in (("rüzgârsız (TAS=|v_yer|)", 0, 0), ("ayarlı rüzgâr N0 E-4", 0, -4)):
        va = sm(np.hypot(vx - wn, vy - we))
        print(f"{nm:20s} {lab:24s}: TAS − |v_yer − w| ort {np.mean(T - va):+.2f} rms {np.sqrt(np.mean((T - va)**2)):.2f}, korelasyon {np.corrcoef(T, va)[0,1]:.2f}")
