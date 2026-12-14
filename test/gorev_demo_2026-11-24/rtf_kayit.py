#!/usr/bin/env python3
"""RTF kaydı: her --aralik sn'de bir 'duvar sim_zamanı etkin_RTF' satırı (etkin RTF = Δsim / Δreal, gz stats)."""
import sys
import time

from gz.msgs10.world_stats_pb2 import WorldStatistics
from gz.transport13 import Node

aralik = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
out = open(sys.argv[1], "a", buffering=1)
son = {}


def on_stats(m):
    son["s"] = m.sim_time.sec + m.sim_time.nsec * 1e-9
    son["r"] = m.real_time.sec + m.real_time.nsec * 1e-9


n = Node()
n.subscribe(WorldStatistics, "/world/default/stats", on_stats)
onceki = None
while True:
    time.sleep(aralik)
    if "s" not in son:
        continue
    s, r = son["s"], son["r"]
    if onceki is not None and r > onceki[1]:
        out.write(f"{time.time():.1f} {s:.2f} {(s - onceki[0]) / (r - onceki[1]):.3f}\n")
    onceki = (s, r)
