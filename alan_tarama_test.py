#!/usr/bin/env python3
"""
alan_tarama_test.py — alan taraması planı ve düğüm akışının kuru testi (uçuş yok, ROS düğümü yok).

Sahte uçak: kinematik model (15 m/s, dönüş hızı sınırı = V / 45 m, yol-teğet güdümü; Hold'da saat yönü 80 m
çember). PX4'ün gerçek izleme hatasını TEMSİL ETMEZ — amaç mantık: ilkel geçişleri, sıra, denetimler, tespit →
çıkış Hold'u, ayrım / koridor / abort dalları. Gerçek izleme hatası uçuşta ölçülecek. İstisna (2026-12-16):
yay_sapma > 0 ile Offboard yaylarında SITL'de ölçülen kalıcı DIŞA sapma (t1: +14,4 m, en çok 15,5) taklit edilir.

Kullanım:  source /opt/ros/humble/setup.bash && source ~/ros2_ws/install/setup.bash && python3 alan_tarama_test.py
"""
import math
import random
import sys
import types

import alan_tarama as at
import ayrim as ay
import qr_pass as q
import tarama_plan as tp

q.log = lambda m: None
DT = 0.05
n_assert = 0
EXIT = at.EXIT_ROUTE_REJECTED


def dogrula(kosul, ad):
    global n_assert
    n_assert += 1
    print(("✔ " if kosul else "✘ ") + ad)
    if not kosul:
        sys.exit(1)


class SahteUcak:
    class P:
        pass

    def __init__(self, n, e, alt=100.0, hedef_qr=None, W=16.0, offboard_kayip_t=None, offboard_kabul=True, yay_sapma=0.0):
        self.pos = self.P()
        self.pos.x, self.pos.y, self.pos.z, self.pos.vx, self.pos.vy = n, e, -alt, 15.0, 0.0
        self.psi, self.t = 0.0, 0.0
        self.mod = "hold"
        self.hold_merkez, self.hold_alt = (n, e + 80.0), alt
        self.sp = None
        self.tespitler, self.iz, self.komutlar = [], [], []
        self.hedef_qr, self.W = hedef_qr, W
        self.offboard_kayip_t, self.offboard_kabul = offboard_kayip_t, offboard_kabul
        self.akis_sayisi, self.son_akis_t = 0, -1.0
        self.her_adim = None
        self.maks_donus_hizi = 0.0
        self.yay_sapma = yay_sapma          # Offboard yayında (ivme sonlu) izlenen yolun dışa kayması [m]

    # ── düğüm arayüzü ──
    def offboard(self):
        return self.mod == "offboard"

    def mod_adi(self):
        return self.mod

    def stream_yol(self, konum, hiz, ivme):
        self.sp = (konum, hiz, ivme)
        self.akis_sayisi += 1
        self.son_akis_t = self.t

    def offboard_iste(self):
        if self.offboard_kabul and self.sp is not None:
            self.mod = "offboard"

    def hold_iste(self):
        self.mod, self.hold_merkez, self.hold_alt = "hold", (self.pos.x, self.pos.y), -self.pos.z
        self.hold_t = self.t

    def hold_dogrulandi(self, t0):
        return self.mod == "hold" and getattr(self, "hold_t", -1) >= t0

    def reposition(self, n, e, alt):
        self.komutlar.append(((self.pos.x, self.pos.y), (n, e), alt))
        self.mod, self.hold_merkez, self.hold_alt = "hold", (n, e), alt
        return 1

    def clock(self):
        return self.t

    # ── model ──
    def spin(self):
        self.t += DT
        V = 15.0
        if self.offboard_kayip_t is not None and self.t >= self.offboard_kayip_t and self.mod == "offboard":
            self.mod, self.hold_merkez = "hold", (self.pos.x, self.pos.y)       # failsafe benzeri
        if self.mod == "offboard":
            (pn, pe, pd), (vn, ve, _), iv = self.sp
            if self.yay_sapma and iv is not None and all(math.isfinite(a) for a in iv[:2]) and math.hypot(iv[0], iv[1]) > 1e-6:
                k = self.yay_sapma / math.hypot(iv[0], iv[1])       # ivme merkeze bakar → dışa = −ivme yönü
                pn, pe = pn - k * iv[0], pe - k * iv[1]
            yol = math.atan2(ve, vn)
            x = -(self.pos.x - pn) * math.sin(yol) + (self.pos.y - pe) * math.cos(yol)
            ist, alt_h = yol - math.atan(x / 40.0), -pd
        else:
            c = self.hold_merkez
            dn, de = self.pos.x - c[0], self.pos.y - c[1]
            dist = math.hypot(dn, de)
            ist = math.atan2(de, dn) + math.pi / 2 + math.atan(1.5 * (dist - 80.0) / 80.0)
            alt_h = self.hold_alt
        w = max(-V / 45.0, min(V / 45.0, 2.0 * math.remainder(ist - self.psi, 2 * math.pi)))
        self.maks_donus_hizi = max(self.maks_donus_hizi, abs(w))
        self.psi += w * DT
        self.pos.vx, self.pos.vy = V * math.cos(self.psi), V * math.sin(self.psi)
        self.pos.x += self.pos.vx * DT
        self.pos.y += self.pos.vy * DT
        self.pos.z -= max(-2.0, min(2.0, (alt_h + self.pos.z))) * DT
        self.iz.append((self.t, self.pos.x, self.pos.y, -self.pos.z, self.mod))
        if self.hedef_qr and self.mod == "offboard" and abs(w) < 0.02 and int(self.t / DT) % 2 == 0:
            # kamera modeli: kanatlar düzken, hedef gövde çerçevesinde |yanal| ≤ W/2 ve |ileri| ≤ 6 m ise 10 Hz tespit
            dn, de = self.hedef_qr[0] - self.pos.x, self.hedef_qr[1] - self.pos.y
            ileri = dn * math.cos(self.psi) + de * math.sin(self.psi)
            yanal = -dn * math.sin(self.psi) + de * math.cos(self.psi)
            if abs(yanal) <= self.W / 2 and abs(ileri) <= 6.0:
                self.tespitler.append({"x_kuzey": self.hedef_qr[0] + 1.0, "y_dogu": self.hedef_qr[1] - 0.8,
                                       "icerik": "HEDEF-01", "damga_sim": self.t, "kare_no": len(self.tespitler)})
        if self.her_adim:
            self.her_adim(self)


def arg(**kw):
    a = at.arguman().parse_args([])
    for k, v in kw.items():
        setattr(a, k, v)
    return a


def kos(plan, ucak, ayr=None, **kw):
    res, kayit = {}, []
    kod = at.ucus(ucak, plan, arg(**kw), ayr, spin=ucak.spin, saat=ucak.clock, res=res, kayit=kayit.append)
    return kod, res, kayit


# ══ 1. Geometri ilkelleri ═════════════════════════════════════════════════════════════════════════
rng = random.Random(7)
ok = True
for _ in range(400):
    S, psi = (rng.uniform(-300, 300), rng.uniform(-300, 300)), rng.uniform(-math.pi, math.pi)
    y, ek, R = rng.choice([-1, 1]) * rng.uniform(5, 320), rng.choice([0.0, 30.0]), 85.0
    il, tur = tp.u_donus(S, psi, y, R, ek)
    n, e, h = tp.ilkel_nokta(il[-1], il[-1]["uzunluk"])
    rr = (-math.sin(psi), math.cos(psi))
    hedef = (S[0] + y * rr[0], S[1] + y * rr[1])
    ok &= math.hypot(n - hedef[0], e - hedef[1]) < 1e-6 and abs(math.remainder(h - psi - math.pi, 2 * math.pi)) < 1e-9
    ok &= (tur == "stadyum") == (abs(y) >= 2 * R - 1e-9) and all(p["R"] >= R - 1e-9 for p in il if p["tur"] == "yay")
    for a, b in zip(il, il[1:]):
        n1, e1, h1 = tp.ilkel_nokta(a, a["uzunluk"])
        n2, e2, h2 = tp.ilkel_nokta(b, 0.0)
        ok &= math.hypot(n1 - n2, e1 - e2) < 1e-6 and abs(math.remainder(h1 - h2, 2 * math.pi)) < 1e-9
dogrula(ok, "u_donus: 400 rastgele dönüş — bitiş hedef hattın başında, ters yönde, sürekli; D ≥ 2R ⇔ stadyum; yay R ≥ 85")
ok = True
for _ in range(300):
    pr, _, _ = tp.yay((rng.uniform(-100, 100), rng.uniform(-100, 100)), rng.uniform(-3, 3), rng.choice([-1, 1]),
                      rng.uniform(0.3, 4.5), 85.0)
    il = rng.uniform(0, pr["uzunluk"])
    n, e, h = tp.ilkel_nokta(pr, il)
    il2, x = tp.ilkel_ilerleme(pr, n + 3 * (-math.sin(h)), e + 3 * math.cos(h), il)      # 3 m sağda
    ok &= abs(il2 - il) < 3.0 and abs(x - 3.0) < 1e-6
    (pn, pe, _), (vn, ve, _), (an, ae, _) = tp.ilkel_setpoint(pr, il, 15.0, 60.0)
    ok &= abs(math.hypot(an, ae) - 225 / 85) < 1e-9 and abs(vn * an + ve * ae) < 1e-9
    ok &= ((pr["merkez"][0] - pn) * an + (pr["merkez"][1] - pe) * ae) > 0                    # ivme merkeze bakar
dogrula(ok, "yay ilkeli: ilerleme/yanal sapma tutarlı; setpoint ivmesi merkezcil (V²/R), hıza dik")

# ══ 2. Plan (varsayılan: direk payı 40 m) ve seçenekler ═══════════════════════════════════════════
BAS = (-30.0, 290.0)
planlar = {hp: tp.planla(tp.Param(hat_payi=hp), BAS) for hp in (40.0, 20.0)}
for hp, pl in planlar.items():
    p, o = pl.p, pl.ozet()
    dogrula(pl.dogrula() == [], f"[pay {hp:.0f}] plan doğrulaması boş (süreklilik, direk, çıkış Hold'ları, yarıçap)")
    dogrula(sorted(pl.sira) == list(range(len(pl.hatlar))) and all(pl.yon(k) == -pl.yon(k + 1) for k in range(len(pl.sira) - 1)),
            f"[pay {hp:.0f}] {o['hat_sayisi']} hattın her biri bir kez, yön her hatta değişiyor")
    dogrula(all(min(q.pylon_dist(x) for x in tp.ornekle([pl.hat_ilkeli(k)])) >= hp - 1e-6 for k in range(len(pl.sira))),
            f"[pay {hp:.0f}] her hat (uzatmalar dahil) direklerden ≥ {hp:.0f} m (en küçük {o['hat_direk_min_m']})")
    dogrula(all(tp.yol_uygun(p, b["ilkeller"], p.donus_payi)[0] for b in pl.baglar) and o["donus_direk_min_m"] >= 50,
            f"[pay {hp:.0f}] her dönüş direklerden ≥ {p.donus_payi:.0f} m (uçlar hariç; en küçük {o['donus_direk_min_m']}), koridor dışı")
    dogrula(all((b["tur"] == "stadyum") == (b["D"] >= 2 * p.r_donus - 1e-6) for b in pl.baglar)
            and all(pr["R"] >= p.r_min for b in pl.baglar for pr in b["ilkeller"] if pr["tur"] == "yay"),
            f"[pay {hp:.0f}] geçişler: {o['stadyum']} tanesi D ≥ {2 * p.r_donus:.0f} m (stadyum), {o['ampul']} tanesi dış bağlantı (ampul); hiçbir yay < R_min")
    aralik = [b - a for a, b in zip(pl.hatlar, pl.hatlar[1:])]
    dogrula(all(d <= p.hat_araligi + 1e-6 or any(a < c < b for lo, hi, _ in tp.bloklu_bantlar(p) for c in [(lo + hi) / 2])
                for d, a, b in zip(aralik, pl.hatlar, pl.hatlar[1:])),
            f"[pay {hp:.0f}] komşu hat aralığı ≤ W; yalnız direk bantları boş")
    for k in range(len(pl.sira)):
        c = pl.cikis(k)
        ok = c and q.pylon_dist(c["M"]) - 80 >= 65 and q.pylon_dist(c["P"]) - 80 >= 65
    dogrula(all(pl.cikis(k) and min(q.pylon_dist(pl.cikis(k)[m]) for m in "PM") - 80 >= 65 for k in range(len(pl.sira))),
            f"[pay {hp:.0f}] her hat sonu için çıkış Hold çemberleri direklerden ≥ 65 m")
plan = planlar[40.0]
sey = tp.planla_seyrek(tp.Param(), BAS)
dogrula(sey is not None and sey.dogrula() == [] and sey.ozet()["ampul"] == 0 and sey.ozet()["geometrik_kapsama"] < 0.15,
        f"atlamasız seyrek karşılaştırma planı: {sey.ozet()['hat_sayisi']} hat, kapsama %{100 * sey.ozet()['geometrik_kapsama']:.0f}")
dogrula(tp.kitap_sirasi(8, 4) == [0, 4, 1, 5, 2, 6, 3, 7], "kitap_sirasi: 0, k, 1, k+1, …")

# ══ 3. Uçtan uca: tespit yok → tüm hatlar, çıkış Hold'u ═══════════════════════════════════════════
u = SahteUcak(-30.0, 210.0)
kod, res, kayit = kos(plan, u)
ob = [r for r in u.iz if r[4] == "offboard"]
dogrula(kod == 0 and res["sonuc"] == "bulunamadi" and len(res["ucuslar"]) == len(plan.sira)
        and [x["hat"] for x in res["ucuslar"]] == plan.sira, f"tespitsiz koşu: {len(plan.sira)} hat plan sırasıyla uçuldu, sonuç 'bulunamadi'")
dogrula(max(x["x_maks_m"] for x in res["ucuslar"]) < 3.0,
        f"kutu içinde hatta yanal sapma < 3 m (model; en büyük {max(x['x_maks_m'] for x in res['ucuslar'])} m)")
dmin_hat = min(x["direk_min_m"] for x in res["ucuslar"])
dmin_tum = min(q.pylon_dist((r[1], r[2])) for r in u.iz)
dogrula(dmin_hat >= 40 - 3 and dmin_tum >= 40 - 3, f"gerçekleşen iz direklerden ≥ 37 m (hatlarda {dmin_hat}, tüm uçuşta {dmin_tum:.1f})")
dogrula(not any(q.in_corridor(r[1], r[2]) for r in ob if abs(r[1]) > 150), "dönüşler kalkış koridoruna girmedi")
dogrula(u.maks_donus_hizi <= 15 / 45 + 1e-9 and all(abs(r[3] - 60) < 3 for r in ob[200:]), "irtifa 60 ± 3 m; dönüş hızı model sınırında")
dogrula(u.mod == "hold" and res["hold"] and res["cikis_hold"]["kabul"]
        and q.pylon_dist(u.hold_merkez) - 80 >= 65, f"bitiş: Hold ✔, çıkış merkezi {res['cikis_hold']['merkez']} direklerden uzak")
sure_model, sure_plan = res["tarama_sn"], plan.ozet()["sure_sn"]
dogrula(abs(sure_model - sure_plan - (plan.cikis(len(plan.sira) - 1)["L"] + 150) / 15) < 0.08 * sure_plan,
        f"tarama süresi plan ile uyumlu (model {sure_model:.0f} sn, plan {sure_plan} sn + giriş/çıkış)")
# kapsama: uçulan izden — kutu içi 5 m ızgara noktalarından, kanatlar düzken W/2 yanal içinde geçilenlerin oranı
kap = set()
for _, n, e, _, m in ob[::4]:
    if abs(n) <= 150:
        for k in range(int(math.floor((e - 8) / 5)) + 1, int(math.floor((e + 8) / 5)) + 1):
            if abs(k * 5) <= 150:
                kap.add((round(n / 5), k))
oran = len(kap) / (61 * 61)
dogrula(abs(oran - plan.ozet()["geometrik_kapsama"]) < 0.04, f"izden ölçülen kapsama %{100 * oran:.1f} ≈ plan %{100 * plan.ozet()['geometrik_kapsama']:.1f}")

# ══ 4. Tespit → tarama durur → çıkış Hold'u (zincire geçiş) ═══════════════════════════════════════
u = SahteUcak(-30.0, 210.0, hedef_qr=(-60.0, -60.0))
kod, res, kayit = kos(plan, u)
kaçıncı = [plan.hatlar[i] for i in plan.sira].index(min(plan.hatlar, key=lambda c: abs(c + 60))) + 1
dogrula(kod == 0 and res["sonuc"] == "tespit" and res["ucular_hat"] == kaçıncı,
        f"gerçek QR (−60, −60): {res['ucular_hat']}/{len(plan.sira)}. hatta tespit, tarama başından {res['tespit']['tarama_sn']} sn sonra")
u = SahteUcak(-30.0, 210.0, hedef_qr=(-60.0, -68.0))
kod, res, kayit = kos(plan, u)
kaçıncı = [plan.hatlar[i] for i in plan.sira].index(min(plan.hatlar, key=lambda c: abs(c + 68))) + 1
dogrula(kod == 0 and res["sonuc"] == "tespit" and res["ucular_hat"] == kaçıncı < len(plan.sira) and res["ucmayan_hat"],
        f"hedef (−60, −68): {res['ucular_hat']}. hatta tespit (tarama {res['tespit']['tarama_sn']} sn), sonraki hat AÇILMADI "
        f"(uçulmayan {len(res['ucmayan_hat'])} hat)")
dogrula(abs(res["tespit"]["x_kuzey"] + 59) < 1e-6 and abs(res["tespit"]["y_dogu"] + 68.8) < 1e-6 and res["tespit"]["icerik"] == "HEDEF-01" and res["dur_nedeni"] == "tespit",
        "tespit kaydı sonuçta (konum, içerik, hat, süre)")
son_ob = [r for r in u.iz if r[4] == "offboard"][-1]
c_hat = res["ucuslar"][-1]["c_m"]
dogrula(abs(son_ob[2] - c_hat) < 3 and abs(son_ob[1]) >= plan.p.T + 55 and u.mod == "hold" and res["cikis_hold"]["kabul"],
        f"tespitten sonra hat bitirildi, düz çıkış, Hold'a geçiş N={son_ob[1]:.0f} (kutu dışı), merkez {res['cikis_hold']['merkez']}")
t_tespit = u.tespitler[0]["damga_sim"]
dogrula(all(q.pylon_dist((r[1], r[2])) >= 37 for r in u.iz if r[0] >= t_tespit), "tespit sonrası iz direklerden ≥ 37 m")
dogrula(not at.tespit_gecerli({"x_kuzey": 0, "y_dogu": 0, "icerik": "BASKA"}, plan.p, "HEDEF-01")
        and not at.tespit_gecerli({"x_kuzey": 400, "y_dogu": 0, "icerik": "HEDEF-01"}, plan.p, "HEDEF-01")
        and at.tespit_gecerli({"x_kuzey": 0, "y_dogu": 0, "icerik": "X"}, plan.p, ""),
        "tespit süzgeci: yanlış içerik / kutu dışı konum sayılmaz")
u = SahteUcak(-30.0, 210.0, hedef_qr=(0.0, 0.0))          # K–G direk bandı: kapsama dışı
kod, res, _ = kos(plan, u)
dogrula(kod == 0 and res["sonuc"] == "bulunamadi" and not u.tespitler, "kapsama dışı hedef (0, 0; direk bandı): 'bulunamadi' — dürüst sonuç")
u = SahteUcak(-30.0, 210.0, hedef_qr=(100.0, plan.hatlar[plan.sira[-1]] + 5.0))
kod, res, _ = kos(plan, u)
dogrula(kod == 0 and res["sonuc"] == "tespit" and res["ucular_hat"] == len(plan.sira), "son hattaki hedef: son hatta tespit")

# ══ 5. Ayrım (ayrim.py) ve koridor ═══════════════════════════════════════════════════════════════
def uav1(ayr, u, merkez, alt, hareket="hold"):
    def f(_):
        if int(u.t / DT) % 4:
            return
        if hareket == "hold":
            a = u.t * 15 / 80
            ayr.guncelle(merkez[0] + 80 * math.cos(a), merkez[1] + 80 * math.sin(a), alt, -15 * math.sin(a), 15 * math.cos(a),
                         (u.pos.x, u.pos.y, -u.pos.z))
        elif hareket == "yerde":
            ayr.guncelle(15.0, -15.0, 0.0, 0.0, 0.0, (u.pos.x, u.pos.y, -u.pos.z))
        else:
            ayr.guncelle(merkez[0] + 10 * u.t, merkez[1], alt, 10.0, 0.0, (u.pos.x, u.pos.y, -u.pos.z))
    return f


def ayrimli(merkez, alt, hareket="hold", bas=(-30.0, 210.0), **kw):
    u = SahteUcak(bas[0], bas[1], **kw)
    ayr = ay.AyrimDenetimi(saat=u.clock)
    u.her_adim = uav1(ayr, u, merkez, alt, hareket)
    for _ in range(int(8 / DT)):
        u.spin()
    return u, ayr


u, ayr = ayrimli((45.0, 334.0), 119.0)
kod, res, _ = kos(plan, u, ayr)
dogrula(kod == 0 and len(res["ucuslar"]) == len(plan.sira) and not res["atlanan"],
        "uav1 kalkış Hold'unda (45, 334) @119 m: dikey ayrım yetiyor, hiçbir hat ertelenmedi")
u, ayr = ayrimli((0.0, 160.0), 65.0, bas=(-350.0, -150.0))
kod, res, _ = kos(plan, u, ayr)
bati = [c for c in plan.hatlar if c < 0]
dogrula(kod == 0 and res["sonuc"] == "kesildi" and sorted(x["c_m"] for x in res["ucuslar"]) == [round(c, 1) for c in bati]
        and len(res["ucmayan_hat"]) == len(plan.hatlar) - len(bati) and all("AYRIM" in v for v in res["atlanan"].values()),
        f"uav1 doğu hatlarının üstünde Hold'da (0, 160) @65 m: doğu hatları ertelendi, batı hatları ({len(bati)}) öne alınıp uçuldu, "
        f"sonra 'kesildi' (uçulmayan {res['ucmayan_hat']}), çıkış Hold'u")
u, ayr = ayrimli((0.0, 0.0), 62.0, "hareketli")
kod, res, _ = kos(plan, u, ayr)
dogrula(kod == EXIT and not u.komutlar and u.akis_sayisi == 0 and res["sonuc"] == "rota_reddedildi",
        "uav1 aynı irtifada hareketli (yeri belirsiz): tarama BAŞLAMADI, komut yok, kod 3")
u, ayr = ayrimli((0.0, 0.0), 0.0, "yerde")
kod, res, _ = kos(plan, u, ayr)
dogrula(all(x["c_m"] < 0 for x in res.get("ucuslar", [])) and res["sonuc"] in ("kesildi", "rota_reddedildi"),
        f"uav1 yerde (kalkmamış): koridoru kesen doğu hatları uçulmadı (sonuç '{res['sonuc']}')")

# ══ 6. Hata dalları ══════════════════════════════════════════════════════════════════════════════
u = SahteUcak(-30.0, 210.0, offboard_kayip_t=200.0)
kod, res, _ = kos(plan, u)
n_akis = u.akis_sayisi
for _ in range(100):
    u.spin()
dogrula(kod == 2 and res["sonuc"] == "abort" and u.akis_sayisi == n_akis, "OFFBOARD kaybı: kod 2, setpoint akışı kesildi")
u = SahteUcak(-30.0, 210.0, offboard_kabul=False)
kod, res, _ = kos(plan, u, align_timeout=400.0)
dogrula(kod == 1 and res["sonuc"] == "offboard_yok", "OFFBOARD reddi: 10 denemeden sonra kod 1, tarama yok")
u = SahteUcak(140.0, 100.0)                      # K ile D direkleri arasında, direğe yakın Hold: taşıma reddi beklenir
kod, res, _ = kos(plan, u, replan_wait=5.0)
dogrula(kod in (0, 3) and (kod == 0 or (res["sonuc"] == "rota_reddedildi" and u.akis_sayisi == 0)),
        f"zor başlangıç (140, 100): taşıma {'kabul' if kod == 0 else 'REDDEDİLDİ → kod 3, OFFBOARD yok'}; denetimsiz bacak yok")
dogrula(all(q.seg_clearance(a, b) >= 65 - 1e-6 for a, b, _ in u.komutlar if math.dist(a, b) > q.ARRIVE_R) or kod == 3,
        "taşıma bacakları direk + iz payı denetimli")

# ══ 7. Geniş kapsamlı seçenek (direk payı 20 m) uçtan uca ═════════════════════════════════════════
u = SahteUcak(-30.0, 210.0)
kod, res, _ = kos(planlar[20.0], u)
dogrula(kod == 0 and len(res["ucuslar"]) == len(planlar[20.0].sira)
        and min(q.pylon_dist((r[1], r[2])) for r in u.iz) >= 17.0,
        f"[pay 20] {len(res['ucuslar'])} hat uçuldu, iz direklerden ≥ 17 m ({min(q.pylon_dist((r[1], r[2])) for r in u.iz):.1f}), "
        f"{res['tarama_sn']:.0f} sn")

# ══ 8. Kameradan şerit, en kısa sıra, tam tarama, daire girişi (2026-11-20) ══════════════════════
KJ = "kalibrasyon/w_nadir_10_sim.json"
W5, d5 = at.serit_kameradan(arg(serit_kamera=KJ, alt=100.0, kenar_px=5.0), kayit=lambda m: None)
W15, _ = at.serit_kameradan(arg(serit_kamera=KJ, alt=100.0, kenar_px=15.0), kayit=lambda m: None)
_, d60 = at.serit_kameradan(arg(serit_kamera=KJ, alt=100.0, kenar_px=15.0, yan_ortusme=0.6), kayit=lambda m: None)
dogrula(abs(W5 - 72.0) < 0.5 and d5 == W5 and W15 < W5 and abs(d60 - 30.3) < 0.5,
        f"--serit-kamera: W {W5:.1f} m (kenar 5 px), {W15:.1f} m (15 px); %60 yan örtüşme → aralık {d60:.1f} m")
a_d = dict(serit_kamera=KJ, alt=100.0, kenar_px=15.0, daire=100.0, koridor_yok=True)
p_d = at.param_olustur(arg(uzatma=60.0, **a_d), kayit=lambda m: None)
pl_kisa = at.plan_kur(p_d, arg(uzatma=60.0, **a_d), None, kayit=lambda m: None)
pl_cim = at.plan_kur(p_d, arg(uzatma=60.0, sira="cim", **a_d), None, kayit=lambda m: None)
p_eski = at.param_olustur(arg(serit=70.0, hat_araligi=70.0, alt=100.0, daire=100.0, uzatma=100.0), kayit=lambda m: None)
pl_eski = at.plan_kur(p_eski, arg(serit=70.0, hat_araligi=70.0, alt=100.0, daire=100.0, sira="cim"), None, kayit=lambda m: None)
o_k, o_c, o_e = pl_kisa.ozet(), pl_cim.ozet(), pl_eski.ozet()
dogrula(not pl_kisa.dogrula() and o_k["toplam_m"] <= o_c["toplam_m"] < o_e["toplam_m"]
        and o_k["geometrik_kapsama"] >= o_e["geometrik_kapsama"],
        f"daire R 100: en kısa sıra {o_k['toplam_m']} m ≤ çim {o_c['toplam_m']} m < eski (W 70, uzatma 100) {o_e['toplam_m']} m; "
        f"kapsama %{100 * o_k['geometrik_kapsama']:.1f} ≥ %{100 * o_e['geometrik_kapsama']:.1f}")
yur = at.Yurutucu(pl_kisa, kayit=lambda m: None)
yur.baslat()
c0, g0 = pl_kisa.hatlar[pl_kisa.sira[0]], pl_kisa.g0
dis = p_d.nokta(-g0 * (tp.daire_kiris(p_d, c0) / 2 + 5.0), c0)
ic = p_d.nokta(-g0 * (tp.daire_kiris(p_d, c0) / 2 - 5.0), c0)
yur.adim(*dis)
once = yur.ucuslar[-1]["x_giris_m"]
yur.adim(*ic)
dogrula(once is None and yur.ucuslar[-1]["x_giris_m"] is not None,
        "daire modu: hat girişi (x_giris) daireye girişte ölçülür, kiriş dışında değil")
u = SahteUcak(-30.0, 210.0, hedef_qr=(-60.0, -68.0))          # bölüm 4: bu hedef taramayı son hattan önce keser
kod, res, kayit = kos(plan, u, tam_tarama=True)
dogrula(kod == 0 and res["tespit"] is not None and res["tespit"]["ucus_sirasi"] < len(plan.sira)
        and res["ucular_hat"] == len(plan.sira) and res["dur_nedeni"] == "tüm hatlar uçuldu",
        f"--tam-tarama: tespit {res['tespit']['ucus_sirasi']}. hatta kaydedildi, tarama {res['ucular_hat']}/{len(plan.sira)} hat sürdü")

# ══ 9. Uzak görev çemberi (2026-12-14, gorev-cember): enlem/boylam girişi, transit, üsse yönlü çıkış ══════════
import json
import os
import tempfile
import time

import gorev_alani as ga

REF = (47.397971, 8.546164)                       # PX4 SITL varsayılan ev (uav0 EKF referansı)
MERKEZ = (450.0, -300.0)                          # senaryo varsayılanı NED (+450, −300)
KAMI = (200.0, -950.0)                            # kamikaze üssü (uav0 NED)
# 9a) PX4 map_projection: gidiş-dönüş ve bapp bap_geo.geodesy ile birebirlik
en_buyuk = 0.0
for _ in range(500):
    n, e = rng.uniform(-3000, 3000), rng.uniform(-3000, 3000)
    la, lo = ga.ne_to_latlon(n, e, *REF)
    en_buyuk = max(en_buyuk, math.dist(ga.latlon_to_ne(la, lo, *REF), (n, e)))
dogrula(en_buyuk < 1e-6, f"map_projection gidiş-dönüş (±3 km, 500 nokta): en büyük hata {en_buyuk:.1e} m")
try:
    sys.path.insert(0, os.path.expanduser("~/bapp"))
    from bap_geo.geodesy import MapProjection
    mp = MapProjection(*REF)
    fark = 0.0
    for _ in range(300):
        n, e = rng.uniform(-3000, 3000), rng.uniform(-3000, 3000)
        la, lo = mp.reproject(n, e)
        la2, lo2 = ga.ne_to_latlon(n, e, *REF)
        fark = max(fark, math.dist(mp.project(la, lo), ga.latlon_to_ne(la, lo, *REF)),
                   math.dist(ga.latlon_to_ne(la2, lo2, *REF), ga.latlon_to_ne(la, lo, *REF)))
    dogrula(fark < 1e-6, f"bapp bap_geo.geodesy.MapProjection ile birebir (300 nokta, en büyük fark {fark:.1e} m)")
except ImportError as hata:
    dogrula(True, f"bapp geodesy içe aktarılamadı ({hata}) — karşılaştırma ATLANDI")
LAT, LON = ga.ne_to_latlon(*MERKEZ, *REF)


# 9b) Senaryo: yalnız "gorev" okunur; "gercek" eksik/bozuk/zehirli olsa da çalışır ve plana hiçbir yoldan girmez
def senaryo_yaz(td, ad, metin):
    yol = os.path.join(td, ad)
    with open(yol, "w") as f:
        f.write(metin)
    return yol


GOREV = {"lat": LAT, "lon": LON, "yaricap_m": 100.0, "merkez_ned": list(MERKEZ)}
ZEHIR = 987654.321                                 # "gercek" bölümüne konan işaret değeri
td = tempfile.mkdtemp(prefix="gorev_cember_test_")
s_tam = senaryo_yaz(td, "tam.json", json.dumps({"gorev": GOREV, "gercek": {"marker_ned": [ZEHIR, -ZEHIR], "lat": ZEHIR}}))
s_yok = senaryo_yaz(td, "yok.json", json.dumps({"gorev": GOREV}))
s_baska = senaryo_yaz(td, "baska.json", json.dumps({"gercek": {"marker_ned": [10.0, 10.0]}, "gorev": GOREV}))
s_bozuk = senaryo_yaz(td, "bozuk.json", '{"gercek": {"marker_ned": [1, 2,, ZEHIR}, "gorev": ' + json.dumps(GOREV) + "}")
s_tip = senaryo_yaz(td, "tip.json", json.dumps({"gorev": GOREV, "gercek": "bu bir nesne değil"}))
s_gorevsiz = senaryo_yaz(td, "gorevsiz.json", json.dumps({"gercek": {"marker_ned": [0, 0]}}))
s_kotu = senaryo_yaz(td, "kotu.json", json.dumps({"gorev": dict(GOREV, lat="yok")}))
okunan = {a: ga.senaryo_gorev_oku(y) for a, y in (("tam", s_tam), ("yok", s_yok), ("baska", s_baska), ("bozuk", s_bozuk),
                                                   ("tip", s_tip))}
dogrula(all(set(g) <= set(ga.GOREV_ALANLARI) and abs(g["lat"] - LAT) < 1e-12 and g["yaricap_m"] == 100.0
            for g in okunan.values()),
        "senaryo: yalnız gorev alanları döner — gercek tam / yok / farklı / sözdizimi BOZUK / yanlış tipte iken aynı sonuç")
hatalar = 0
for y in (s_gorevsiz, s_kotu):
    try:
        ga.senaryo_gorev_oku(y)
    except ga.SenaryoHatasi:
        hatalar += 1
dogrula(hatalar == 2, "senaryo: gorev bölümü yok / lat geçersiz → SenaryoHatasi (sessizce varsayılana düşmez)")


def kuru_plan(senaryo=None, ref=REF, bas=(60.0, 280.0), **kw):
    a = arg(serit_kamera=KJ, alt=100.0, kenar_px=15.0, uzatma=60.0, senaryo=senaryo, **kw)
    lat, lon, gorev = at.gorev_oku(a, kayit=lambda m: None)
    merkez, kaynak = at.gorev_merkezi(a, lat, lon, gorev, ref, kayit=lambda m: None)
    p_ = at.param_olustur(a, kayit=lambda m: None, merkez=merkez, transit_maliyet=True if lat is not None else None)
    return a, p_, at.plan_kur(p_, a, bas, kayit=lambda m: None), kaynak


planlar_s = {ad: kuru_plan(y) for ad, y in (("tam", s_tam), ("yok", s_yok), ("bozuk", s_bozuk), ("baska", s_baska))}
imza = {ad: (pl.p.merkez, pl.sira, pl.g0, pl.p.psi0, pl.hatlar, a.daire) for ad, (a, _, pl, _) in planlar_s.items()}
dogrula(len({repr(v) for v in imza.values()}) == 1,
        "senaryo: 'gercek' bölümü değişse/bozulsa/silinse de plan (merkez, yön, sıra, hatlar) BİREBİR aynı")
a_t, p_t, pl_t, kaynak_t = planlar_s["tam"]
dogrula(str(ZEHIR) not in repr(vars(a_t)) + repr(p_t) + repr(pl_t.ozet()) + repr(pl_t.ilkeller())
        and "987654" not in repr(vars(a_t)) + repr(p_t),
        "senaryo: 'gercek' işaret değeri argümanlara / parametrelere / plana sızmadı")
dogrula(math.dist(p_t.merkez, MERKEZ) < 0.01 and a_t.daire == 100.0 and "EKF" in kaynak_t,
        f"enlem/boylam → NED uçağın referansıyla: ({p_t.merkez[0]:.3f}, {p_t.merkez[1]:.3f}), R {a_t.daire:g} (senaryodan)")
g_yanlis = senaryo_yaz(td, "ned_yanlis.json", json.dumps({"gorev": dict(GOREV, merkez_ned=[0.0, 0.0])}))
_, p_y, _, _ = kuru_plan(g_yanlis)
_, p_k, _, kaynak_k = kuru_plan(g_yanlis, ref=None)
dogrula(math.dist(p_y.merkez, MERKEZ) < 0.01 and p_k.merkez == (0.0, 0.0) and "kuru" in kaynak_k,
        "merkez_ned yalnız referans YOKKEN (kuru) kullanılır; referans varken enlem/boylam esas (merkez_ned yok sayılır)")
_, p_l, _, _ = kuru_plan(None, merkez_lat=LAT, merkez_lon=LON, daire=100.0)
dogrula(math.dist(p_l.merkez, MERKEZ) < 0.01 and p_l.transit_maliyet, "--merkez-lat/--merkez-lon girişi; transit maliyeti açık")
try:
    kuru_plan(None, merkez_lat=LAT, merkez_lon=LON, daire=100.0, merkez_n=5.0)
    catisma = False
except SystemExit:
    catisma = True
dogrula(catisma, "--merkez-n/e ile --merkez-lat/lon birlikte → hata")
src = "".join(open(os.path.join(os.path.dirname(os.path.abspath(at.__file__)), f), encoding="utf-8").read()
              for f in ("alan_tarama.py", "tarama_plan.py", "kesif_inis.py", "gorev_alani.py"))
dogrula(not any(k in src for k in ('["gercek"]', "['gercek']", 'get("gercek"', "get('gercek'", ".sdf", "gz_gercek_poz",
                                    "gercek_poz.csv", "aruco_hedef")),
        "kaynak denetimi: keşif modülleri 'gercek' bölümüne / dünya dosyasına / gz gerçek pozuna erişmiyor")

# 9c) Uzak plan: alan sınırı merkezle taşınır, transit engel denetimli, hatlar koridoru kesmiyor
pl_u = pl_t
o_u = pl_u.ozet()
ty = pl_u.transit((60.0, 280.0))
dogrula(not pl_u.dogrula() and o_u["geometrik_kapsama"] >= 0.98 and o_u["hat_direk_min_m"] >= 200
        and o_u["donus_direk_min_m"] >= p_t.donus_payi,
        f"uzak çember (450, −300) R 100: {o_u['hat_sayisi']} hat, kapsama %{100 * o_u['geometrik_kapsama']:.1f}, toplam "
        f"{o_u['toplam_m']} m ≈ {o_u['sure_sn']} sn; direk: hat ≥ {o_u['hat_direk_min_m']}, dönüş ≥ {o_u['donus_direk_min_m']} m")
dogrula(ty is not None and ty["direk_m"] >= 65 and all(q.leg_ok(a, b, 65.0) for a, b in zip(ty["noktalar"], ty["noktalar"][1:])),
        f"transit (60, 280) → H {ty['noktalar'][-1][0]:.0f}, {ty['noktalar'][-1][1]:.0f}: {ty['uzunluk']:.0f} m, "
        f"{ty['ara_nokta']} ara nokta, direğe ≥ {ty['direk_m']:.0f} m (≥ 40 + iz payı 25), koridor dışı")
dogrula(not any(tp.hat_uygun(p_t, c)[2] for c in pl_u.hatlar),
        "uzak çemberde hiçbir hat kalkış koridorunu kesmiyor → --koridor-yok bu senaryoda etkisiz (gereksiz)")
p_eskisinir = tp.Param(**{**vars(p_t), "merkez": (0.0, 0.0)})
dogrula(not any(tp.alan_siniri_disinda(p_eskisinir, x) for x in [(0, 0), (520, -520), (-520, 520)])
        and tp.alan_siniri_disinda(p_eskisinir, (600, 0)) and not tp.alan_siniri_disinda(p_t, (900, -300)),
        "alan sınırı: orijin merkezde eski ±520 kutu; uzak merkezde kutu çemberle taşınır")
p_x = tp.Param(**{**vars(p_t), "transit_maliyet": False})
pl_x, _ = tp.planla_yon_sec(p_x, range(0, 180, 15), (60.0, 280.0))
t_u, t_x = pl_u.transit((60, 280))["uzunluk"] + o_u["toplam_m"], pl_x.transit((60, 280))["uzunluk"] + pl_x.ozet()["toplam_m"]
dogrula(t_u <= t_x + 1e-6, f"transit maliyetli yön seçimi: taşıma + tarama {t_u:.0f} m ≤ maliyetsiz {t_x:.0f} m "
        f"(yön {pl_u.p.psi0:.0f}° / {pl_x.p.psi0:.0f}°)")
bas_ok = 0
for aci in range(0, 360, 30):
    b = (300 * math.cos(math.radians(aci)), 300 * math.sin(math.radians(aci)))
    if tp.pylon_dist(b) < 145:
        continue
    _, _, pl_b, _ = kuru_plan(s_tam, bas=b)
    tyb = pl_b.transit(b) if pl_b else None
    bas_ok += bool(pl_b and not pl_b.dogrula() and tyb and tyb["direk_m"] >= 65)
dogrula(bas_ok == 12, f"orijin çevresinde 12 farklı Hold başlangıcından (r 300 m) plan + engel denetimli transit var ({bas_ok}/12)")

# 9d) Üsse yönlü çıkış: her hat × yön × marker konumunda yol var, engel/ayrılma/kamikaze koşulları
uc = at.us_cikis_ayari(arg(kamikaze_us=list(KAMI)), p_t)
dogrula(uc is not None and uc["us"] == (0.0, 0.0) and at.us_cikis_ayari(arg(), plan.p) is None
        and at.us_cikis_ayari(arg(cikis="hat"), p_t) is None,
        "--cikis auto: uzak çemberde 'us', orijin merkezli eski planda 'hat' (eski davranış)")
istat, sureler = [], []
for k in range(len(pl_u.sira)):
    c_, g = pl_u.hatlar[pl_u.sira[k]], pl_u.yon(k)
    d_ = p_t.d(g)
    for t_ in (-90.0, -45.0, 0.0, 45.0, 90.0):
        for dc in (-30.0, 0.0, 30.0):
            T = p_t.nokta(g * t_, c_ + dc)
            if math.dist(T, p_t.merkez) > p_t.daire:
                continue
            S = (T[0] + 60 * d_[0], T[1] + 60 * d_[1])
            t0 = time.perf_counter()
            cc = tp.us_cikisi(p_t, S, math.atan2(d_[1], d_[0]), T, (0.0, 0.0), 250.0, KAMI, 150.0)
            sureler.append(time.perf_counter() - t0)
            istat.append((k, t_, dc, T, cc))
yok = [x for x in istat if x[4] is None]
dogrula(not yok, f"üsse çıkış: {len(istat)} durumun (hat × yön × marker konumu) hepsinde uygun yol var")
il_ok = True
for _, _, _, T, cc in istat:
    il = cc["ilkeller"]
    for a1, b1 in zip(il, il[1:]):
        n1, e1, h1 = tp.ilkel_nokta(a1, a1["uzunluk"])
        n2, e2, h2 = tp.ilkel_nokta(b1, 0.0)
        il_ok &= math.hypot(n1 - n2, e1 - e2) < 1e-6 and abs(math.remainder(h1 - h2, 2 * math.pi)) < 1e-6
    il_ok &= math.dist(tp.ilkel_nokta(il[-1], il[-1]["uzunluk"])[:2], cc["P"]) < 1e-6
    il_ok &= all(pr["R"] >= p_t.r_min for pr in il if pr["tur"] == "yay")
    il_ok &= tp.yol_uygun(p_t, il, p_t.donus_payi)[0] and min(tp.pylon_dist(cc["P"]), tp.pylon_dist(cc["M"])) - 80 >= 65
dogrula(il_ok, "üsse çıkış yolları sürekli (konum + yön), P'de biter, yay R ≥ 80, direk/koridor/alan denetimli, Hold çemberleri ≥ 65 m")
ayr = [cc["ayrilma_yolu_m"] + 60.0 for *_, cc in istat]
dogrula(all(math.dist(cc["M"], T) - 80 >= 250 and math.dist(cc["P"], T) >= 250 for *_, T, cc in istat)
        and max(ayr) / 15.0 <= 60.0,
        f"ayrılma: Hold çemberleri marker kestiriminden ≥ 250 m; tespitten (marker'ı 60 m geçiş dahil) 250 m'ye yol "
        f"medyan {sorted(ayr)[len(ayr) // 2]:.0f} m, en çok {max(ayr):.0f} m ≈ {max(ayr) / 15:.0f} sn (≤ 60 sn)")
kmin = min(cc["kamikaze_min_m"] for *_, cc in istat)
dogrula(all(cc["kamikaze_ok"] and cc["geri_donmez"] for *_, cc in istat),
        f"kamikaze üs (200, −950) → marker hattına: 250 m ötesindeki yol ve Hold'lar ≥ 150 m (en küçük {kmin:.0f} m); "
        f"ayrıldıktan sonra marker'a geri yaklaşma yok")
dogrula(max(sureler) < 0.2, f"üsse çıkış planlama süresi en çok {1000 * max(sureler):.0f} ms (< 200 ms; OFFBOARD akışı kesilmez)")


# 9e) Uçtan uca (sahte uçak): transit → tarama → tespit → üsse çıkış → Hold; olay dosyası
def uzak_kos(hedef, bas=(60.0, 280.0), kamikaze=KAMI, **kw):
    u_ = SahteUcak(bas[0], bas[1], alt=100.0, hedef_qr=hedef, W=pl_u.p.W)
    olay = os.path.join(td, f"olay_{hedef[0]:.0f}_{hedef[1]:.0f}.jsonl")
    res_, kayit_ = {}, []
    a = arg(serit_kamera=KJ, alt=100.0, kenar_px=15.0, uzatma=60.0, olay_dosya=olay,
            kamikaze_us=None if kamikaze is None else list(kamikaze), **kw)
    kod_ = at.ucus(u_, pl_u, a, None, spin=u_.spin, saat=u_.clock, res=res_, kayit=kayit_.append)
    olaylar = [json.loads(x) for x in open(olay)] if os.path.exists(olay) else []
    return kod_, res_, u_, olaylar, kayit_


sonuclar = []
for hedef in ((450.0, -300.0), (500.0, -260.0), (400.0, -350.0), (470.0, -230.0), (380.0, -280.0)):
    kod, res, u, olaylar, kayit = uzak_kos(hedef)
    T = (res["tespit"]["x_kuzey"], res["tespit"]["y_dogu"]) if res.get("tespit") else None
    t_tes = u.tespitler[0]["damga_sim"] if u.tespitler else None
    sonra = [r for r in u.iz if t_tes is not None and r[0] >= t_tes]
    t250 = next((r[0] - t_tes for r in sonra if math.dist((r[1], r[2]), T) >= 250), None)
    k_min = min((ga.parca_uzakligi((r[1], r[2]), KAMI, T) for r in sonra if math.dist((r[1], r[2]), T) >= 250), default=None)
    geri = min((math.dist((r[1], r[2]), T) for r in sonra if t250 is not None and r[0] - t_tes >= t250), default=None)
    sonuclar.append((hedef, kod, res, u, olaylar, t250, k_min, geri, sonra))
dogrula(all(kod == 0 and res["sonuc"] == "tespit" and res["cikis"]["mod"] == "us" and res["hold"]
            and res["cikis_hold"]["merkez"] == [round(x) for x in res["cikis"]["M"]] for _, kod, res, *_ in sonuclar),
        f"uçtan uca {len(sonuclar)} marker konumu: tespit → üsse yönlü çıkış → Hold ✔, çıkış Hold merkezi sonuçta (kesif_inis okur)")
dogrula(all(t250 is not None and t250 <= 60.0 for *_, t250, _, _, _ in sonuclar),
        "tespitten sonra marker kestiriminden ≥ 250 m: " + ", ".join(f"{s[5]:.0f}" for s in sonuclar) + " sn (≤ 60)")
dogrula(all(k is not None and k >= 150.0 and g >= 240.0 for *_, k, g, _ in sonuclar),
        "250 m ötesinde iz kamikaze üs→marker hattına ≥ 150 m (en küçük "
        + f"{min(s[6] for s in sonuclar):.0f} m), marker'a geri dönüş yok (en küçük {min(s[7] for s in sonuclar):.0f} m)")
dogrula(all(min(q.pylon_dist((r[1], r[2])) for r in s[8]) >= 37.0 for s in sonuclar)
        and all(min(q.pylon_dist((r[1], r[2])) for r in s[3].iz) >= 37.0 for s in sonuclar),
        "tüm uçuş (transit + tarama + çıkış) izi direklerden ≥ 37 m (model)")
dogrula(all([o["faz"] for o in olaylar] == ["kesif_cikis", "kesif_cember_disi"]
            and res["cember_disi"]["tespitten_sn"] <= 60.0 and res["cember_disi"]["marker_uzaklik_m"] >= 250
            for _, _, res, _, olaylar, *_ in sonuclar),
        "olay dosyası: kesif_cikis → kesif_cember_disi (kaynak alan_tarama); sonuçta cember_disi.tespitten_sn ≤ 60")
kod, res, u, olaylar, kayit = uzak_kos((450.0, -300.0), cikis="hat")
dogrula(kod == 0 and res["sonuc"] == "tespit" and res["cikis"] is None and res["cikis_modu"] == "hat",
        "--cikis hat: uzak çemberde de eski çıkış (tespit edilen hat bitirilir) çalışıyor")
kod, res, u, olaylar, kayit = uzak_kos((450.0, -300.0), kamikaze=None, koridor_yok=True)
dogrula(kod == 0 and res["cikis"]["mod"] == "us" and res["cikis"]["kamikaze_min_m"] is None,
        "kamikaze üssü verilmeden (yalnız ayrılma koşulu) ve --koridor-yok ile üsse çıkış çalışıyor")

# 9f) senaryo.py varsayılan çemberi (360, −360) + gorev.ned_referansi (kuru plan referansı)
LAT2, LON2 = ga.ne_to_latlon(360.0, -360.0, *REF)
s_360 = senaryo_yaz(td, "s360.json", json.dumps({"gorev": {"lat": LAT2, "lon": LON2, "yaricap_m": 100.0,
                                                           "merkez_ned": [0.0, 0.0],           # bilerek yanlış: kullanılmamalı
                                                           "ned_referansi": {"lat": REF[0], "lon": REF[1]}},
                                                 "gercek": {"ned": [ZEHIR, ZEHIR]}}))
a2, p2, pl2, kaynak2 = kuru_plan(s_360, ref=None)
dogrula(math.dist(p2.merkez, (360.0, -360.0)) < 0.01 and "ned_referansi" in kaynak2 and pl2 is not None and not pl2.dogrula()
        and pl2.transit((60.0, 280.0)) is not None and pl2.transit((60.0, 280.0))["direk_m"] >= 65,
        f"(360, −360): kuru planda referans senaryodaki ned_referansi'ndan (merkez_ned kullanılmadı); plan + transit "
        f"{pl2.transit((60.0, 280.0))['uzunluk']:.0f} m uygun, toplam {pl2.ozet()['toplam_m']} m")
say, kotu = 0, []
for k in range(len(pl2.sira)):
    c_, g = pl2.hatlar[pl2.sira[k]], pl2.yon(k)
    d_ = p2.d(g)
    for t_ in (-90.0, -45.0, 0.0, 45.0, 90.0):
        for dc in (-30.0, 0.0, 30.0):
            T = p2.nokta(g * t_, c_ + dc)
            if math.dist(T, p2.merkez) > p2.daire:
                continue
            say += 1
            cc = tp.us_cikisi(p2, (T[0] + 60 * d_[0], T[1] + 60 * d_[1]), math.atan2(d_[1], d_[0]), T, (0.0, 0.0), 250.0,
                              KAMI, 150.0)
            if cc is None or not (cc["kamikaze_ok"] and cc["geri_donmez"] and (cc["ayrilma_yolu_m"] + 60) / 15 <= 60):
                kotu.append((k, t_, dc))
dogrula(not kotu, f"(360, −360): {say} durumun hepsinde üsse çıkış ≤ 60 sn'de 250 m, kamikaze hattına ≥ 150 m ({kotu})")
pl_u_yedek = pl_u
pl_u = pl2
ss = []
for hedef in ((391.5, -316.1), (300.0, -400.0), (420.0, -330.0)):
    kod, res, u, olaylar, kayit = uzak_kos(hedef)
    T = (res["tespit"]["x_kuzey"], res["tespit"]["y_dogu"])
    t_tes = u.tespitler[0]["damga_sim"]
    t250 = next((r[0] - t_tes for r in u.iz if r[0] >= t_tes and math.dist((r[1], r[2]), T) >= 250), None)
    ss.append((kod == 0 and res["sonuc"] == "tespit" and res["cikis"]["mod"] == "us" and t250 is not None and t250 <= 60
               and min(q.pylon_dist((r[1], r[2])) for r in u.iz) >= 37.0, t250))
pl_u = pl_u_yedek
dogrula(all(x[0] for x in ss), "(360, −360) uçtan uca 3 marker: tespit → üsse çıkış → Hold; 250 m'ye "
        + ", ".join(f"{x[1]:.0f}" for x in ss) + " sn; iz direklerden ≥ 37 m")


# ══ 10. Eğri iz payı ve taşıma süpürmesi (2026-12-16, iyilestirme-gercekci) ══════════════════════════════════════
# Olay: test/gorev_tam_rapor_2026-12-15/t1 — 2. dönüşün (ampul) büyük yayında iz K direğine merkezden 41,4 m (yüzeyden
# 39,2 m; direk yarıçapı 2,2) indi, plan "dönüş ≥ 55,4 m" demişti (pay 55 = 40 + 15). SITL'de R 85 yaylarda kalıcı
# dışa sapma +14,4 m. Ayrıca donus_payi 65 denemesinde başka yön seçildi ve taşımada (Hold'dan bacağa dönüş + hedef
# Hold'a teğet giriş) iz D'ye 26,8 m indi: düz bacak denetimi (81 m) giriş eğrisini görmüyordu.
import senaryo

DIREK_R = max(r for ad, *_, r in senaryo.engeller() if ad.startswith("direk"))
dogrula(all(math.dist(q.PYLONS[ad[-1]], (n, e)) < 0.1 for ad, n, e, _, _ in senaryo.engeller() if ad.startswith("direk")),
        f"senaryo.engeller() direkleri qr_pass.PYLONS ile aynı yerde (yarıçap {DIREK_R} m → yüzey = merkez − {DIREK_R})")


def yuzey_min(iz):
    """İz – direk YÜZEYİ en küçük yatay uzaklık [m] (merkez − DIREK_R)."""
    return min(q.pylon_dist((r[1], r[2])) for r in iz) - DIREK_R


# 10a) Süpürme modeli ↔ kinematik model: Hold'dan rota kapısında verilen DO_REPOSITION izi süpürme bölgesinde kalır
rng_s = random.Random(3)
disari = []
for _ in range(60):
    Hs = (rng_s.uniform(-400, 400), rng_s.uniform(-400, 400))
    a0 = rng_s.uniform(-math.pi, math.pi)
    u = SahteUcak(Hs[0] + 80 * math.cos(a0), Hs[1] + 80 * math.sin(a0))
    u.hold_merkez, u.psi = Hs, a0 + math.pi / 2
    for _ in range(int(rng_s.uniform(5, 40) / DT)):
        u.spin()
    D_, b_ = rng_s.uniform(250, 700), rng_s.uniform(-math.pi, math.pi)
    Hh = (u.pos.x + D_ * math.cos(b_), u.pos.y + D_ * math.sin(b_))
    for _ in range(int(60 / DT)):
        ce = q.course_error(u.pos, Hh)
        if ce is not None and abs(ce) <= q.COURSE_GATE:
            break
        u.spin()
    cz, pg = q.transit_sweep((u.pos.x, u.pos.y), Hh, math.atan2(u.pos.vy, u.pos.vx))
    u.reposition(Hh[0], Hh[1], 100.0)
    en = 0.0
    for k in range(int((D_ / 15 + 40) / DT)):
        u.spin()
        P = (u.pos.x, u.pos.y)
        if math.dist(P, Hh) <= q.LOITER_R + q.TRACK_MARGIN:      # Hold çemberi bandı (ayrıca ≥ 40 + 25 denetli)
            break
        if k % 4 or any(q._icinde(P, poly) for poly in pg):
            continue
        en = max(en, min([min(q._nokta_parca(P, x, y) for x, y in zip(poly, poly[1:] + poly[:1])) for poly in pg]
                         + [min(math.dist(P, x) for x in pts) for pts in cz]))
    disari.append(en)
dogrula(max(disari) < q.CURVE_MARGIN,
        f"süpürme modeli: 60 rastgele Hold → DO_REPOSITION (rota kapısında) izinde bölge dışına en çok {max(disari):.1f} m "
        f"(< eğri payı {q.CURVE_MARGIN:.0f} m; medyan {sorted(disari)[30]:.1f})")

# 10b) Kırılan durumun taşıma bacağı: düz bacak 81 m (≥ 65 geçer) ama giriş süpürmesi D'ye yakın → artık yakalanıyor
A_, W_ = (-39.6, 284.8), (216.5, 125.0)
dogrula(q.leg_ok(A_, W_, 65.0) and q.seg_clearance(A_, W_) > 80 and q.sweep_clearance(A_, W_) < 40.0 + q.CURVE_MARGIN
        and not q.sweep_ok(A_, W_, 40.0 + q.CURVE_MARGIN),
        f"(−40, 285) → ara nokta (217, 125): düz bacak direğe {q.seg_clearance(A_, W_):.0f} m (eski denetim geçer), Hold'a "
        f"giriş süpürmesi {q.sweep_clearance(A_, W_):.0f} m < {40 + q.CURVE_MARGIN:.0f} → bacak reddedilir")


# 10c) t1 olayı yeniden üretimi: eski pay 55, t1 başlangıcı (28, 309), çember (360, −360) R 100, yaylarda dışa sapma
def t1_kos(donus_payi, yay_sapma, bas=(28.0, 309.0), hedef=(380.0, -388.5)):
    """t1 komut satırı (--alt 100 --serit-kamera … --kenar-px 15 --daire 100 --uzatma 60 --kamikaze-us 200 −950), t1
    başlangıç konumu ve gerçek marker; donus_payi None = yeni varsayılan."""
    kw = {} if donus_payi is None else {"donus_payi": donus_payi}
    a = arg(serit_kamera=KJ, alt=100.0, kenar_px=15.0, uzatma=60.0, daire=100.0, kamikaze_us=list(KAMI), **kw)
    p_ = at.param_olustur(a, kayit=lambda m: None, merkez=(360.0, -360.0), transit_maliyet=True)
    pl_ = at.plan_kur(p_, a, bas, kayit=lambda m: None)
    u_ = SahteUcak(bas[0], bas[1], alt=100.0, hedef_qr=hedef, W=pl_.p.W, yay_sapma=yay_sapma)
    res_ = {}
    kod_ = at.ucus(u_, pl_, a, None, spin=u_.spin, saat=u_.clock, res=res_, kayit=lambda m: None)
    ob_ = [r for r in u_.iz if r[4] == "offboard"]
    return pl_, kod_, res_, u_, ob_


pl55, kod, res, u, ob = t1_kos(55.0, 14.4)
dogrula(pl55.p.psi0 == 120.0 and round(pl55.ozet()["donus_direk_min_m"], 1) == 55.4 and kod == 0 and yuzey_min(ob) < 40.0,
        f"t1 yeniden üretildi (pay 55, yön {pl55.p.psi0:.0f}°, plan dönüş ≥ {pl55.ozet()['donus_direk_min_m']} m; yaylarda "
        f"dışa +14,4 m): Offboard izi direk yüzeyine {yuzey_min(ob):.1f} m (< 40; SITL 39,2)")
# 10d) Yeni varsayılan (pay 40 + 20): aynı senaryo, ölçülen en büyük sapma 15,5 m ve tam pay 20 m
pl60, kod, res, u, ob = t1_kos(None, 15.5)
_, kod20, _, u20, _ = t1_kos(None, 20.0)
dogrula(pl60.p.donus_payi == 40.0 + q.CURVE_MARGIN and not pl60.dogrula() and kod == 0 and kod20 == 0
        and yuzey_min(u.iz) >= 40.0 and min(q.pylon_dist((r[1], r[2])) for r in u20.iz) >= 40.0,
        f"yeni pay {pl60.p.donus_payi:.0f} (yön {pl60.p.psi0:.0f}°, plan dönüş ≥ {pl60.ozet()['donus_direk_min_m']} m): "
        f"sapma 15,5 m'de tüm iz direk yüzeyine {yuzey_min(u.iz):.1f} m; sapma 20 m'de merkeze "
        f"{min(q.pylon_dist((r[1], r[2])) for r in u20.iz):.1f} m (≥ 40)")

# 10e) İstenen kinematik denetim: başlangıç (0, 300) / (60, 280) × 3 marker, sapmasız ve 15,5 m sapmalı
pl_u_yedek = pl_u
satir, hepsi = [], True
for bas in ((0.0, 300.0), (60.0, 280.0)):
    _, _, pl_u, _ = kuru_plan(s_360, ref=None, bas=bas)
    for hedef in ((391.5, -316.1), (300.0, -400.0), (420.0, -330.0)):
        for sap in (0.0, 15.5):
            u = SahteUcak(bas[0], bas[1], alt=100.0, hedef_qr=hedef, W=pl_u.p.W, yay_sapma=sap)
            res = {}
            kod = at.ucus(u, pl_u, arg(serit_kamera=KJ, alt=100.0, kenar_px=15.0, uzatma=60.0, kamikaze_us=list(KAMI)),
                          None, spin=u.spin, saat=u.clock, res=res, kayit=lambda m: None)
            ym = yuzey_min(u.iz)
            hepsi &= kod == 0 and res["sonuc"] == "tespit" and ym >= 40.0
            satir.append(ym)
pl_u = pl_u_yedek
dogrula(hepsi, f"(360, −360) uçtan uca, başlangıç (0, 300) / (60, 280) × 3 marker × sapma 0 / 15,5 m: tespit → Hold, tüm iz "
        f"(taşıma + tarama + çıkış) direk yüzeyine ≥ 40 m (en küçük {min(satir):.1f} m)")

# 10f) Kullanıcının denediği pay 65: plan yönü değişse de taşıma süpürmesi denetimi izi D'den uzak tutuyor
_, _, pl65, _ = kuru_plan(s_360, ref=None, bas=(60.0, 280.0), donus_payi=65.0)
pl_u = pl65
kod, res, u, olaylar, kayit = uzak_kos((391.5, -316.1))
pl_u = pl_u_yedek
dogrula(kod == 0 and res["sonuc"] == "tespit" and yuzey_min(u.iz) >= 40.0
        and all(b.get("supurme_m", 99) >= 40.0 + q.CURVE_MARGIN - 1e-6 for b in res["tasima"]["bacaklar"]),
        f"pay 65 (yön {pl65.p.psi0:.0f}°), başlangıç (60, 280): taşıma bacakları süpürme ≥ {40 + q.CURVE_MARGIN:.0f} m "
        f"({[b.get('supurme_m') for b in res['tasima']['bacaklar']]}), iz direk yüzeyine {yuzey_min(u.iz):.1f} m (eskiden 26,8)")

print(f"\n{n_assert} doğrulama geçti")
