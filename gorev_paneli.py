#!/usr/bin/env python3
"""
gorev_paneli.py — iki İHA görevinin tek pencerelik canlı paneli (yalnız görsel; hiçbir şey yayınlamaz).

Yerleşim (1600×900, pencere yeniden boyutlanabilir):
  üst şerit  : görev fazı + açıklama (/gorev/durum), sim saati, ekran hızı
  üst satır  : keşif kamerası (uav0, aşağı) | kamikaze kamerası (uav1, ileri 15° aşağı) | kuşbakışı harita
  alt satır  : keşif İHA | kamikaze İHA | hedef kestirimi + LoRa | görev zaman çizelgesi

ArUco kutuları panelde AYRICA çizilir (cv2.aruco DICT_4X4_50, yalnız görselleştirme; geolocator'ı etkilemez).
"Sim gerçeği" etiketli değerler dünya dosyasındaki marker konumuyla hesaplanır — gerçek uçuşta yoktur.
--senaryo senaryo.json (senaryo.py): marker gerçeği senaryonun "gercek" enlem/boylamından (gz NavSat ile tutarlı; dünya
dosyasındaki ENU'yu NED metresi saymak ~500 m'de ~1,5 m yapay hata verir), tarama dairesi "gorev" bölümünden.

Dinlenen konular:
  /uav0/camera/image_gs, /uav1/camera/image_gs           sensor_msgs/Image (gs_kamera çıkışı, bgr8)
  <fmu>/out/vehicle_status_v1, vehicle_local_position_v1, vehicle_global_position, vehicle_land_detected,
  home_position_v1 (fmu: /fmu, /px4_1/fmu)               px4_msgs, BEST_EFFORT + VOLATILE
  /gorev/durum                                          std_msgs/String JSON {"faz", "t" (sim s), "aciklama"}
  /hedef_konum, /bap/uav1/okuma                         std_msgs/String JSON (bapp aruco_geolocator)
  /bap/hedef_rapor, /bap/hedef_rapor_role               std_msgs/UInt8MultiArray (24 B TargetReport)
  /bap/hedef_rapor_role_stat                            std_msgs/String JSON (lora_relay istatistiği)

Ortam: ROS Jazzy + ~/ros2_ws (px4_msgs) kaynaklanmış, Python = bapp .venv-ros (bap_geo, OpenCV, Pillow).
Kullanım:
  python gorev_paneli.py                                  # pencere
  python gorev_paneli.py --kaydet /tmp/panel.mp4          # pencere + video (sabit 1600×900)
  python gorev_paneli.py --headless --tek-kare out.png --bekle-s 5
Tuşlar: q / Esc çıkış, s ekran görüntüsü (/tmp/gorev_paneli_<t>.png).
"""
import argparse
import json
import math
import os
import re
import sys
import threading
import time
from collections import deque

import cv2
import numpy as np
from PIL import Image as PILImage, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.expanduser(os.environ.get("BAPP", "~/bapp")))
from arac_modelleri import gz_ad                       # noqa: E402
from px4_durum_sabit import NAV_NAMES                  # noqa: E402
from bap_geo.geodesy import MapProjection              # noqa: E402
from bap_geo.pipeline import TargetReport              # noqa: E402

W, H = 1600, 900
BANNER_H = 44
ROW1_Y, ROW1_H = BANNER_H, 440
CAM_W = 587
MAP_X, MAP_W = 2 * CAM_W, W - 2 * CAM_W
ROW2_Y = ROW1_Y + ROW1_H
COL_W = W // 4

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# renkler (RGB, Pillow) ve BGR (OpenCV) karşılıkları
BEYAZ, GRI, SOLUK = (235, 235, 235), (150, 150, 150), (110, 110, 110)
YESIL, SARI, KIRMIZI = (90, 220, 110), (250, 210, 70), (250, 90, 80)
MAVI, TURUNCU = (90, 170, 255), (255, 150, 60)


def bgr(c):
    return (c[2], c[1], c[0])


NAV_TR = {"MANUAL": "Manuel", "ALTCTL": "İrtifa denetimi", "POSCTL": "Konum denetimi", "AUTO_MISSION": "Görev (mission)",
          "AUTO_LOITER": "Bekleme (Hold)", "AUTO_RTL": "Üsse dönüş (RTL)", "OFFBOARD": "Offboard (dış denetim)",
          "AUTO_TAKEOFF": "Kalkış", "AUTO_LAND": "İniş", "DESCEND": "Alçalma", "TERMINATION": "SONLANDIRMA",
          "STAB": "Stabilize", "ACRO": "Akro"}


def nav_metni(nav):
    ad = NAV_NAMES.get(nav, f"nav {nav}")
    return NAV_TR.get(ad, ad)


def dunya_bilgisi(sdf):
    """(origin lat, lon, elev), marker ENU (x doğu, y kuzey) ya da None — dünya dosyasından."""
    t = open(sdf, encoding="utf-8").read()
    m = re.search(r"<spherical_coordinates>(.*?)</spherical_coordinates>", t, re.S)
    lat = float(re.search(r"<latitude_deg>([^<]+)", m.group(1)).group(1))
    lon = float(re.search(r"<longitude_deg>([^<]+)", m.group(1)).group(1))
    el = re.search(r"<elevation>([^<]+)", m.group(1))
    hm = re.search(r"<model name=['\"]arena_aruco_hedef['\"]>.*?<pose>([^<]+)</pose>", t, re.S)
    marker = tuple(float(v) for v in hm.group(1).split()[:2]) if hm else None
    return (lat, lon, float(el.group(1)) if el else 0.0), marker


def sigma95(sn, se, rho):
    """2B yatay %95 yarıçapı (en büyük özdeğer, k = 2,4477)."""
    c = rho * sn * se
    lam = 0.5 * (sn * sn + se * se) + math.sqrt(0.25 * (sn * sn - se * se) ** 2 + c * c)
    return 2.4477 * math.sqrt(max(lam, 0.0))


def img_from_msg(m):
    """sensor_msgs/Image → BGR uint8 (bgr8, rgb8, mono8)."""
    h, w = m.height, m.width
    ch = 3 if m.encoding in ("bgr8", "rgb8") else 1
    img = np.frombuffer(m.data, np.uint8).reshape(h, m.step)[:, : w * ch].reshape(h, w, ch)
    if m.encoding == "rgb8":
        return cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    if ch == 1:
        return cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    return img


class Durum:
    """ROS geri çağrılarının doldurduğu, çizicinin okuduğu paylaşılan durum (kilitli)."""

    def __init__(self):
        self.L = threading.Lock()
        self.kare = [None, None]                    # (msg ya da ndarray, damga_sim)
        self.kare_t = [deque(maxlen=60), deque(maxlen=60)]
        self.arac = [dict(iz=deque(maxlen=4000)), dict(iz=deque(maxlen=4000))]
        self.hedef = None                           # uav0 /hedef_konum JSON
        self.okuma, self.n_okuma = None, 0          # uav1 /bap/uav1/okuma JSON
        self.n_rapor, self.n_role = 0, 0
        self.son_role = None                        # (TargetReport, duvar)
        self.role_stat = None
        self.faz, self.gecmis = None, []            # gecmis: [(t, faz, aciklama)]
        self.en_yakin = None                        # uav1 → hedef (rapor) en küçük yatay [m]

    # --- yazıcılar (her biri tek kilit) ---
    def kare_yaz(self, i, m, damga):
        with self.L:
            self.kare[i] = (m, damga)
            self.kare_t[i].append(time.monotonic())

    def arac_yaz(self, i, **kv):
        with self.L:
            self.arac[i].update(kv)

    def gorev_yaz(self, d):
        with self.L:
            olaylar = d.get("olaylar")
            if isinstance(olaylar, list) and olaylar:
                yeni = []
                t_baz = olaylar[0].get("t") if isinstance(olaylar[0], dict) else None
                for o in olaylar:
                    if not isinstance(o, dict):
                        continue
                    fz = str(o.get("faz", "?"))
                    gsn = o.get("gorev_sn")
                    if gsn is None and isinstance(o.get("t"), (int, float)):
                        rt = o["t"]
                        gsn = (rt - t_baz) if (rt > 1e7 and isinstance(t_baz, (int, float))) else rt
                    ac = str(o.get("aciklama", ""))
                    if not yeni or yeni[-1][1] != fz:
                        yeni.append((gsn, fz, ac))
                    else:
                        yeni[-1] = (yeni[-1][0], fz, ac or yeni[-1][2])
                self.gecmis = yeni
            else:
                faz = str(d.get("faz", "?"))
                rt = d.get("gorev_sn", d.get("t"))
                if isinstance(rt, (int, float)) and rt > 1e7:
                    self._t0_panel = getattr(self, "_t0_panel", rt)
                    rt = rt - self._t0_panel
                if not self.gecmis or self.gecmis[-1][1] != faz:
                    self.gecmis.append((rt, faz, str(d.get("aciklama", ""))))
                else:
                    self.gecmis[-1] = (self.gecmis[-1][0], faz, str(d.get("aciklama", self.gecmis[-1][2])))
            self.faz = d


class Panel:
    def __init__(self, a):
        self.a = a
        self.D = Durum()
        (lat0, lon0, el0), mk = dunya_bilgisi(a.dunya)
        self.proj = MapProjection(lat0, lon0)
        self.el0 = el0
        if a.gercek_enu is not None:
            mk = tuple(a.gercek_enu)
        self.marker_ne = (mk[1], mk[0]) if mk else None     # dünya NED (kuzey, doğu)
        self.marker_ll = self.proj.reproject(*self.marker_ne) if mk else None
        if a.senaryo_veri is not None:                     # senaryo: enlem/boylam asıl, NED ondan (PX4 map_projection)
            g = a.senaryo_veri["gercek"]
            self.marker_ll = (g["lat"], g["lon"])
            self.marker_ne = self.proj.project(*self.marker_ll)
        self.f = {s: ImageFont.truetype(FONT, s) for s in (14, 16, 17, 18, 19)}
        self.fb = {s: ImageFont.truetype(FONT_B, s) for s in (17, 19, 21)}
        d = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
        p = cv2.aruco.DetectorParameters()
        p.useAruco3Detection = False                       # küçük marker (≈35 px) için; bapp ile aynı
        self.det = cv2.aruco.ArucoDetector(d, p)
        self.tespit = [None, None]                         # (corners, ids, damga)
        self.cizim_t = deque(maxlen=30)
        self.adlar = [gz_ad(0), gz_ad(1)]

    # --- yardımcılar ---
    def ne(self, lat, lon):
        return self.proj.project(lat, lon)

    def _tespit_et(self, i, img, damga):
        t = self.tespit[i]
        if t is not None and t[2] == damga:
            return t
        if self.a.tespit_yok:
            self.tespit[i] = (None, None, damga)
        else:
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            c, ids, _ = self.det.detectMarkers(gray)
            self.tespit[i] = (c, ids, damga)
        return self.tespit[i]

    # --- çizim ---
    def ciz(self):
        D = self.D
        with D.L:
            kare = list(D.kare)
            hz = [self._hz(D.kare_t[i]) for i in (0, 1)]
            arac = [dict(x) for x in D.arac]
            for x in arac:
                x["iz"] = list(x["iz"])
            hedef, okuma, n_okuma = D.hedef, D.okuma, D.n_okuma
            n_rapor, n_role, son_role, stat = D.n_rapor, D.n_role, D.son_role, D.role_stat
            faz, gecmis, en_yakin = D.faz, list(D.gecmis), D.en_yakin
        cv = np.full((H, W, 3), 24, np.uint8)
        yazi = []                                           # (x, y, metin, renk, font)
        sim_t = None
        for i in (0, 1):
            img, damga = None, None
            if kare[i] is not None:
                m, damga = kare[i]
                img = m if isinstance(m, np.ndarray) else img_from_msg(m)
                sim_t = max(sim_t or 0.0, damga or 0.0)
            self._kamera(cv, yazi, i, img, damga, hz[i], okuma if i == 1 else hedef, n_okuma)
        for x in arac:
            if x.get("lpos_t"):
                sim_t = max(sim_t or 0.0, x["lpos_t"])
        rep = son_role[0] if son_role else None
        self._harita(cv, yazi, arac, hedef, rep)
        self._banner(cv, yazi, faz, sim_t)
        self._alt(cv, yazi, arac, hedef, okuma, n_okuma, n_rapor, n_role, son_role, stat, gecmis, en_yakin, faz)
        # çizgiler
        for x in (CAM_W, MAP_X):
            cv2.line(cv, (x, ROW1_Y), (x, ROW2_Y), (60, 60, 60), 2)
        cv2.line(cv, (0, ROW2_Y), (W, ROW2_Y), (60, 60, 60), 2)
        for k in (1, 2, 3):
            cv2.line(cv, (k * COL_W, ROW2_Y), (k * COL_W, H), (50, 50, 50), 1)
        out = self._yazilar(cv, yazi)
        self.cizim_t.append(time.monotonic())
        return out

    @staticmethod
    def _hz(dq):
        if len(dq) < 2:
            return 0.0
        dt = dq[-1] - dq[0]
        if time.monotonic() - dq[-1] > 2.0 or dt <= 0:
            return 0.0
        return (len(dq) - 1) / dt

    def _yazilar(self, cv, yazi):
        pil = PILImage.fromarray(cv[:, :, ::-1].copy())
        dr = ImageDraw.Draw(pil)
        for x, y, t, renk, font in yazi:
            dr.text((x + 1, y + 1), t, font=font, fill=(0, 0, 0))
            dr.text((x, y), t, font=font, fill=renk)
        return np.asarray(pil)[:, :, ::-1].copy()

    def _kamera(self, cv, yazi, i, img, damga, hz, js, n_okuma):
        x0, y0, w, h = i * CAM_W, ROW1_Y, CAM_W, ROW1_H
        baslik = "KEŞİF KAMERASI (uav0)" if i == 0 else "KAMİKAZE KAMERASI (uav1)"
        yon = "6 mm, dik aşağı" if i == 0 else "6 mm, burun 15° aşağı"
        if img is None:
            cv[y0:y0 + h, x0:x0 + w] = 40
            konu = self.a.kamera0 if i == 0 else self.a.kamera1
            yazi.append((x0 + 20, y0 + h // 2 - 10, f"görüntü yok: {konu}", GRI, self.f[17]))
            yazi.append((x0 + 10, y0 + 6, baslik, BEYAZ, self.fb[17]))
            return
        ih, iw = img.shape[:2]
        s = min(w / iw, h / ih)
        tw, th = int(iw * s), int(ih * s)
        ox, oy = x0 + (w - tw) // 2, y0 + (h - th) // 2
        cv[oy:oy + th, ox:ox + tw] = cv2.resize(img, (tw, th), interpolation=cv2.INTER_AREA)
        corners, ids, _ = self._tespit_et(i, img, damga)
        satir = []
        if ids is not None and len(ids):
            for c, mid in zip(corners, ids.ravel()):
                p = c.reshape(4, 2)
                side = float(np.mean(np.linalg.norm(np.roll(p, -1, 0) - p, axis=1)))
                q = (p * s + (ox, oy)).astype(np.int32)
                renk = YESIL if int(mid) == self.a.marker_id else SARI
                cv2.polylines(cv, [q], True, bgr(renk), 3)
                ctr = q.mean(0).astype(int)
                cv2.circle(cv, tuple(ctr), 28, bgr(renk), 2)
                yazi.append((int(ctr[0]) + 32, int(ctr[1]) - 12, f"ID {int(mid)}  {side:.0f} px", renk, self.fb[17]))
            satir.append(("ARUCO GÖRÜLÜYOR" if i == 0 else "ARUCO OKUNUYOR", YESIL))
        # üst başlık şeridi
        sh = cv[y0:y0 + 30, x0:x0 + w].astype(np.float32)
        cv[y0:y0 + 30, x0:x0 + w] = (sh * 0.35).astype(np.uint8)
        yazi.append((x0 + 10, y0 + 5, baslik, BEYAZ, self.fb[17]))
        sag = f"{yon} · {hz:4.1f} Hz · t {damga or 0:5.0f} s"
        yazi.append((x0 + w - int(self.f[14].getlength(sag)) - 10, y0 + 7, sag, GRI, self.f[14]))
        if i == 1 and js is not None:
            satir.append((f"okuma: {n_okuma} kare · id {js.get('icerik', '?')} · kenar {js.get('kenar_px', 0):.0f} px", BEYAZ))
        if i == 0 and js is not None:
            satir.append((f"tahmin n {js.get('n_obs', '?')} · σ95 {js.get('s95', float('nan')):.2f} m", BEYAZ))
        yy = y0 + h - 30 * len(satir) - 6
        for t, renk in satir:
            cv[yy:yy + 28, x0:x0 + w] = (cv[yy:yy + 28, x0:x0 + w].astype(np.float32) * 0.4).astype(np.uint8)
            yazi.append((x0 + 10, yy + 4, t, renk, self.fb[17]))
            yy += 30

    def _harita(self, cv, yazi, arac, hedef, rep):
        x0, y0, w, h = MAP_X, ROW1_Y, MAP_W, ROW1_H
        cv[y0:y0 + h, x0:x0 + w] = (34, 30, 28)
        yazi.append((x0 + 10, y0 + 5, "KUŞBAKIŞI HARİTA (dünya, m)", BEYAZ, self.fb[17]))
        pts = []                                            # (n, e)
        for x in arac:
            pts += [(n, e) for n, e in x["iz"][::20]] + x["iz"][-1:]
            if x.get("ev"):
                pts.append(x["ev"])
        if self.marker_ne:
            mn, me = self.marker_ne
            pts += [(mn + 120, me + 120), (mn - 120, me - 120)]
        R = self.a.tarama_r
        cn, ce = self.a.tarama_merkez
        pts += [(cn + R, ce + R), (cn - R, ce - R)]
        P = np.array(pts, float)
        lo, hi = P.min(0), P.max(0)
        pad_t, pad, alt_serit = 34, 18, 172          # alt şerit: yakın plan + açıklama
        aw, ah = w - 2 * pad, h - pad_t - pad - alt_serit
        span_e, span_n = max(hi[1] - lo[1], 50.0), max(hi[0] - lo[0], 50.0)
        sc = min(aw / span_e, ah / span_n)
        ce_m, cn_m = 0.5 * (lo[1] + hi[1]), 0.5 * (lo[0] + hi[0])

        def px(n, e):
            return (int(x0 + pad + aw / 2 + (e - ce_m) * sc), int(y0 + pad_t + ah / 2 - (n - cn_m) * sc))

        # ızgara
        adim = next(a for a in (25, 50, 100, 200, 250, 500, 1000, 2000) if a * sc >= 45)
        for e in np.arange(math.floor((ce_m - aw / 2 / sc) / adim) * adim, ce_m + aw / 2 / sc, adim):
            X = px(0, e)[0]
            if x0 + pad <= X <= x0 + w - pad:
                cv2.line(cv, (X, y0 + pad_t), (X, y0 + pad_t + ah), (52, 48, 46), 1)
        for n in np.arange(math.floor((cn_m - ah / 2 / sc) / adim) * adim, cn_m + ah / 2 / sc, adim):
            Y = px(n, 0)[1]
            if y0 + pad_t <= Y <= y0 + pad_t + ah:
                cv2.line(cv, (x0 + pad, Y), (x0 + w - pad, Y), (52, 48, 46), 1)
        yazi.append((x0 + w - 110, y0 + 8, f"ızgara {adim} m", SOLUK, self.f[14]))
        cv2.circle(cv, px(cn, ce), max(int(R * sc), 1), bgr(SOLUK), 1, cv2.LINE_AA)
        # marker (gerçek) + tahminler
        if self.marker_ne:
            p = px(*self.marker_ne)
            cv2.drawMarker(cv, p, bgr(YESIL), cv2.MARKER_SQUARE, 12, 2)
        if hedef and hedef.get("lat") is not None:
            p = px(*self.ne(hedef["lat"], hedef["lon"]))
            cv2.circle(cv, p, 4, bgr(KIRMIZI), -1)
            cv2.circle(cv, p, max(int(hedef.get("s95", 0) * sc), 3), bgr(KIRMIZI), 1, cv2.LINE_AA)
        # izler + araçlar
        for i, (x, renk) in enumerate(zip(arac, (MAVI, TURUNCU))):
            iz = x["iz"]
            if len(iz) > 1:
                q = np.array([px(n, e) for n, e in iz[:: max(1, len(iz) // 800)]], np.int32)
                cv2.polylines(cv, [q], False, bgr(renk), 1, cv2.LINE_AA)
            if x.get("ev"):
                p = px(*x["ev"])
                cv2.rectangle(cv, (p[0] - 6, p[1] - 6), (p[0] + 6, p[1] + 6), bgr(renk), 2)
                yazi.append((p[0] + 8, p[1] - 8, f"üs {i}", renk, self.f[14]))
            if iz:
                p = px(*iz[-1])
                hd = x.get("heading")
                cv2.circle(cv, p, 6, bgr(renk), -1)
                if hd is not None and math.isfinite(hd):
                    q2 = (int(p[0] + 18 * math.sin(hd)), int(p[1] - 18 * math.cos(hd)))
                    cv2.arrowedLine(cv, p, q2, bgr(renk), 2, tipLength=0.4)
        # yakın plan (marker çevresi ±40 m)
        self._yakin(cv, yazi, arac, hedef, rep)
        # açıklama (alt şerit, yakın planın sağı)
        cv2.line(cv, (x0, y0 + h - alt_serit + 4), (x0 + w, y0 + h - alt_serit + 4), (60, 60, 60), 1)
        ly = y0 + h - alt_serit + 30
        for t, renk in (("■ marker (sim gerçeği)", YESIL), ("● keşif tahmini + σ95", KIRMIZI),
                        ("× kamikazeye giden rapor", SARI), ("— keşif uav0 izi", MAVI), ("— kamikaze uav1 izi", TURUNCU),
                        ("○ tarama dairesi", SOLUK)):
            yazi.append((x0 + 175, ly, t, renk, self.f[14]))
            ly += 21

    def _yakin(self, cv, yazi, arac, hedef, rep):
        if not self.marker_ne:
            return
        S, L = 150, 40.0                                   # px, ±m
        x0, y0 = MAP_X + 12, ROW1_Y + ROW1_H - S - 8
        cv[y0:y0 + S, x0:x0 + S] = (18, 18, 18)
        cv2.rectangle(cv, (x0, y0), (x0 + S, y0 + S), (90, 90, 90), 1)
        sc = S / (2 * L)
        mn, me = self.marker_ne

        def px(n, e):
            return (int(x0 + S / 2 + (e - me) * sc), int(y0 + S / 2 - (n - mn) * sc))

        def icinde(p):
            return x0 <= p[0] < x0 + S and y0 <= p[1] < y0 + S

        for x, renk in zip(arac, (MAVI, TURUNCU)):
            q = [px(n, e) for n, e in x["iz"] if abs(n - mn) < L and abs(e - me) < L]
            if len(q) > 1:
                cv2.polylines(cv, [np.array(q, np.int32)], False, bgr(renk), 1, cv2.LINE_AA)
        hs = max(int(1.0 * sc), 2)                         # 2 m marker
        c = px(mn, me)
        cv2.rectangle(cv, (c[0] - hs, c[1] - hs), (c[0] + hs, c[1] + hs), bgr(YESIL), -1)
        if rep is not None:
            p = px(*self.ne(rep.lat_deg, rep.lon_deg))
            if icinde(p):
                cv2.drawMarker(cv, p, bgr(SARI), cv2.MARKER_TILTED_CROSS, 10, 2)
        if hedef and hedef.get("lat") is not None:
            p = px(*self.ne(hedef["lat"], hedef["lon"]))
            if icinde(p):
                cv2.circle(cv, p, 3, bgr(KIRMIZI), -1)
                cv2.circle(cv, p, max(int(hedef.get("s95", 0) * sc), 2), bgr(KIRMIZI), 1, cv2.LINE_AA)
        yazi.append((x0 + 4, y0 + 2, "hedef ±40 m", GRI, self.f[14]))

    def _banner(self, cv, yazi, faz, sim_t):
        cv[0:BANNER_H] = (60, 40, 20)
        if faz:
            t = f"GÖREV: {faz.get('faz', '?')}  —  {faz.get('aciklama', '')}"
            if len(t) > 105:
                t = t[:104] + "…"
            renk = YESIL if str(faz.get("faz", "")).upper().startswith(("TAMAM", "BITTI", "BİTTİ")) else BEYAZ
        else:
            t, renk = "GÖREV: — (/gorev/durum bekleniyor)", GRI
        yazi.append((14, 10, t, renk, self.fb[21]))
        hz = self._hz(self.cizim_t)
        yazi.append((W - 290, 13, f"sim t {sim_t or 0:7.1f} s   panel {hz:3.1f} Hz", GRI, self.f[17]))

    def _alt(self, cv, yazi, arac, hedef, okuma, n_okuma, n_rapor, n_role, son_role, stat, gecmis, en_yakin, faz):
        y0 = ROW2_Y + 8
        rep = son_role[0] if son_role else None
        for i in (0, 1):
            x0 = i * COL_W + 12
            x = arac[i]
            renk = MAVI if i == 0 else TURUNCU
            yazi.append((x0, y0, ("KEŞİF İHA" if i == 0 else "KAMİKAZE İHA") + f"  ({self.adlar[i]})", renk, self.fb[19]))
            sat = self._arac_satirlari(i, x, rep, okuma, n_okuma, en_yakin)
            y = y0 + 30
            for t, c in sat:
                yazi.append((x0, y, t, c, self.f[18]))
                y += 25
        # hedef + LoRa
        x0, y = 2 * COL_W + 12, y0
        yazi.append((x0, y, "HEDEF KESTİRİMİ (keşif)", SARI, self.fb[19]))
        y += 30
        if hedef and hedef.get("lat") is not None:
            sat = [(f"enlem   {hedef['lat']:.7f}°", BEYAZ), (f"boylam  {hedef['lon']:.7f}°", BEYAZ),
                   (f"σ95 {hedef.get('s95', float('nan')):.2f} m · gözlem {hedef.get('n_obs', '?')}", BEYAZ)]
            if self.marker_ll:
                e = math.dist(self.ne(hedef["lat"], hedef["lon"]), self.marker_ne)
                sat.append((f"sim gerçeği hatası: {e:.2f} m", YESIL if e <= hedef.get("s95", 1e9) else SARI))
        else:
            sat = [("henüz tespit yok", GRI)]
        for t, c in sat:
            yazi.append((x0, y, t, c, self.f[18]))
            y += 25
        y += 8
        yazi.append((x0, y, "LoRa (868 MHz, duty %1)", SARI, self.fb[19]))
        y += 30
        sat = [(f"üretilen rapor: {n_rapor}", BEYAZ)]
        if stat:
            sat.append((f"röle: alınan {stat.get('alinan', 0)} · giden {stat.get('gonderilen', 0)} · "
                        f"kayıp {stat.get('kayip', 0)}", BEYAZ))
        sat.append((f"kamikazeye ulaşan: {n_role}", BEYAZ if n_role else GRI))
        if son_role:
            yas = time.time() - son_role[1]
            sat.append((f"son paket {yas:4.1f} s önce · n {rep.n_obs}", BEYAZ))
            s95 = sigma95(rep.sigma_n_m, rep.sigma_e_m, rep.corr_ne)
            sat.append((f"kamikazenin hedefi σ95 {s95:.2f} m", BEYAZ))
            if self.marker_ll:
                e = math.dist(self.ne(rep.lat_deg, rep.lon_deg), self.marker_ne)
                sat.append((f"  sim gerçeği hatası {e:.2f} m", YESIL if e <= s95 else SARI))
        for t, c in sat:
            yazi.append((x0, y, t, c, self.f[18]))
            y += 25
        # görev çizelgesi
        x0, y = 3 * COL_W + 12, y0
        faz_listesi = faz.get("fazlar") if isinstance(faz, dict) else None
        faz_zaman = faz.get("faz_zamanlari") if isinstance(faz, dict) else None
        if isinstance(faz_listesi, list) and faz_listesi and isinstance(faz_zaman, dict):
            n_tamam = sum(1 for fz in faz_listesi if fz in faz_zaman)
            yazi.append((x0, y, f"GÖREV ZAMAN ÇİZELGESİ ({n_tamam}/{len(faz_listesi)})", BEYAZ, self.fb[19]))
            y += 26
            aktif_faz = str(faz.get("faz", ""))
            adim_y = max(17, min(20, (H - y - 6) // max(len(faz_listesi), 1)))
            fnt = self.f[14] if adim_y < 19 else self.f[16]
            for fz in faz_listesi:
                goruldu = fz in faz_zaman
                aktif = fz == aktif_faz
                zt = faz_zaman.get(fz)
                ts = f"{zt:5.0f}s" if isinstance(zt, (int, float)) else ("   0s" if goruldu else "   — ")
                isaret = "▶" if aktif else ("✔" if goruldu else "○")
                renk = SARI if (aktif and fz != "tamam") else (YESIL if goruldu else SOLUK)
                yazi.append((x0, y, f"{isaret} {ts}  {fz}", renk, self.fb[17] if aktif else fnt))
                y += adim_y
        else:
            yazi.append((x0, y, "GÖREV ZAMAN ÇİZELGESİ", BEYAZ, self.fb[19]))
            y += 30
            if not gecmis:
                yazi.append((x0, y, "/gorev/durum bekleniyor", GRI, self.f[17]))
            for k, (t, fz, ac) in enumerate(gecmis[-15:]):
                son = k == len(gecmis[-15:]) - 1
                ts = f"{t:6.0f} s" if isinstance(t, (int, float)) else "     — "
                yazi.append((x0, y, f"{ts}  {fz}", YESIL if son else BEYAZ, self.fb[17] if son else self.f[16]))
                y += 22 if son else 21
                if son and ac:
                    yazi.append((x0 + 14, y, ac[:44], GRI, self.f[14]))
                    y += 19

    def _arac_satirlari(self, i, x, rep, okuma, n_okuma, en_yakin):
        sat = []
        if "nav" not in x and "lpos_t" not in x:
            return [("veri yok (PX4 konuları)", GRI)]
        if "nav" in x:
            arm = "ARM" if x.get("arm") == 2 else "disarm"
            yer = " · yerde" if x.get("landed") else (" · havada" if x.get("landed") is False else "")
            sat.append((f"mod: {nav_metni(x['nav'])}", BEYAZ))
            sat.append((f"durum: {arm}{yer}", YESIL if x.get("arm") == 2 else GRI))
        if "z" in x:
            hd = math.degrees(x["heading"]) % 360 if math.isfinite(x.get("heading", float("nan"))) else float("nan")
            sat.append((f"irtifa {-x['z']:6.1f} m (üs üstü)", BEYAZ))
            sat.append((f"yer hızı {x['v']:5.1f} m/s · yön {hd:5.1f}°", BEYAZ))
        if x.get("lat") is not None:
            sat.append((f"enlem   {x['lat']:.7f}°", BEYAZ))
            sat.append((f"boylam  {x['lon']:.7f}°", BEYAZ))
            if x.get("ev") and x.get("iz"):
                sat.append((f"üsse uzaklık {math.dist(x['iz'][-1], x['ev']):7.1f} m", BEYAZ))
        if i == 1:
            if rep is not None and x.get("lat") is not None:
                yat = math.dist(self.ne(x["lat"], x["lon"]), self.ne(rep.lat_deg, rep.lon_deg))
                dz = x.get("alt", rep.alt_m) - rep.alt_m
                sat.append((f"hedefe yatay {yat:6.1f} m · 3B {math.hypot(yat, dz):6.1f} m", SARI))
                if en_yakin is not None and en_yakin < 200:
                    sat.append((f"en yakın yatay geçiş {en_yakin:5.2f} m", SARI))
            else:
                sat.append(("hedef bilgisi yok (LoRa bekleniyor)", GRI))
            if okuma is not None:
                s = f"okuma {n_okuma} kare · {okuma.get('icerik', '?')}"
                if self.marker_ll and okuma.get("lat") is not None:
                    s += f" · sim hata {math.dist(self.ne(okuma['lat'], okuma['lon']), self.marker_ne):.1f} m"
                sat.append((s, YESIL))
            else:
                sat.append(("okuma: yok", GRI))
        return sat


def ros_baglan(panel, a):
    import rclpy
    from rclpy.qos import qos_profile_sensor_data, QoSProfile, ReliabilityPolicy, DurabilityPolicy, HistoryPolicy
    from px4_msgs.msg import (HomePosition, VehicleGlobalPosition, VehicleLandDetected, VehicleLocalPosition,
                              VehicleStatus)
    from sensor_msgs.msg import Image
    from std_msgs.msg import String, UInt8MultiArray

    D = panel.D
    rclpy.init()
    n = rclpy.create_node("gorev_paneli")
    SQ = qos_profile_sensor_data
    gorev_qos = QoSProfile(history=HistoryPolicy.KEEP_LAST, depth=50, reliability=ReliabilityPolicy.RELIABLE,
                           durability=(DurabilityPolicy.TRANSIENT_LOCAL if a.gorev_qos == "transient"
                                       else DurabilityPolicy.VOLATILE))

    def kare_cb(i):
        def cb(m):
            D.kare_yaz(i, m, m.header.stamp.sec + m.header.stamp.nanosec * 1e-9)
        return cb

    for i, konu in ((0, a.kamera0), (1, a.kamera1)):
        n.create_subscription(Image, konu, kare_cb(i), SQ)

    for i, fmu in ((0, "/fmu"), (1, "/px4_1/fmu")):
        def st_cb(m, i=i):
            D.arac_yaz(i, nav=m.nav_state, arm=m.arming_state)

        def lp_cb(m, i=i):
            D.arac_yaz(i, z=m.z, v=math.hypot(m.vx, m.vy), heading=m.heading, lpos_t=m.timestamp * 1e-6)

        def gp_cb(m, i=i):
            ne = panel.ne(m.lat, m.lon)
            with D.L:
                x = D.arac[i]
                x.update(lat=m.lat, lon=m.lon, alt=m.alt)
                if not x["iz"] or math.dist(x["iz"][-1], ne) > 0.5:
                    x["iz"].append(ne)
                if "ev" not in x and x.get("landed"):
                    x["ev"] = ne                                   # home_position gelmezse ilk yer konumu
                if i == 1 and D.son_role:
                    r = D.son_role[0]
                    d = math.dist(ne, panel.ne(r.lat_deg, r.lon_deg))
                    if x.get("landed") is False:
                        D.en_yakin = d if D.en_yakin is None else min(D.en_yakin, d)

        def ld_cb(m, i=i):
            D.arac_yaz(i, landed=bool(m.landed))

        def hp_cb(m, i=i):
            if m.valid_hpos:
                D.arac_yaz(i, ev=panel.ne(m.lat, m.lon))

        n.create_subscription(VehicleStatus, f"{fmu}/out/vehicle_status_v1", st_cb, SQ)
        n.create_subscription(VehicleLocalPosition, f"{fmu}/out/vehicle_local_position_v1", lp_cb, SQ)
        n.create_subscription(VehicleGlobalPosition, f"{fmu}/out/vehicle_global_position", gp_cb, SQ)
        n.create_subscription(VehicleLandDetected, f"{fmu}/out/vehicle_land_detected", ld_cb, SQ)
        for hk in ("home_position_v1", "home_position"):
            n.create_subscription(HomePosition, f"{fmu}/out/{hk}", hp_cb, SQ)

    def js(m):
        try:
            return json.loads(m.data)
        except ValueError:
            return None

    def gorev_cb(m):
        d = js(m)
        if isinstance(d, dict):
            D.gorev_yaz(d)

    def hedef_cb(m):
        d = js(m)
        if d is not None:
            with D.L:
                D.hedef = d

    def okuma_cb(m):
        d = js(m)
        if d is not None:
            with D.L:
                D.okuma, D.n_okuma = d, D.n_okuma + 1

    def rapor_cb(_m):
        with D.L:
            D.n_rapor += 1

    def role_cb(m):
        b = bytes(m.data)
        try:
            r = TargetReport.unpack(b[: TargetReport.SIZE])
        except Exception:                                          # noqa: BLE001 — bozuk paket: yalnız say
            r = None
        with D.L:
            D.n_role += 1
            if r is not None:
                D.son_role = (r, time.time())

    def stat_cb(m):
        d = js(m)
        if d is not None:
            with D.L:
                D.role_stat = d

    n.create_subscription(String, a.gorev_konu, gorev_cb, gorev_qos)
    n.create_subscription(String, "/hedef_konum", hedef_cb, 10)
    n.create_subscription(String, "/bap/uav1/okuma", okuma_cb, 20)
    n.create_subscription(UInt8MultiArray, "/bap/hedef_rapor", rapor_cb, 20)
    n.create_subscription(UInt8MultiArray, "/bap/hedef_rapor_role", role_cb, 20)
    n.create_subscription(String, "/bap/hedef_rapor_role_stat", stat_cb, 10)
    from rclpy.executors import SingleThreadedExecutor
    ex = SingleThreadedExecutor()
    ex.add_node(n)
    th = threading.Thread(target=ex.spin, daemon=True)
    th.start()
    return rclpy, n, ex, th


def arguman_ayristir(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dunya", default=os.path.join(HERE, "gz_worlds/iha_arena_aruco.sdf"))
    ap.add_argument("--gercek-enu", type=float, nargs=2, default=None, metavar=("X_DOGU", "Y_KUZEY"),
                    help="marker gerçek konumu (dünya dosyasında yoksa)")
    ap.add_argument("--marker-id", type=int, default=0)
    ap.add_argument("--kamera0", default="/uav0/camera/image_gs")
    ap.add_argument("--kamera1", default="/uav1/camera/image_gs")
    ap.add_argument("--gorev-konu", default="/gorev/durum")
    ap.add_argument("--gorev-qos", choices=("volatile", "transient"), default="volatile",
                    help="yayıncı TRANSIENT_LOCAL ise 'transient' panel geç açılsa da geçmişi alır")
    ap.add_argument("--senaryo", default=None, help="senaryo JSON (senaryo.py): marker gerçeği + tarama dairesi")
    ap.add_argument("--tarama-merkez", type=float, nargs=2, default=None, metavar=("N", "E"),
                    help="varsayılan: senaryo çember merkezi, yoksa 0 0")
    ap.add_argument("--tarama-r", type=float, default=None, help="varsayılan: senaryo yarıçapı, yoksa 100")
    ap.add_argument("--hz", type=float, default=5.0, help="panel yenileme [Hz]")
    ap.add_argument("--tespit-yok", action="store_true", help="panelde ArUco kutusu çizme (CPU tasarrufu)")
    ap.add_argument("--kaydet", default=None, help="video dosyası (.mp4), sabit 1600×900")
    ap.add_argument("--headless", action="store_true", help="pencere açma")
    ap.add_argument("--tek-kare", default=None, help="--bekle-s sonra bir PNG yaz ve çık")
    ap.add_argument("--bekle-s", type=float, default=4.0)
    ap.add_argument("--sure-s", type=float, default=None, help="bu kadar saniye sonra çık")
    ap.add_argument("--olcek", type=float, default=1.0, help="ilk pencere ölçeği")
    a = ap.parse_args(argv)
    a.senaryo_veri = None
    if a.senaryo:
        import senaryo as sn
        a.senaryo_veri = sn.oku(a.senaryo)
    g = a.senaryo_veri["gorev"] if a.senaryo_veri else None
    if a.tarama_merkez is None:
        a.tarama_merkez = tuple(g["merkez_ned"]) if g else (0.0, 0.0)
    if a.tarama_r is None:
        a.tarama_r = float(g["yaricap_m"]) if g else 100.0
    return a


def main(argv=None):
    a = arguman_ayristir(argv)
    panel = Panel(a)
    rclpy, node, ex, th = ros_baglan(panel, a)
    win = "BAP gorev paneli"
    if not a.headless:
        cv2.namedWindow(win, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(win, int(W * a.olcek), int(H * a.olcek))
    vw = None
    if a.kaydet:
        vw = cv2.VideoWriter(a.kaydet, cv2.VideoWriter_fourcc(*"mp4v"), a.hz, (W, H))
        if not vw.isOpened():
            print(f"HATA: video açılamadı: {a.kaydet}", flush=True)
            vw = None
    t0 = time.monotonic()
    per = 1.0 / a.hz
    try:
        while rclpy.ok():
            tick = time.monotonic()
            if a.tek_kare:
                if tick - t0 < a.bekle_s:
                    time.sleep(0.1)
                    continue
                cv2.imwrite(a.tek_kare, panel.ciz())
                print(f"yazıldı: {a.tek_kare}", flush=True)
                break
            kare = panel.ciz()
            assert kare.shape == (H, W, 3)                          # VideoWriter boyut değişince kareyi sessizce atar
            if vw is not None:
                vw.write(kare)
            if not a.headless:
                cv2.imshow(win, kare)
                k = cv2.waitKey(max(1, int((per - (time.monotonic() - tick)) * 1000))) & 0xFF
                if k in (ord("q"), 27):
                    break
                if k == ord("s"):
                    yol = f"/tmp/gorev_paneli_{time.time():.0f}.png"
                    cv2.imwrite(yol, kare)
                    print("kaydedildi:", yol, flush=True)
                if cv2.getWindowProperty(win, cv2.WND_PROP_VISIBLE) < 1:
                    break
            else:
                time.sleep(max(0.0, per - (time.monotonic() - tick)))
            if a.sure_s and time.monotonic() - t0 > a.sure_s:
                break
    except KeyboardInterrupt:
        pass
    finally:
        if vw is not None:
            vw.release()
        if not a.headless:
            cv2.destroyAllWindows()
        # sıra önemli: spin iş parçacığı bitmeden düğüm yok edilirse süreç SIGABRT ile çıkar
        ex.shutdown(timeout_sec=1.0)
        if rclpy.ok():
            rclpy.shutdown()
        th.join(timeout=2.0)
        node.destroy_node()


if __name__ == "__main__":
    main()
