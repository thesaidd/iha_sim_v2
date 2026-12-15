#!/usr/bin/env python3
"""
alan_tarama.py — uav0 ile alan taraması: hedef konumu BİLİNMEDEN 300 × 300 m kutuyu (arena merkezli) atlamalı
sıralı tek yönlü boustrophedon ile tarar; tarama boyunca qr_online.py çalışır; ilk tespitte tarama durur
(uçulan hat bitirilir, yeni hat açılmaz), uav0 güvenli çıkış Hold'una alınır. Röle → uav1 zinciri
(qr_online /hedef_konum → lora_relay /hedef_konum_role → lora_yaklasma) aynı mesajla kendiliğinden tetiklenir;
bu düğüm zincirin hazır olduğunu başta denetler ve tespiti sonuç dosyasına yazar.

Plan: tarama_plan.py (hat yerleşimi, atlamalı sıra, dönüş bağlantıları, direk/koridor denetimi).
Tasarım ve hesaplar: test/tarama_tasarim_2026-11-11/tasarim.md.

Uçuş yöntemi (yalnız standart PX4 Offboard + TrajectorySetpoint; özel güdüm yok):
  1. Uçak Hold'da olmalı. İlk hattın hizalama Hold'una qr_pass.transit() ile taşınır (direk + iz payı +
     koridor + ayrim.py denetimli; güvenli rota yoksa çıkış kodu 3).
  2. Hizalama: qr_pass deseni — saat yönü Hold hattın 80 m sağında; rota hat yönüne döndüğünde OFFBOARD.
  3. OFFBOARD: her döngüde setpoint = yol ilkelinin uçağa en yakın noktası, hız = V·teğet; yaylarda ivme =
     merkezcil (V²/R) → PX4 bunu yol eğriliği olarak alır (FixedWingModeManager: trajectory_setpoint
     konum + hız + ivme → navigatePathTangent). Düz hatta ivme NaN (qr_pass ile aynı, uçuşta kanıtlı).
     Zamandan bağımsız (RTF / zaman damgası sıçramalarından etkilenmez).
  4. Her hat bitiminde sıradaki hat seçilir: direk/koridor (plan) + öteki araca ayrım (ayrim.py, canlı).
     Uygun olmayan hat ertelenir; uygun hat kalmazsa tarama kesilir.
  5. Tespit ya da tarama bitişi: hat doğrultusunda çıkış noktasına düz uçulur, Hold (DO_SET_MODE AUTO_LOITER,
     akış mod değişene kadar sürer — qr_pass'te kanıtlı), sonra açık Hold merkezine DO_REPOSITION.

Uzak görev çemberi (2026-12-14, dal gorev-cember): keşife yalnız çember merkezi (enlem/boylam) + yarıçap verilir
(--merkez-lat/--merkez-lon ya da --senaryo → YALNIZ "gorev" bölümü; gorev_alani.py). Merkez uçağın EKF referansıyla
(vehicle_local_position ref_lat/ref_lon, PX4 map_projection) NED'e çevrilir. Yön/ilk hat seçimine taşıma (transit)
yolu da girer (tp.transit_yolu = qr_pass.transit'in planı). Tespitte --cikis us (uzak çemberde kendiliğinden):
marker kestiriminin --gecis-payi m ötesinden yay + düz bacakla üs yönündeki Hold'a (marker'dan ≥ --ayrilma m,
kamikaze üs→hedef hattından ≥ --kamikaze-pay m; tp.us_cikisi). Olaylar (--olay-dosya): kesif_cikis, kesif_cember_disi.

Kullanım:
  source /opt/ros/jazzy/setup.bash && source ~/ros2_ws/install/setup.bash
  python3 alan_tarama.py --yalniz-plan                       # planı yazdır, uçuş yok
  python3 alan_tarama.py --yalniz-plan --senaryo S.json --ref-lat 47.397971 --ref-lon 8.546164 --baslangic 60 280 \
      --alt 100 --serit-kamera kalibrasyon/w_nadir_10_sim.json --kenar-px 15 --uzatma 60 --kamikaze-us 200 -950
  python3 alan_tarama.py --done-file F --abort-file G --result R.jsonl
Çıkış kodu: 0 = tarama bitti (tespit ya da tüm hatlar), 1 = hazırlık hatası, 2 = abort / OFFBOARD kaybı,
            3 = güvenli rota yok / ayrım nedeniyle başlanamadı.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import time

import ayrim as ayrim_mod
import gorev_alani as ga
import qr_pass as q
import tarama_plan as tp

LOOP_HZ = 20
EXIT_ROUTE_REJECTED = q.EXIT_ROUTE_REJECTED


def log(msg):
    print(f"{time.strftime('%H:%M:%S')}  {msg}", flush=True)


class Yurutucu:
    """Planı ilkel ilkel yürütür (ROS'suz; kuru testte sahte uçakla, uçuşta düğümle aynı sınıf).

    adim(n, e) → (konum, hız, ivme) setpoint'i. faz: "hat" | "donus" | "cikis" | "hold" (hold = setpoint'i
    çıkış hattı boyunca sürdür, çağıran Hold komutunu verir)."""

    def __init__(self, plan, ayrim=None, koridor_serbest=None, kayit=log, tam_tarama=False, us_cikis=None, olay=None):
        self.plan, self.p = plan, plan.p
        self.tam_tarama = tam_tarama           # True: tespit kaydedilir ama tarama tüm hatlar bitene dek sürer (haritalama)
        # us_cikis: None = eski çıkış (tespit edilen hat bitirilir → hat doğrultusunda çıkış Hold'u). dict = tespitte
        # ÜSSE YÖNLÜ ÇIKIŞ (tp.us_cikisi): {"us": (N, E), "ayrilma": m, "gecis_payi": m, "kamikaze": (N, E)|None,
        # "kamikaze_pay": m, "koridor_yasak": bool}. 2026-12-14, uzak arama çemberi.
        self.us_cikis = us_cikis
        self.olay = olay or (lambda faz, aciklama, **ek: None)
        self.cikis_bilgi = None                 # üsse yönlü çıkış özeti (sonuç dosyasına)
        self.cember_disi = None                 # tespit sonrası keşifin çemberden ayrıldığı an (faz kesif_cember_disi)
        self.son_t = 0.0                        # çağıranın saati (olay kayıtları için; ucus() günceller)
        self.ayrim, self.kayit = ayrim, kayit
        self.koridor_serbest = koridor_serbest or (lambda: True)
        self.kalan = list(plan.sira)            # henüz uçulmamış hatlar (plan sırasıyla)
        self.ucuslar = []                       # [{hat, c, yon, x_giris, x_maks, ...}]
        self.tespit = None
        self.dur_nedeni = None                  # tarama neden bitti
        self.faz = None
        self.ilkeller, self.i, self.ilerleme = [], 0, 0.0
        self.hat_no = self.g = None
        self.cikis = None
        self.atlanan = {}                       # hat → son ret nedeni
        self.donusler = []                      # [{tur, D_m, x_maks_m (|yanal|), x_son_m, direk_min_m}]

    # ── durum geçişleri ──
    def baslat(self):
        self.hat_no, self.g = self.kalan.pop(0), self.plan.g0
        self._hat_ac()

    def _hat_ac(self):
        c = self.plan.hatlar[self.hat_no]
        self.faz, self.ilkeller, self.i, self.ilerleme = "hat", [tp.hat_ilkeli(self.p, c, self.g)], 0, 0.0
        self.ucuslar.append({"hat": self.hat_no, "c_m": round(c, 1), "yon": self.g, "x_giris_m": None, "x_maks_m": 0.0,
                             "direk_min_m": math.inf})
        self.kayit(f"HAT {len(self.ucuslar)}/{len(self.plan.sira)}: c={c:+.1f} m, yön {'ileri' if self.g > 0 else 'geri'}"
                   f" (kalan {len(self.kalan)})")

    def hat_denetimi(self, j, g_yeni, bag):
        """Sıradaki hat adayı için canlı denetim → (uygun, neden)."""
        p, c = self.p, self.plan.hatlar[j]
        if bag["ilkeller"] is None:
            return False, "dönüş bağlantısı yok: " + bag.get("neden", "")
        if tp.cikis(p, c, g_yeni) is None:
            return False, "güvenli çıkış Hold'u yok"
        pr = tp.hat_ilkeli(p, c, g_yeni)
        if tp.hat_uygun(p, c)[2] and not self.koridor_serbest():
            return False, "hat kalkış koridorunu kesiyor ve koridor serbest değil"
        if self.ayrim is not None:
            ok, _, neden = self.ayrim.bacak(pr["a"], pr["b"], p.irtifa, p.irtifa)
            if not ok:
                return False, "AYRIM — " + neden
            for b in bag["ilkeller"]:               # dönüş: ilkellerin kirişleri (iz payı ayrim içinde)
                a0, a1 = tp.ilkel_nokta(b, 0.0)[:2], tp.ilkel_nokta(b, b["uzunluk"])[:2]
                am = tp.ilkel_nokta(b, b["uzunluk"] / 2)[:2]
                for u, v in ((a0, am), (am, a1)):
                    ok, _, neden = self.ayrim.bacak(u, v, p.irtifa, p.irtifa)
                    if not ok:
                        return False, "AYRIM (dönüş) — " + neden
        return True, ""

    def _hat_bitti(self):
        if self.tespit is not None and not self.tam_tarama:
            return self._cikisa_gec("tespit")
        if self.ayrim is not None and self.ayrim.en_kucuk is not None and self.ayrim.en_kucuk[0] < self.ayrim.min_ayrim:
            return self._cikisa_gec(f"canlı ayrım ihlali (3B {self.ayrim.en_kucuk[0]:.0f} m < {self.ayrim.min_ayrim:.0f} m)")
        if not self.kalan:
            return self._cikisa_gec("tüm hatlar uçuldu")
        c = self.plan.hatlar[self.hat_no]
        for j in list(self.kalan):
            bag = tp.baglanti(self.p, c, self.plan.hatlar[j], self.g)
            ok, neden = self.hat_denetimi(j, -self.g, bag)
            if ok:
                if j != self.kalan[0]:
                    self.kayit(f"SIRA DEĞİŞTİ: {[self.atlanan.get(k) for k in self.kalan[:self.kalan.index(j)]]} → "
                               f"hat c={self.plan.hatlar[j]:+.1f} öne alındı")
                self.kalan.remove(j)
                self.faz, self.ilkeller, self.i, self.ilerleme = "donus", bag["ilkeller"], 0, 0.0
                self._sonraki = j
                self.donusler.append({"tur": bag["tur"], "D_m": round(bag["D"], 1), "x_maks_m": 0.0, "x_son_m": None,
                                      "direk_min_m": math.inf})
                self.kayit(f"DÖNÜŞ → c={self.plan.hatlar[j]:+.1f} m: {bag['tur']}, D {bag['D']:.0f} m, "
                           f"uzunluk {bag['uzunluk']:.0f} m, direk ≥ {bag['direk_m']:.0f} m")
                return
            self.atlanan[j] = neden
            self.kayit(f"hat c={self.plan.hatlar[j]:+.1f} şimdi uçulamıyor: {neden}")
        self._cikisa_gec("kalan hatlar uçulamıyor: " + "; ".join(
            f"c={self.plan.hatlar[j]:+.1f}: {self.atlanan[j]}" for j in self.kalan))

    def _cikisa_gec(self, neden):
        self.dur_nedeni = neden
        self.cikis = tp.cikis(self.p, self.plan.hatlar[self.hat_no], self.g)
        E = tp.ilkel_nokta(self.ilkeller[-1], self.ilkeller[-1]["uzunluk"])[:2]
        self.faz, self.ilkeller, self.i, self.ilerleme = "cikis", [tp.hat(E, self.cikis["P"])], 0, 0.0
        self.kayit(f"TARAMA DURDU ({neden}) → çıkış: {self.cikis['L']:.0f} m düz, Hold'a geçiş "
                   f"({self.cikis['P'][0]:.0f}, {self.cikis['P'][1]:.0f}), Hold merkezi "
                   f"({self.cikis['M'][0]:.0f}, {self.cikis['M'][1]:.0f}), çember–direk ≥ {self.cikis['direk_m']:.0f} m")

    def tespit_bildir(self, d):
        """İlk geçerli tespit: yeni hat açılmaz. True = bu çağrı ilk tespitti."""
        if self.tespit is not None:
            return False
        self.tespit = dict(d, hat=self.hat_no, faz=self.faz, ucus_sirasi=len(self.ucuslar))
        self.kayit(f"TESPİT: {d} — faz {self.faz}; " + (
            "tam tarama: kalan hatlar uçulacak" if self.tam_tarama
            else "üsse yönlü çıkış planlanıyor" if self.us_cikis else "uçulan hat bitirilip çıkış Hold'una gidilecek"))
        if self.us_cikis and not self.tam_tarama and self.faz in ("hat", "donus"):
            self._us_cikisi_baslat()
        return True

    def _us_cikisi_baslat(self):
        """Tespit anında üsse yönlü çıkış: hattaysa marker kestiriminin gecis_payi m ötesine kadar (en çok hat sonuna)
        düz devam (marker kadrajdan çıksın, gözlem sürsün), sonra yay + düz bacak → P'de Hold (tp.us_cikisi).
        Dönüşteyse o anki noktadan. Uygun yol yoksa eski çıkış (hat bitirilir) — kaydedilir."""
        uc = self.us_cikis
        T = (float(self.tespit["x_kuzey"]), float(self.tespit["y_dogu"]))
        pr = self.ilkeller[self.i]
        if self.faz == "hat":
            il_T = tp.ilkel_ilerleme(pr, *T)[0]
            il_S = min(pr["uzunluk"], max(self.ilerleme + 1.0, il_T + uc["gecis_payi"]))
            S = tp.ilkel_nokta(pr, il_S)[:2]
            on = [tp.hat(pr["a"], S)] if il_S > 1e-6 else []
            psi = pr["psi"]
        else:
            n, e, psi = tp.ilkel_nokta(pr, max(0.0, min(pr["uzunluk"], self.ilerleme)))
            S, on = (n, e), []
        c = tp.us_cikisi(self.p, S, psi, T, uc["us"], uc["ayrilma"], uc.get("kamikaze"), uc.get("kamikaze_pay", 150.0),
                         uc.get("koridor_yasak", True))
        if c is None:
            self.kayit("ÜSSE YÖNLÜ ÇIKIŞ YOK (direk/koridor/alan/ayrılma koşulları) — eski çıkış: hat bitirilecek")
            self.cikis_bilgi = {"mod": "hat", "neden": "üsse yönlü çıkış yolu bulunamadı"}
            return
        self.dur_nedeni = "tespit"
        self.cikis = c
        if self.faz == "hat":
            self.ilkeller, self.i = on + c["ilkeller"], 0          # ilerleme aynı hattın başından sürer
        else:
            self.ilkeller, self.i, self.ilerleme = c["ilkeller"], 0, 0.0
        self.faz = "cikis"
        self.cikis_bilgi = {"mod": "us", "S": [round(S[0], 1), round(S[1], 1)], "P": [round(c["P"][0], 1), round(c["P"][1], 1)],
                            "M": [round(c["M"][0], 1), round(c["M"][1], 1)], "yol_m": round(c["L"] + tp.uzunluk(on), 1),
                            "donus": ("sağ" if c["s"] > 0 else "sol"), "donus_deg": round(c["donus_deg"], 1),
                            "D_m": c["D"], "ayrilma_yolu_plan_m": round(c["ayrilma_yolu_m"] + tp.uzunluk(on), 1),
                            "direk_m": round(c["direk_m"], 1), "us_yonu_deg": round(c["us_yonu_deg"], 1),
                            "kamikaze_min_m": None if math.isinf(c["kamikaze_min_m"]) else round(c["kamikaze_min_m"], 1),
                            "kamikaze_ok": c["kamikaze_ok"], "T_kestirim": [round(T[0], 1), round(T[1], 1)]}
        self.kayit(f"ÜSSE YÖNLÜ ÇIKIŞ: {'hat ' + format(tp.uzunluk(on) - self.ilerleme, '.0f') + ' m daha, ' if on else ''}"
                   f"{self.cikis_bilgi['donus']} dönüş {c['donus_deg']:.0f}° (R {self.p.r_donus:.0f}) → düz "
                   f"{c['ilkeller'][-1]['uzunluk']:.0f} m → Hold ({c['P'][0]:.0f}, {c['P'][1]:.0f}), merkez "
                   f"({c['M'][0]:.0f}, {c['M'][1]:.0f}); marker kestirimine {uc['ayrilma']:.0f} m'ye plan yolu "
                   f"{self.cikis_bilgi['ayrilma_yolu_plan_m']:.0f} m; direk ≥ {c['direk_m']:.0f} m"
                   + ("" if uc.get("kamikaze") is None else f"; kamikaze üs→hedef hattına ≥ {c['kamikaze_min_m']:.0f} m"
                      + ("" if c["kamikaze_ok"] else f" (< {uc.get('kamikaze_pay', 150.0):.0f} m İSTENEN)")))
        self.olay("kesif_cikis", f"tespit sonrası üsse yönlü çıkış: Hold ({c['P'][0]:.0f}, {c['P'][1]:.0f}) → merkez "
                  f"({c['M'][0]:.0f}, {c['M'][1]:.0f})", cikis=self.cikis_bilgi)

    def _cember_disi_denetle(self, n, e):
        """Tespitten sonra keşif marker kestiriminden ≥ ayrilma m ve arama alanı dışında → bir kez kesif_cember_disi."""
        if self.tespit is None or self.cember_disi is not None or self.tam_tarama:
            return
        T = (float(self.tespit["x_kuzey"]), float(self.tespit["y_dogu"]))
        ayr = self.us_cikis["ayrilma"] if self.us_cikis else 250.0
        dT = math.dist((n, e), T)
        if dT >= ayr and not tp.alan_icinde(self.p, n, e):
            self.cember_disi = {"konum": [round(n, 1), round(e, 1)], "marker_uzaklik_m": round(dT, 1),
                                "merkez_uzaklik_m": round(math.dist((n, e), self.p.merkez), 1), "faz": self.faz,
                                "t": round(self.son_t, 2)}
            self.kayit(f"ÇEMBER DIŞI: marker kestirimine {dT:.0f} m (≥ {ayr:.0f}), çember merkezine "
                       f"{self.cember_disi['merkez_uzaklik_m']:.0f} m — faz kesif_cember_disi")
            self.olay("kesif_cember_disi", f"keşif çemberden ayrıldı: marker kestirimine {dT:.0f} m",
                      konum=self.cember_disi["konum"], marker_uzaklik_m=self.cember_disi["marker_uzaklik_m"])

    # ── her döngü ──
    def adim(self, n, e):
        pr = self.ilkeller[self.i]
        il, x = tp.ilkel_ilerleme(pr, n, e, self.ilerleme)
        self.ilerleme = max(self.ilerleme, min(il, pr["uzunluk"] + 200.0))
        if self.faz == "hat":
            u = self.ucuslar[-1]
            alanda = tp.alan_icinde(self.p, n, e)
            if alanda:
                if u["x_giris_m"] is None:
                    u["x_giris_m"] = round(x, 2)
                u["x_maks_m"] = round(max(u["x_maks_m"], abs(x)), 2)
            u["direk_min_m"] = round(min(u["direk_min_m"], q.pylon_dist((n, e))), 1)
            if not alanda and u["x_giris_m"] is None:
                u["x_uzatma_maks_m"] = round(max(u.get("x_uzatma_maks_m", 0.0), abs(x)), 2)   # kutuya girmeden önceki 40 m
        elif self.faz == "donus":
            dn_ = self.donusler[-1]
            dn_["x_maks_m"] = round(max(dn_["x_maks_m"], abs(x)), 2)
            dn_["x_son_m"] = round(x, 2)
            dn_["direk_min_m"] = round(min(dn_["direk_min_m"], q.pylon_dist((n, e))), 1)
        self.son_x = x
        self._cember_disi_denetle(n, e)
        while self.faz != "hold" and self.ilerleme >= self.ilkeller[self.i]["uzunluk"] - 0.5:
            tasma = self.ilerleme - self.ilkeller[self.i]["uzunluk"]
            if self.i + 1 < len(self.ilkeller):
                self.i, self.ilerleme = self.i + 1, max(0.0, tasma)
            elif self.faz == "hat":
                self._hat_bitti()
            elif self.faz == "donus":
                self.hat_no, self.g = self._sonraki, -self.g
                self._hat_ac()
            elif self.faz == "cikis":
                self.faz = "hold"
                self.ilerleme = self.ilkeller[self.i]["uzunluk"]
                break
            il, _ = tp.ilkel_ilerleme(self.ilkeller[self.i], n, e, self.ilerleme)
            self.ilerleme = max(self.ilerleme, il)
        pr = self.ilkeller[self.i]
        il = self.ilerleme
        if self.faz == "hold":                     # çıkış hattının uzantısında en yakın nokta (akış sürsün)
            il = max(il, tp.ilkel_ilerleme(pr, n, e)[0])
        return tp.ilkel_setpoint(pr, il, self.p.hiz, self.p.irtifa)


def olay_yaz(yol, faz, aciklama, kayit=log, **ek):
    """Görev olay dosyasına (JSONL) faz kaydı — kesif_inis.olay ile aynı biçim (gorev_durum.py okur)."""
    kayit(f"[faz] {faz}: {aciklama}")
    if not yol:
        return
    with open(yol, "a") as f:
        f.write(json.dumps({"t": round(time.time(), 3), "faz": faz, "aciklama": aciklama, "kaynak": "alan_tarama", **ek},
                           ensure_ascii=False, default=str) + "\n")


def us_cikis_ayari(args, p, kayit=print):
    """--cikis: 'hat' eski çıkış; 'us' tespitte üsse yönlü çıkış; 'auto' (varsayılan): üs arama alanının ayrılma
    mesafesi ötesindeyse 'us', değilse 'hat' (orijin merkezli eski demo → 'hat', davranış aynı). Dönüş: dict | None."""
    mod = getattr(args, "cikis", "auto") or "auto"
    us = tuple(getattr(args, "us", None) or (0.0, 0.0))
    ayr = getattr(args, "ayrilma", 250.0)
    if mod == "auto":
        mod = "us" if math.dist(us, p.merkez) >= p.yari + ayr else "hat"
    if mod != "us" or getattr(args, "tam_tarama", False):
        return None
    k = getattr(args, "kamikaze_us", None)
    return {"us": us, "ayrilma": ayr, "gecis_payi": getattr(args, "gecis_payi", 60.0),
            "kamikaze": None if k is None else tuple(k), "kamikaze_pay": getattr(args, "kamikaze_pay", 150.0),
            "koridor_yasak": not getattr(args, "koridor_yok", False)}


def tespit_gecerli(d, p, icerik):
    """/hedef_konum JSON'u tarama tespiti sayılır mı: içerik eşleşmeli, konum kutunun içinde (± 20 m) olmalı."""
    if icerik and d.get("icerik") != icerik:
        return False
    try:
        n, e = float(d["x_kuzey"]), float(d["y_dogu"])
    except (KeyError, TypeError, ValueError):
        return False
    return tp.alan_icinde(p, n, e, 20.0)


def ucus(node, plan, args, ayr=None, spin=None, saat=time.monotonic, res=None, kayit=log):
    """Taşıma → hizalama → OFFBOARD tarama → Hold. node arayüzü: pos, offboard(), stream_yol(), reposition(),
    offboard_iste(), hold_iste(), hold_dogrulandi(t0), mod_adi(), tespitler (liste; düğüm doldurur)."""
    p = plan.p
    res = {} if res is None else res
    gi = plan.giris()
    d, r = p.d(plan.g0), p.r(plan.g0)
    S = gi["bas"]

    def koridor_serbest():
        if getattr(args, "koridor_yok", False):    # öteki araç uzak üste (yerden kalkış senaryosu): doğu koridoru kullanılmıyor
            return True
        if ayr is None or not ayr.goruldu:
            return True
        dg = ayr.diger()
        return dg["tur"] in ("hold", "hareketli") and dg.get("irtifa", 0.0) > 30.0

    olay_dosya = getattr(args, "olay_dosya", None)
    yur = Yurutucu(plan, ayr, koridor_serbest, kayit, tam_tarama=getattr(args, "tam_tarama", False),
                   us_cikis=us_cikis_ayari(args, p, kayit),
                   olay=lambda faz, aciklama, **ek: olay_yaz(olay_dosya, faz, aciklama, kayit, **ek))
    res["plan"] = plan.ozet()
    res["cikis_modu"] = "us" if yur.us_cikis else "hat"
    # ── 0. İlk hat canlı denetimi (ayrım / koridor) ──
    c0 = plan.hatlar[plan.sira[0]]
    pr0 = tp.hat_ilkeli(p, c0, plan.g0)
    if tp.hat_uygun(p, c0)[2] and not koridor_serbest():
        kayit("ROTA REDDEDİLDİ: ilk hat kalkış koridorunu kesiyor ve öteki araç havada değil — komut gönderilmedi")
        res.update(sonuc="rota_reddedildi", neden="koridor")
        return EXIT_ROUTE_REJECTED
    if ayr is not None:
        ok, _, neden = ayr.bacak(gi["teget"], pr0["b"], p.irtifa, p.irtifa)
        if not ok:
            kayit(f"ROTA REDDEDİLDİ: ilk hat — {neden} — komut gönderilmedi, uçak mevcut Hold'da")
            res.update(sonuc="rota_reddedildi", neden="AYRIM — " + neden)
            return EXIT_ROUTE_REJECTED
    # ── 1. Taşıma ──
    kod, tinfo = q.transit(node, gi["H"], p.irtifa, args.clear, max_hops=args.max_hops, replan_wait=args.replan_wait,
                           spin=spin, clock=saat, margin=args.track_margin, ayrim=ayr,
                           curve_margin=None if getattr(args, "curve_margin", q.CURVE_MARGIN) < 0
                           else getattr(args, "curve_margin", q.CURVE_MARGIN))
    res["tasima"] = tinfo
    if kod:
        res.update(sonuc="rota_reddedildi" if kod == EXIT_ROUTE_REJECTED else "komut_reddi")
        return kod
    # ── 2. Hizalama ──
    yur.baslat()
    t0 = saat()
    sonraki_log, deneme, son_deneme = t0, 0, -1e9
    while True:
        spin()
        if args.abort_file and os.path.exists(args.abort_file):
            kayit("abort-file — hazırlık durduruldu")
            res.update(sonuc="abort", neden="abort-file (hizalama)")
            return 2
        ps = node.pos
        dn, de = ps.x - S[0], ps.y - S[1]
        s, x = dn * d[0] + de * d[1], dn * r[0] + de * r[1]
        node.stream_yol((S[0] + s * d[0], S[1] + s * d[1], -p.irtifa), (p.hiz * d[0], p.hiz * d[1], 0.0), None)
        err = math.degrees(math.remainder(math.atan2(ps.vy, ps.vx) - math.atan2(d[1], d[0]), 2 * math.pi))
        distH = math.hypot(ps.x - gi["H"][0], ps.y - gi["H"][1])
        hazir = (-15.0 <= err <= 5.0 and abs(x) < 20.0 and s < -args.hizali_mesafe and abs(-ps.z - p.irtifa) < 5.0
                 and 50.0 <= distH <= 110.0)
        simdi = saat()
        if simdi >= sonraki_log:
            sonraki_log += 5.0
            kayit(f"hizalama: H'ye {distH:5.0f} m  s={s:+6.0f}  x={x:+6.1f} m  rota hatası={err:+6.1f}°  "
                  f"irtifa={-ps.z:5.1f} m  mod={node.mod_adi()}")
        if node.offboard():
            break
        if hazir or deneme:
            if deneme >= 10:
                kayit("HATA: 10 denemede OFFBOARD'a geçilemedi")
                res.update(sonuc="offboard_yok")
                return 1
            if simdi - son_deneme >= 1.0:
                deneme, son_deneme = deneme + 1, simdi
                node.offboard_iste()
                kayit(f"DO_SET_MODE → OFFBOARD (deneme {deneme}): s={s:+.0f} m, x={x:+.1f} m, rota hatası={err:+.1f}°")
        if simdi - t0 > args.align_timeout:
            kayit(f"HATA: {args.align_timeout:.0f} sn içinde hizalanamadı")
            res.update(sonuc="hizalama_zaman_asimi")
            return 1
    kayit(f"OFFBOARD ✔ ({saat() - t0:.0f} sn hizalama): s={s:+.0f} m, x={x:+.1f} m, irtifa={-node.pos.z:.1f} m")
    res.update(devralma_s_m=round(s, 1), devralma_x_m=round(x, 1))
    # Canlı ayrım ihlali kuralı yalnız TARAMA sırasındaki ayrıma bakar: taşıma dönemindeki en küçük değer ayrı saklanır
    onceki_ayrim = None
    if ayr is not None:
        onceki_ayrim, ayr.en_kucuk = ayr.en_kucuk, None
        res["ayrim_tasima"] = None if onceki_ayrim is None else round(onceki_ayrim[0], 1)
    # ── 3. Tarama ──
    t_tarama = saat()
    iz, iz_t = None, t_tarama
    if getattr(args, "iz", None):
        iz = open(args.iz, "w")
        iz.write("t,n,e,irtifa,vn,ve,faz,ilkel,hat_sirasi,yanal,t_duvar\n")
    sonraki_log = t_tarama
    islenen = 0
    while yur.faz != "hold":
        spin()
        yur.son_t = saat() - t_tarama
        if (args.abort_file and os.path.exists(args.abort_file)) or not node.offboard():
            neden = "abort-file" if args.abort_file and os.path.exists(args.abort_file) else f"OFFBOARD kaybı (mod={node.mod_adi()})"
            kayit(f"DURDU: {neden} — setpoint akışı kesildi")
            res.update(sonuc="abort", neden=neden, ucuslar=yur.ucuslar, tespit=yur.tespit)
            return 2
        while islenen < len(node.tespitler):
            dd = node.tespitler[islenen]
            islenen += 1
            if tespit_gecerli(dd, p, args.icerik) and yur.tespit_bildir(
                    {k: dd.get(k) for k in ("x_kuzey", "y_dogu", "icerik", "damga_sim", "kare_no")}):
                yur.tespit["tarama_sn"] = round(saat() - t_tarama, 1)
                yur.tespit["ucak"] = [round(node.pos.x, 1), round(node.pos.y, 1), round(-node.pos.z, 1)]
        ps = node.pos
        konum, hiz, ivme = yur.adim(ps.x, ps.y)
        node.stream_yol(konum, hiz, ivme)
        if iz is not None and saat() >= iz_t:
            iz_t += 0.2
            iz.write(f"{saat() - t_tarama:.2f},{ps.x:.2f},{ps.y:.2f},{-ps.z:.2f},{ps.vx:.2f},{ps.vy:.2f},{yur.faz},"
                     f"{yur.ilkeller[yur.i]['tur']},{len(yur.ucuslar)},{getattr(yur, 'son_x', 0.0):.2f},{time.time():.3f}\n")
        if saat() >= sonraki_log:
            sonraki_log += 2.0
            pr = yur.ilkeller[yur.i]
            _, x = tp.ilkel_ilerleme(pr, ps.x, ps.y, yur.ilerleme)
            kayit(f"{yur.faz:5s} {pr['tur']} {yur.ilerleme:6.0f}/{pr['uzunluk']:.0f} m  x={x:+6.2f} m  irtifa={-ps.z:6.2f} m  "
                  f"yer_hızı={math.hypot(ps.vx, ps.vy):5.2f}  direk={q.pylon_dist((ps.x, ps.y)):.0f} m"
                  + ("" if ayr is None or ayr.en_kucuk is None else f"  ayrım_min={ayr.en_kucuk[0]:.0f} m"))
    if ayr is not None:
        res["ayrim_tarama"] = None if ayr.en_kucuk is None else round(ayr.en_kucuk[0], 1)
        if onceki_ayrim is not None and (ayr.en_kucuk is None or onceki_ayrim[0] < ayr.en_kucuk[0]):
            ayr.en_kucuk = onceki_ayrim              # genel özet (main) tüm koşunun en küçüğünü yazar
    res.update(tarama_sn=round(saat() - t_tarama, 1), donusler=yur.donusler, ucuslar=yur.ucuslar, ucular_hat=len(yur.ucuslar),
               tespit=yur.tespit, dur_nedeni=yur.dur_nedeni, atlanan={str(k): v for k, v in yur.atlanan.items()},
               ucmayan_hat=[round(plan.hatlar[j], 1) for j in yur.kalan], cikis=yur.cikis_bilgi)
    if yur.cember_disi is not None:
        cd = dict(yur.cember_disi)
        if yur.tespit and yur.tespit.get("tarama_sn") is not None:
            cd["tespitten_sn"] = round(cd["t"] - yur.tespit["tarama_sn"], 1)
        res["cember_disi"] = cd
    if iz is not None:
        iz.close()
    # ── 4. Hold (akış mod değişene kadar sürer) ──
    if args.done_file:
        with open(args.done_file, "w") as f:
            f.write(f"tarama bitti: {yur.dur_nedeni}\n")
    t_hold, son_komut, hold_ok = saat(), -1e9, False
    while saat() - t_hold < 8.0:
        spin()
        ps = node.pos
        node.stream_yol(*yur.adim(ps.x, ps.y))
        if node.hold_dogrulandi(t_hold):
            hold_ok = True
            break
        if saat() - son_komut >= 0.5:
            son_komut = saat()
            node.hold_iste()
    kayit(f"Hold: {'✔ (nav_state AUTO_LOITER; akış mod değişene kadar sürdü)' if hold_ok else '✘ 8 sn içinde doğrulanamadı'}")
    res["hold"] = hold_ok
    if hold_ok:
        M = yur.cikis["M"]
        ok_a, neden_a = True, ""
        if ayr is not None:
            ok_a, _, neden_a = ayr.cember(M, p.irtifa)
        if ok_a:
            ok = node.reposition(M[0], M[1], p.irtifa)
            kayit(f"DO_REPOSITION → çıkış Hold merkezi ({M[0]:.0f}, {M[1]:.0f}), {p.irtifa:.0f} m: "
                  f"{'kabul' if ok else 'KABUL EDİLMEDİ'}")
            res["cikis_hold"] = {"merkez": [round(M[0]), round(M[1])], "kabul": bool(ok)}
        else:
            kayit(f"çıkış Hold merkezi komutu verilmedi ({neden_a}) — uçak geçiş noktasındaki Hold'da")
            res["cikis_hold"] = {"merkez": None, "neden": neden_a}
    res["sonuc"] = "tespit" if yur.tespit else ("bulunamadi" if not yur.kalan else "kesildi")
    kayit(f"ÖZET: {res['sonuc']} — {len(yur.ucuslar)}/{len(plan.sira)} hat, tarama {res['tarama_sn']:.0f} sn; "
          f"neden: {yur.dur_nedeni}" + (f"; tespit {yur.tespit}" if yur.tespit else ""))
    return 0 if hold_ok else 1


def serit_kameradan(args, kayit=print):
    """--serit-kamera: tespit şeridi W ve hat aralığı kamera modelinden (kamera_geometri.tespit_seridi, en kötü
    durum marker yaw'ı × roll ±roll_pay × pitch ±pitch_pay); --yan-ortusme > 0 → komşu hatların görüntüleri en az
    bu oranda örtüşür (görüntü birleştirme). Verilmezse elle --serit / --hat-araligi. Dönüş (W, hat_araligi)."""
    if not getattr(args, "serit_kamera", None):
        if getattr(args, "yan_ortusme", 0.0) > 0:
            kayit("UYARI: --yan-ortusme yalnız --serit-kamera ile uygulanır; yok sayıldı")
        return args.serit, (args.hat_araligi if args.hat_araligi else args.serit)
    import kamera_geometri as kg
    kam = kg.Kamera.json_oku(args.serit_kamera)
    s = kg.tespit_seridi(kam, args.alt, roll_pay=args.roll_pay, pitch_pay=args.pitch_pay, kenar_px=args.kenar_px,
                         min_kenar_px=args.min_kenar_px)
    if s["W"] <= 0:
        raise SystemExit(f"HATA: {args.alt:g} m'de tespit şeridi yok (marker < {args.min_kenar_px:g} px?)")
    W = s["W"]
    d, Wg = kg.hat_araligi(kam, args.alt, W, args.yan_ortusme, args.roll_pay)
    if args.hat_araligi:
        d = min(d, args.hat_araligi)
    kayit(f"ŞERİT (kamera {os.path.basename(args.serit_kamera)}, {args.alt:g} m, roll ±{args.roll_pay:g}°, pitch "
          f"±{args.pitch_pay:g}°, kenar {args.kenar_px:g} px): tespit şeridi W {W:.1f} m [{s['alt']:+.1f}, {s['ust']:+.1f}], "
          f"marker ≥ {s['min_kenar_px']:.0f} px; görüntü şeridi {Wg:.1f} m → hat aralığı ≤ {d:.1f} m"
          + (f" (yan örtüşme ≥ %{100 * args.yan_ortusme:.0f})" if args.yan_ortusme > 0 else ""))
    return W, d


def gorev_oku(args, kayit=print):
    """Görev tanımı: --merkez-lat/--merkez-lon ya da --senaryo (YALNIZ "gorev" bölümü; "gercek" asla okunmaz).
    Senaryodaki yaricap_m, --daire verilmemişse (0) arama yarıçapı olur. Dönüş: (lat, lon, gorev) — lat/lon yoksa
    (None, None, gorev|None) ve merkez --merkez-n/--merkez-e'dir (eski davranış)."""
    gorev = ga.senaryo_gorev_oku(args.senaryo) if getattr(args, "senaryo", None) else None
    if (getattr(args, "merkez_lat", None) is None) != (getattr(args, "merkez_lon", None) is None):
        raise SystemExit("HATA: --merkez-lat ve --merkez-lon birlikte verilmeli")
    lat, lon = getattr(args, "merkez_lat", None), getattr(args, "merkez_lon", None)
    if lat is None and gorev is not None:
        lat, lon = gorev["lat"], gorev["lon"]
    if gorev is not None and gorev.get("yaricap_m"):
        if args.daire <= 0:
            args.daire = gorev["yaricap_m"]
        elif abs(args.daire - gorev["yaricap_m"]) > 1e-6:
            kayit(f"UYARI: --daire {args.daire:g} senaryodaki yaricap_m {gorev['yaricap_m']:g} ile farklı — --daire kullanılıyor")
    if lat is not None and (args.merkez_n or args.merkez_e):
        raise SystemExit("HATA: --merkez-n/--merkez-e ile --merkez-lat/--merkez-lon (ya da --senaryo) birlikte verilmez")
    return lat, lon, gorev


def gorev_merkezi(args, lat, lon, gorev, ref=None, kayit=print):
    """Arama merkezi (uav0 NED) ve kaynağı. lat/lon varsa uçağın EKF referansıyla (ref = vehicle_local_position
    ref_lat/ref_lon; PX4 map_projection) çevrilir — uçuşta tek yol. Kuru planda ref yoksa --ref-lat/--ref-lon, o da
    yoksa senaryodaki ned_referansi, o da yoksa merkez_ned (YALNIZ kuru/karşılaştırma) kullanılır."""
    if lat is None:
        return (args.merkez_n, args.merkez_e), "ned"
    kaynak = "enlem/boylam → NED (uçağın EKF referansı)"
    if ref is None:
        if getattr(args, "ref_lat", None) is not None and getattr(args, "ref_lon", None) is not None:
            ref, kaynak = (args.ref_lat, args.ref_lon), "enlem/boylam → NED (--ref-lat/--ref-lon; kuru)"
        elif gorev is not None and gorev.get("ned_referansi"):
            ref, kaynak = gorev["ned_referansi"], "enlem/boylam → NED (senaryo ned_referansi; YALNIZ kuru)"
        elif gorev is not None and gorev.get("merkez_ned"):
            m = gorev["merkez_ned"]
            kayit(f"UYARI (kuru): EKF referansı yok → senaryodaki merkez_ned ({m[0]:.1f}, {m[1]:.1f}) kullanıldı; "
                  "uçuşta merkez daima enlem/boylamdan uçağın referansıyla hesaplanır")
            return (float(m[0]), float(m[1])), "merkez_ned (YALNIZ kuru)"
        else:
            raise SystemExit("HATA: enlem/boylam merkezi için referans yok (kuru planda --ref-lat/--ref-lon verin)")
    n, e = ga.latlon_to_ne(lat, lon, ref[0], ref[1])
    kayit(f"GÖREV: merkez ({lat:.7f}, {lon:.7f}), R {args.daire:g} m → NED ({n:.1f}, {e:.1f}) [{kaynak}; ref "
          f"{ref[0]:.7f}, {ref[1]:.7f}]")
    if gorev is not None and gorev.get("merkez_ned"):
        m = gorev["merkez_ned"]
        kayit(f"  karşılaştırma: senaryo merkez_ned ({m[0]:.1f}, {m[1]:.1f}) → fark {math.dist((n, e), m):.2f} m "
              "(yalnız bilgi; kullanılmaz)")
    return (n, e), kaynak


def param_olustur(args, kayit=print, merkez=None, transit_maliyet=None):
    """merkez: (N, E) verilirse --merkez-n/--merkez-e yerine (enlem/boylamdan çevrilmiş merkez). transit_maliyet None:
    --transit-maliyet bayrağı ya da merkez enlem/boylamdan geldiyse (uzak görev çemberi) açık."""
    W, d = serit_kameradan(args, kayit)
    yari = args.daire if args.daire > 0 else args.kutu / 2
    if transit_maliyet is None:
        transit_maliyet = bool(getattr(args, "transit_maliyet", False))
    return tp.Param(psi0=args.yon if args.yon is not None else 0.0, yari=yari, daire=args.daire,
                    merkez=(args.merkez_n, args.merkez_e) if merkez is None else tuple(merkez), W=W, hat_araligi=d,
                    r_min=args.r_min, r_donus=args.r_donus, uzatma=args.uzatma, hat_payi=args.hat_payi,
                    donus_payi=args.donus_payi, hiz=args.speed, irtifa=args.alt, on_mesafe=args.on_mesafe,
                    transit_maliyet=transit_maliyet,
                    transit_payi=args.clear + args.track_margin,
                    supurme_payi=args.clear + max(0.0, getattr(args, "curve_margin", q.CURVE_MARGIN)),
                    **({} if getattr(args, "alan_siniri", None) is None else {"alan_siniri": args.alan_siniri}))


def plan_kur(p, args, baslangic, kayit=print):
    """Plan: sıra türü (--sira; daire → cim) ve daire modunda --yon verilmemişse yön seçimi (tp.planla_yon_sec)."""
    # Varsayılan: dönüş yolu en kısa sıra (atlamali arama tüm sıraları, çim sırası dahil, dener → hiçbir zaman daha
    # uzun değil). 2026-11-20 R 100 daire, 3 hat: çim 2300 m, en kısa 2207 m (0 → −59 → +59; dönüşler 550 + 457 m).
    sira = args.sira or "atlamali"
    sirali = sira == "cim"
    if p.daire > 0 and args.yon is None and not args.hat_sec and args.ilk_hat is None:
        plan, aday = tp.planla_yon_sec(p, range(0, 180, 15), baslangic, sirali)
        kayit(f"  yön adayları (yön: kapsama, toplam m{' + taşıma' if p.transit_maliyet and baslangic else ''}, hata): " + "; ".join(
            f"{y}°: " + ("—" if k is None else f"%{100 * k:.1f}, {t}") + (f" [{h}]" if h else "") for y, k, t, h in aday))
        return plan
    if p.daire == 0 and p.psi0 not in (0.0, 90.0):
        kayit("HATA: kutu modunda --yon 0 ya da 90 olmalı")
        return None
    return tp.planla(p, baslangic, sirali, sec=args.hat_sec, ilk=args.ilk_hat)


def plan_yazdir(plan, kayit=print, baslangic=None, us_cikis=None):
    p, o = plan.p, plan.ozet()
    kayit(f"PLAN ({o['alan']}): {o['hat_sayisi']} hat (aralık ≤ {p.hat_araligi:.1f} m, W {p.W:.1f} m), yön {p.psi0:.0f}°, "
          f"toplam {o['toplam_m']} m ≈ {o['sure_sn']} sn; geometrik kapsama %{100 * o['geometrik_kapsama']:.1f}, "
          f"C {o['C']:.2f}; dönüşler: {o['stadyum']} stadyum + {o['ampul']} ampul, R {p.r_donus:.0f} m; "
          f"direk: hat ≥ {o['hat_direk_min_m']} m, dönüş ≥ {o['donus_direk_min_m']} m")
    kayit("  sıra (yanal c, m): " + " → ".join(f"{plan.hatlar[i]:+.0f}{'↑' if plan.yon(k) > 0 else '↓'}"
                                               for k, i in enumerate(plan.sira)))
    gi = plan.giris()
    kayit(f"  giriş: hizalama Hold merkezi ({gi['H'][0]:.0f}, {gi['H'][1]:.0f}), hat başı ({gi['bas'][0]:.0f}, {gi['bas'][1]:.0f})")
    if baslangic is not None:
        ty = plan.transit(baslangic)
        if ty is None:
            kayit(f"  transit: ({baslangic[0]:.0f}, {baslangic[1]:.0f}) → H: planlanamadı (uçuşta qr_pass.transit reddeder)")
        else:
            from lora_yaklasma import ARENA_ENGELLER_UAV0
            binalar = [g for g in ARENA_ENGELLER_UAV0 if not g[0].startswith("direk")]
            tepe = max(g[3] for g in binalar)
            kayit(f"  transit: ({baslangic[0]:.0f}, {baslangic[1]:.0f}) → H {ty['uzunluk']:.0f} m ≈ "
                  f"{ty['uzunluk'] / p.hiz:.0f} sn, {ty['ara_nokta']} ara nokta "
                  + " → ".join(f"({a:.0f}, {b:.0f})" for a, b in ty["noktalar"])
                  + f"; direğe ≥ {ty['direk_m']:.0f} m (denetim ≥ {p.transit_payi:.0f} = 40 + iz payı), Hold girişi "
                  f"süpürmesi ≥ {ty['supurme_m']:.0f} m (denetim ≥ {p.supurme_payi:.0f}); binalar dikeyde "
                  f"ayrık (en yüksek {tepe:.0f} m + 15 < {p.irtifa:.0f} m)" + ("" if tepe + 15 < p.irtifa else " — DEĞİL!"))
        o["transit_m"] = None if ty is None else round(ty["uzunluk"])
    if us_cikis is not None:
        ornek = cikis_ornekleri(plan, us_cikis)
        for k, c in ornek:
            kayit(f"  üsse çıkış (marker hat {k + 1}'in çember ortasında): " + (
                "YOK — eski çıkış" if c is None else
                f"{'sağ' if c['s'] > 0 else 'sol'} {c['donus_deg']:.0f}° + düz {c['ilkeller'][-1]['uzunluk']:.0f} m, "
                f"Hold ({c['P'][0]:.0f}, {c['P'][1]:.0f}) → merkez ({c['M'][0]:.0f}, {c['M'][1]:.0f}); marker'dan "
                f"{us_cikis['ayrilma']:.0f} m'ye {c['ayrilma_yolu_m'] + us_cikis['gecis_payi']:.0f} m ≈ "
                f"{(c['ayrilma_yolu_m'] + us_cikis['gecis_payi']) / p.hiz:.0f} sn; direk ≥ {c['direk_m']:.0f} m"
                + ("" if us_cikis.get("kamikaze") is None else f"; kamikaze hattına ≥ {c['kamikaze_min_m']:.0f} m")))
    hata = plan.dogrula()
    kayit("  doğrulama: " + ("uygun" if not hata else "HATA — " + "; ".join(hata)))
    return not hata


def cikis_ornekleri(plan, uc):
    """Kuru plan için: marker her hattın çember ortasında (yanal c, t = 0) tespit edilseydi üsse yönlü çıkış (tp.us_cikisi;
    çıkış marker'ın gecis_payi m ötesinde başlar). Dönüş: [(uçuş sırası k, çıkış | None)]."""
    p, out = plan.p, []
    for k in range(len(plan.sira)):
        c_, g = plan.hatlar[plan.sira[k]], plan.yon(k)
        T = p.nokta(0.0, c_)
        d = p.d(g)
        S = (T[0] + uc["gecis_payi"] * d[0], T[1] + uc["gecis_payi"] * d[1])
        out.append((k, tp.us_cikisi(p, S, math.atan2(d[1], d[0]), T, uc["us"], uc["ayrilma"], uc.get("kamikaze"),
                                    uc.get("kamikaze_pay", 150.0), uc.get("koridor_yasak", True))))
    return out


def arguman():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kutu", type=float, default=300.0, help="Kare kutu kenarı [m]")
    ap.add_argument("--merkez-n", type=float, default=0.0)
    ap.add_argument("--merkez-e", type=float, default=0.0)
    ap.add_argument("--merkez-lat", type=float, default=None,
                    help="Arama çemberi merkezi enlemi [°] (--merkez-lon ile). NED'e uçağın EKF referansıyla "
                         "(vehicle_local_position ref_lat/ref_lon, PX4 map_projection) çevrilir — gerçek uçuştaki gibi")
    ap.add_argument("--merkez-lon", type=float, default=None, help="Arama çemberi merkezi boylamı [°]")
    ap.add_argument("--senaryo", default=None, metavar="JSON",
                    help="Senaryo dosyası: YALNIZ 'gorev' bölümü okunur (lat, lon, yaricap_m; merkez_ned yalnız kuru "
                         "karşılaştırma). 'gercek' bölümü (marker gerçeği) asla okunmaz")
    ap.add_argument("--ref-lat", type=float, default=None, help="Kuru plan (--yalniz-plan): EKF referans enlemi [°]")
    ap.add_argument("--ref-lon", type=float, default=None, help="Kuru plan (--yalniz-plan): EKF referans boylamı [°]")
    ap.add_argument("--alan-siniri", type=float, default=None,
                    help="Dönüş/Hold alan sınırı yarı kenarı [m] (orijin ve arama merkezi çevresinde iki kutu; vars. 520)")
    ap.add_argument("--transit-maliyet", action="store_true",
                    help="Yön/ilk hat seçiminde başlangıçtan hizalama Hold'una taşıma yolunu da say (enlem/boylam "
                         "merkezde kendiliğinden açık)")
    ap.add_argument("--cikis", choices=("auto", "hat", "us"), default="auto",
                    help="Tespit sonrası çıkış. hat: uçulan hat bitirilir, hat doğrultusunda çıkış Hold'u (eski). us: "
                         "marker'ı --gecis-payi m geçince üsse (--us) dönülür, Hold marker kestiriminden ≥ --ayrilma m "
                         "ötede, üs yönünde. auto: üs arama alanının --ayrilma m ötesindeyse us, değilse hat")
    ap.add_argument("--us", type=float, nargs=2, default=(0.0, 0.0), metavar=("N", "E"),
                    help="Keşif üssü (kalkış noktası), uav0 NED [m]")
    ap.add_argument("--ayrilma", type=float, default=250.0,
                    help="Üsse çıkış: çıkış Hold çemberinin marker kestirimine en az uzaklığı; kesif_cember_disi eşiği [m]")
    ap.add_argument("--gecis-payi", type=float, default=60.0,
                    help="Üsse çıkış: tespit hattında marker kestiriminin bu kadar ötesine düz devam (kadrajdan çıksın) [m]")
    ap.add_argument("--kamikaze-us", type=float, nargs=2, default=None, metavar=("N", "E"),
                    help="Kamikaze üssü, uav0 NED [m] (ör. 200 −950): çıkış yolu/Hold üs → marker kestirimi hattından uzak seçilir")
    ap.add_argument("--kamikaze-pay", type=float, default=150.0,
                    help="Çıkış Hold çemberleri ve ayrılma ötesindeki yol – kamikaze üs→hedef hattı en az uzaklık [m]")
    ap.add_argument("--olay-dosya", default=None, help="Görev olayları JSONL (kesif_cikis, kesif_cember_disi fazları)")
    ap.add_argument("--yon", type=float, default=None,
                    help="Hat yönü [°] (0: K–G hatlar). Kutu: 0 ya da 90 (verilmezse 0). Daire: herhangi; verilmezse "
                         "0–165° (15° adım) arasından kapsaması en iyi, yolu en kısa doğrulanmış plan seçilir")
    ap.add_argument("--daire", type=float, default=0.0,
                    help="> 0: arama alanı (merkez-n, merkez-e) çevresinde bu yarıçaplı daire [m] (arena halkası 100); "
                         "--kutu yok sayılır")
    ap.add_argument("--sira", choices=("atlamali", "cim"), default=None,
                    help="atlamali: dönüş yolu en kısa sıra (varsayılan; tüm sıraları dener, çim sırası dahil); cim: çim "
                         "biçme makinesi — komşu hatlar sırayla, gidiş-dönüş (dar dönüşler ampul)")
    ap.add_argument("--serit", type=float, default=16.0, help="Güvenilir tespit şeridi W [m] (60 m irtifa, Adım 1)")
    ap.add_argument("--serit-kamera", default=None, metavar="JSON",
                    help="W'yi ve hat aralığını bu kamera kalibrasyonundan hesapla (kamera_geometri.py; --serit yok "
                         "sayılır, --hat-araligi üst sınır olur). Ör. kalibrasyon/w_nadir_10_sim.json")
    ap.add_argument("--roll-pay", type=float, default=2.0,
                    help="--serit-kamera: düz hatta roll payı [°] (sim 2026-11-20: p99 1,5°; rüzgârda ölçülmeli)")
    ap.add_argument("--pitch-pay", type=float, default=2.0, help="--serit-kamera: pitch payı [°]")
    ap.add_argument("--kenar-px", type=float, default=5.0, help="--serit-kamera: marker köşesi–görüntü kenarı en az [px]")
    ap.add_argument("--min-kenar-px", type=float, default=20.0, help="--serit-kamera: marker kenarı en az [px]")
    ap.add_argument("--yan-ortusme", type=float, default=0.0,
                    help="--serit-kamera: komşu hat görüntüleri en az bu oranda örtüşsün (0–0,9; görüntü birleştirme "
                         "için ~0,3 en az, fotogrametri 0,6–0,7). 0 = yalnız tespit şeridi")
    ap.add_argument("--tam-tarama", action="store_true",
                    help="Tespit taramayı kesmez: kaydedilir, tüm hatlar uçulur (haritalama / kapsama ölçümü)")
    ap.add_argument("--hat-araligi", type=float, default=0.0, help="En büyük hat aralığı [m]; 0 = W")
    ap.add_argument("--alt", type=float, default=60.0)
    ap.add_argument("--speed", type=float, default=15.0)
    ap.add_argument("--r-min", type=float, default=q.LOITER_R, help="En küçük dönüş yarıçapı (NAV_LOITER_RAD) [m]")
    ap.add_argument("--r-donus", type=float, default=85.0, help="Dönüş yayı yarıçapı [m] (atlama eşiği 2×)")
    ap.add_argument("--uzatma", type=float, default=100.0,
                    help="Hat uçlarında kutu dışı giriş/taşma payı [m] (uçuşta ölçüldü: 40 m yetmiyor, 100 m'de kutu içi hata < 1 m)")
    ap.add_argument("--hat-payi", type=float, default=40.0, help="Düz hat – direk en küçük yatay mesafe [m]")
    ap.add_argument("--donus-payi", type=float, default=40.0 + q.CURVE_MARGIN,
                    help="Dönüş – direk en küçük yatay mesafe [m] = 40 + yay iz payı (q.CURVE_MARGIN; 2026-12-16: 55 → 60, "
                         "t1'de yaylarda kalıcı dışa sapma 14–15,5 m)")
    ap.add_argument("--on-mesafe", type=float, default=150.0, help="Hizalama teğet noktası ilk hat başının gerisinde [m]")
    ap.add_argument("--hizali-mesafe", type=float, default=30.0, help="Devralma en geç hat başından bu kadar önce [m]")
    ap.add_argument("--baslangic", type=float, nargs=2, default=None, metavar=("N", "E"),
                    help="Sıra seçiminde uçağın başlangıç konumu (verilmezse canlı konum)")
    ap.add_argument("--icerik", default="HEDEF-01", help="Beklenen QR içeriği ('' = çözülmüş her içerik)")
    ap.add_argument("--clear", type=float, default=40.0, help="Taşıma bacakları – direk [m] (qr_pass)")
    ap.add_argument("--track-margin", type=float, default=q.TRACK_MARGIN)
    ap.add_argument("--curve-margin", type=float, default=q.CURVE_MARGIN,
                    help="Taşımada Hold'dan çıkış dönüşü + Hold'a giriş eğrisinin süpürdüğü alan için iz payı [m] "
                         "(denetim ≥ --clear + bu; qr_pass.transit_sweep). Negatif = süpürme denetimi kapalı (eski)")
    ap.add_argument("--max-hops", type=int, default=3)
    ap.add_argument("--replan-wait", type=float, default=60.0)
    ap.add_argument("--align-timeout", type=float, default=300.0)
    ap.add_argument("--min-ayrim", type=float, default=ayrim_mod.MIN_AYRIM, help="Öteki araca en küçük 3B ayrım [m]; 0 = kapalı")
    ap.add_argument("--diger-uav", type=int, default=1)
    ap.add_argument("--qr-baslat", action="store_true", help="/hedef_konum yayıncısı yoksa qr_online.py'yi bu düğüm başlatsın")
    ap.add_argument("--qr-log", default="/tmp/qr_online_log")
    ap.add_argument("--tespitsiz", action="store_true", help="qr_online olmadan da başla (yalnız yol doğrulama uçuşu)")
    ap.add_argument("--hat-sec", type=float, nargs="+", default=None, metavar="C",
                    help="Dilim uçuşu: yalnız bu yanal konumlara (m) en yakın hatlar uçulur")
    ap.add_argument("--ilk-hat", type=float, default=None, help="İlk uçulacak hat (yanal konum, m); verilmezse en kısa sıra")
    ap.add_argument("--koridor-yok", action="store_true",
                    help="Doğu kalkış koridoru (qr_pass.in_corridor; öteki araç orijin pistinde) denetimini kapat — öteki "
                         "araç uzak üsteyken (IHA_UAV1_SPAWN_NE, ör. 200,−950). Eskiden --hat-sec ile hedef hattı seçilerek "
                         "aşılıyordu (2026-11-20).")
    ap.add_argument("--iz", help="Tarama izini (5 Hz, PX4 kestirimi) bu CSV'ye yaz")
    ap.add_argument("--yalniz-plan", action="store_true", help="Planı yazdır ve çık (ROS düğümü açılmaz)")
    ap.add_argument("--done-file")
    ap.add_argument("--abort-file")
    ap.add_argument("--result")
    return ap


def main() -> int:
    args = arguman().parse_args()
    if args.koridor_yok:
        # 2026-12-14 k4: --koridor-yok eskiden yalnız hatları etkiliyordu; çembere transit (qr_pass.transit/plan_via)
        # koridoru yine denetleyip uzak çembere ~1,3 km dolambaç seçti. Koridor tümden kapatılır.
        q.KORIDOR_AKTIF = False
    kayit0 = print if args.yalniz_plan else log
    lat, lon, gorev = gorev_oku(args, kayit0)
    if args.yalniz_plan:
        merkez, _ = gorev_merkezi(args, lat, lon, gorev, None, print)
        p = param_olustur(args, print, merkez=merkez, transit_maliyet=True if lat is not None else None)
        bas = tuple(args.baslangic) if args.baslangic else None
        plan = plan_kur(p, args, bas)
        if plan is None:
            print("PLAN YOK: bu parametrelerle uçulabilir hat/sıra bulunamadı")
            return 1
        return 0 if plan_yazdir(plan, print, bas, us_cikis_ayari(args, p)) else 1
    for f in (args.done_file, args.abort_file):
        if not f:
            print("--done-file ve --abort-file gerekli (ya da --yalniz-plan)")
            return 1
        if os.path.exists(f):
            os.remove(f)

    import rclpy
    from px4_msgs.msg import OffboardControlMode, TrajectorySetpoint, VehicleCommand, VehicleCommandAck
    from std_msgs.msg import String
    from nav_izleyici import AUTO_LOITER, NavIzleyici
    from v2_orbit_mission import NAN3, control_mode_name, make_vehicle_command

    class Tarama(q.Pass):
        def __init__(self):
            super().__init__()
            self.tespitler = []
            self.nav = None
            self.create_subscription(String, "/hedef_konum", self._hedef, 10)

        def _hedef(self, m):
            try:
                self.tespitler.append(json.loads(m.data))
            except ValueError:
                pass

        def stream_yol(self, konum, hiz, ivme):
            ocm = OffboardControlMode()
            ocm.timestamp = self.ts()
            ocm.position = True
            self.pub_ocm.publish(ocm)
            sp = TrajectorySetpoint()
            sp.timestamp = self.ts()
            sp.position = [float(v) for v in konum]
            sp.velocity = [float(v) for v in hiz]
            sp.acceleration = NAN3 if ivme is None or not all(math.isfinite(v) for v in ivme) else [float(v) for v in ivme]
            sp.jerk = NAN3
            sp.yaw = math.nan
            sp.yawspeed = math.nan
            self.pub_sp.publish(sp)

        def mod_adi(self):
            return control_mode_name(self.mode)

        def offboard_iste(self):
            self.pub_cmd.publish(make_vehicle_command(0, self.ts(), VehicleCommand.VEHICLE_CMD_DO_SET_MODE, 1.0, 6.0))

        def hold_iste(self):
            self.ack.pop(VehicleCommand.VEHICLE_CMD_DO_SET_MODE, None)
            self.pub_cmd.publish(make_vehicle_command(0, self.ts(), VehicleCommand.VEHICLE_CMD_DO_SET_MODE, 1.0, 4.0, 3.0))

        def hold_dogrulandi(self, t0):
            nav = self.nav
            return bool(self.ack.get(VehicleCommand.VEHICLE_CMD_DO_SET_MODE) == VehicleCommandAck.VEHICLE_CMD_RESULT_ACCEPTED
                        and self.mode and self.mode.flag_control_auto_enabled and not self.mode.flag_control_offboard_enabled
                        and nav.nav == AUTO_LOITER and nav.fresh(1.5)
                        and nav.history and nav.history[-1][0] >= time.time() - (time.monotonic() - t0))

    rclpy.init()
    node = Tarama()
    nav = node.nav = NavIzleyici(0)
    res = {"baslangic": time.strftime("%H:%M:%S"), "arg": {k: v for k, v in vars(args).items() if not k.endswith("_file")}}
    qr_proc, ayr = None, None
    try:
        t0 = time.monotonic()
        while (node.pos is None or not node.pos.xy_global or node.mode is None) and time.monotonic() - t0 < 10:
            rclpy.spin_once(node, timeout_sec=0.1)
        ps = node.pos
        if ps is None or node.mode is None:
            log("HATA: konum / mod alınamadı")
            return 1
        if lat is not None and not ps.xy_global:
            log("HATA: EKF global referansı yok (xy_global False) — enlem/boylam merkezi NED'e çevrilemez")
            return 1
        merkez, kaynak = gorev_merkezi(args, lat, lon, gorev, (ps.ref_lat, ps.ref_lon) if lat is not None else None, log)
        p = param_olustur(args, log, merkez=merkez, transit_maliyet=True if lat is not None else None)
        res["gorev"] = {"merkez_ned": [round(merkez[0], 2), round(merkez[1], 2)], "kaynak": kaynak, "yaricap_m": p.daire,
                        **({} if lat is None else {"lat": lat, "lon": lon, "ref": [ps.ref_lat, ps.ref_lon]})}
        nav.wait_first(8.0)
        if not node.mode.flag_armed or node.landed or -ps.z < 30 or nav.nav != AUTO_LOITER:
            log(f"HATA: uçak hazır değil (arm={node.mode.flag_armed}, landed={node.landed}, irtifa={-ps.z:.1f}, "
                f"nav_state={nav.name()})")
            return 1
        # ── tespit zinciri hazır mı ──
        yay_n = node.count_publishers("/hedef_konum")
        if yay_n == 0 and args.qr_baslat:
            os.makedirs(args.qr_log, exist_ok=True)
            qr_proc = subprocess.Popen([sys.executable, "-u", os.path.join(q.HERE, "qr_online.py"), "--log", args.qr_log],
                                       stdout=open(os.path.join(args.qr_log, "qr_online_tarama.log"), "w"),
                                       stderr=subprocess.STDOUT)
            t = time.monotonic()
            while node.count_publishers("/hedef_konum") == 0 and time.monotonic() - t < 20:
                rclpy.spin_once(node, timeout_sec=0.2)
            yay_n = node.count_publishers("/hedef_konum")
            log(f"qr_online.py bu düğümce başlatıldı (pid {qr_proc.pid}); /hedef_konum yayıncısı: {yay_n}")
        # DDS keşfi düğüm açılır açılmaz tamamlanmamış olabilir (2026-11-20: yayıncı varken 0 sayıldı → tarama HATA).
        t = time.monotonic()
        while (node.count_publishers("/hedef_konum") == 0 or node.count_publishers("/uav0/camera/image") == 0) \
                and time.monotonic() - t < 15.0:
            rclpy.spin_once(node, timeout_sec=0.2)
        yay_n = node.count_publishers("/hedef_konum")
        zincir = {"qr_online": yay_n, "kamera": node.count_publishers("/uav0/camera/image"),
                  "role_dinleyen": node.count_subscribers("/hedef_konum") - 1,
                  "yaklasma_dinleyen": node.count_subscribers("/hedef_konum_role")}
        res["zincir"] = zincir
        log(f"zincir: qr_online yayıncı {zincir['qr_online']}, kamera köprüsü {zincir['kamera']}, lora_relay dinleyici "
            f"{zincir['role_dinleyen']}, /hedef_konum_role dinleyici (uav1) {zincir['yaklasma_dinleyen']}")
        if (zincir["qr_online"] == 0 or zincir["kamera"] == 0) and not args.tespitsiz:
            log("HATA: tarama boyunca tespit çalışmalı — qr_online / kamera köprüsü yok (LORA=1 ile başlat, "
                "--qr-baslat ya da yalnız yol doğrulaması için --tespitsiz)")
            return 1
        if zincir["role_dinleyen"] <= 0 or zincir["yaklasma_dinleyen"] <= 0:
            log("UYARI: röle / uav1 yaklaşma düğümü dinlemiyor — tespit olsa da zincir devam ETMEYECEK")
        # ── ayrım ──
        if args.min_ayrim > 0:
            ayr = ayrim_mod.DigerAracIzleyici(node, 0, args.diger_uav, kendi_konum=lambda: node.pos,
                                              min_ayrim=args.min_ayrim, iz_payi=args.track_margin)
            t = time.monotonic()
            while time.monotonic() - t < (ayrim_mod.HOLD_PENCERE + 1.5 if ayr.goruldu else 3.0):
                rclpy.spin_once(node, timeout_sec=0.1)
            dg = ayr.diger()
            log("ayrım denetimi: " + (f"uav{args.diger_uav} {dg['tur']}, irtifa {dg.get('irtifa', float('nan')):.0f} m; "
                                      f"eşik 3B {args.min_ayrim:.0f} m" if ayr.goruldu
                                      else f"uav{args.diger_uav} verisi YOK — denetim kapalı (tek araç?)"))
        bas = tuple(args.baslangic) if args.baslangic else (node.pos.x, node.pos.y)
        plan = plan_kur(p, args, bas, log)
        if plan is None or not plan_yazdir(plan, log, bas):
            log("HATA: uygun plan yok")
            res.update(sonuc="plan_yok")
            return 1
        node.tespitler.clear()
        return ucus(node, plan, args, ayr, spin=lambda: rclpy.spin_once(node, timeout_sec=1.0 / LOOP_HZ), res=res)
    finally:
        res["bitis"] = time.strftime("%H:%M:%S")
        if ayr is not None and ayr.ozet():
            res["ayrim_en_kucuk"] = ayr.ozet()
            log(f"AYRIM ÖZETİ: uav{args.diger_uav} ile gerçekleşen en küçük 3B ayrım {res['ayrim_en_kucuk']}")
        if args.result:
            with open(args.result, "a") as f:
                f.write(json.dumps(res, ensure_ascii=False, default=str) + "\n")
        if qr_proc is not None:
            log("not: bu düğümün başlattığı qr_online.py çalışır bırakıldı (zincir sürsün); launch_all.sh stop kapatır")
        nav.close()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    raise SystemExit(main())
