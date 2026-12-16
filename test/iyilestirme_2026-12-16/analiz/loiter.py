import sys, numpy as np
from pyulog import ULog
u = ULog(sys.argv[1] + "/uav0.ulg", ["airspeed_validated", "vehicle_local_position", "vehicle_status", "wind"])
a = u.get_dataset("airspeed_validated").data; p = u.get_dataset("vehicle_local_position").data
s = u.get_dataset("vehicle_status").data
ts, ns = s["timestamp"], s["nav_state"]
# en uzun LOITER (nav_state 4) aralığı
seg = []; st = None
for i in range(len(ts)):
    if ns[i] == 4 and st is None: st = ts[i]
    if ns[i] != 4 and st is not None: seg.append((st, ts[i])); st = None
if st is not None: seg.append((st, ts[-1]))
seg.sort(key=lambda x: x[0]-x[1])
w = u.get_dataset("wind").data
for t0, t1 in seg[:3]:
    t0 += 20e6
    m = (p["timestamp"] > t0) & (p["timestamp"] < t1) & (-p["z"] > 80)
    if m.sum() < 50: continue
    vx, vy = p["vx"][m], p["vy"][m]; gs = np.hypot(vx, vy)
    am = (a["timestamp"] > t0) & (a["timestamp"] < t1)
    best = min(((np.hypot(vx-wn, vy-we).std(), wn, we) for wn in np.arange(-6,6.01,.1) for we in np.arange(-6,6.01,.1)))
    wm = (w["timestamp"] > t0) & (w["timestamp"] < t1)
    print("LOITER %.0f s: yer hızı %.1f–%.1f (std %.2f), TAS ort %.1f std %.2f; yer hızından rüzgâr N %.1f E %.1f; PX4 wind ort N %.2f E %.2f"
          % ((t1-t0)/1e6, gs.min(), gs.max(), gs.std(), a["true_airspeed_m_s"][am].mean(), a["true_airspeed_m_s"][am].std(), best[1], best[2],
             w["windspeed_north"][wm].mean(), w["windspeed_east"][wm].mean()))
