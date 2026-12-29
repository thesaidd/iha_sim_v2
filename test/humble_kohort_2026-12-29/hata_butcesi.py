#!/usr/bin/env python3
"""Monoküler ArUco geo-lokalizasyon HATA BÜTÇESİ — projenin KENDİ kovaryans koduyla.

bap_geo.pnp.pnp_target konum kovaryansını dört bağımsız kaynaktan türetir: köşe pikseli
(sigma_px), roll/pitch (sigma_att), yaw (sigma_yaw), kamera konumu (sigma_pos). Her kaynağı
TEK BAŞINA açıp (diğer sigma'lar 0) yatay 1σ katkısını ölçüyoruz. Amaç: "monoküler
geo-lokalizasyon hatasını hangi kaynak belirliyor?" sorusunu nicel yanıtlamak (özgünlük iddiası).

Sentetik, gürültüsüz geometri (gerçek köşe izdüşümü) → kovaryans birinci derece doğru.
Çıktı: irtifa × pitch ızgarasında kaynak-başı yatay σ (m) + baskın kaynak.
"""
import sys, numpy as np
sys.path.insert(0, "/home/yusuf22_04/bapp")
from bap_geo.synth import SynthScenario
from bap_geo.pnp import pnp_target
from bap_geo.noise import SIGMA_PX, SIGMA_ATT_RAD, SIGMA_YAW_RAD, SIGMA_POS_M

def hsig(cov):  # yatay 1σ (m): kuzey+doğu izlerinin karekökü
    return float(np.sqrt(max(cov[0, 0] + cov[1, 1], 0.0)))

def budget(h, pitch):
    scn = SynthScenario(altitude_m=h, pitch_deg=pitch, noise=False)
    cam, pose, corners = scn.cam, scn.pose, scn.corners_px()
    base = dict(cam=cam, pose=pose, corners_uv=corners, marker_size=scn.marker_size)
    def one(px, att, yaw, pos):
        o = pnp_target(**base, sigma_px=px, sigma_att_rad=att, sigma_yaw_rad=yaw, sigma_pos_m=pos)
        return None if o is None else hsig(o.cov)
    full = one(SIGMA_PX, SIGMA_ATT_RAD, SIGMA_YAW_RAD, SIGMA_POS_M)
    return dict(
        h=h, pitch=pitch,
        full=full,
        px=one(SIGMA_PX, 0, 0, 0),
        att=one(0, SIGMA_ATT_RAD, 0, 0),          # yalnız roll+pitch
        yaw=one(0, 0, SIGMA_YAW_RAD, 0),
        pos=one(0, 0, 0, SIGMA_POS_M),
    )

print(f"σ: px={SIGMA_PX} att={np.degrees(SIGMA_ATT_RAD):.1f}° yaw={np.degrees(SIGMA_YAW_RAD):.1f}° pos={SIGMA_POS_M} m; marker 2 m")
print(f"{'irtifa':>6} {'pitch':>5} | {'TOPLAM':>7} | {'piksel':>7} {'tutum(rp)':>9} {'yaw':>6} {'konum':>6} | baskın")
print("-" * 78)
rows = []
for h in (40, 60, 80, 100, 120):
    for pitch in (0, 5, 10, 20):
        r = budget(h, pitch)
        rows.append(r)
        if r["full"] is None:
            print(f"{h:>6} {pitch:>5} | çözülemedi"); continue
        src = {"piksel": r["px"], "tutum(rp)": r["att"], "yaw": r["yaw"], "konum": r["pos"]}
        dom = max(src, key=lambda k: src[k] or 0)
        print(f"{h:>6} {pitch:>5} | {r['full']:7.2f} | {r['px']:7.2f} {r['att']:9.2f} {r['yaw']:6.2f} {r['pos']:6.2f} | {dom}")

# özet: tutum (rp+yaw) vs piksel baskınlığı
print("\n=== ÖZET ===")
att_tot = [np.hypot(r["att"], r["yaw"]) for r in rows if r["full"]]
px_tot = [r["px"] for r in rows if r["full"]]
pos_tot = [r["pos"] for r in rows if r["full"]]
import statistics as st
print(f"tutum(roll+pitch+yaw) yatay σ: medyan {st.median(att_tot):.2f} m  (min {min(att_tot):.2f}, maks {max(att_tot):.2f})")
print(f"piksel yatay σ:               medyan {st.median(px_tot):.2f} m  (min {min(px_tot):.2f}, maks {max(px_tot):.2f})")
print(f"konum yatay σ:                medyan {st.median(pos_tot):.2f} m  (sabit, GNSS σ={SIGMA_POS_M})")
dom_att = sum(1 for r in rows if r["full"] and np.hypot(r["att"], r["yaw"]) >= max(r["px"], r["pos"]))
print(f"tutumun BASKIN olduğu geometri: {dom_att}/{len([r for r in rows if r['full']])}")
