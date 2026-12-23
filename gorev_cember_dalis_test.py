#!/usr/bin/env python3
"""
gorev_cember_dalis_test.py — Uzak arama çemberi + LoRa anında kalkışlı dalış İHA algoritması ve 19 aşamalı görev
çizelgesi kuru testleri (simülasyon başlatmaz).

Sınananlar:
  1. Öngörülü irtifa koruması (durma_karari alcalma_hizi): nominal çökmede 3B 20 m durma, aşırı çökme hızında erken pull-up.
  2. Canlı 4B trafik kapısı (canli_trafik_acik): yatay/dikey ayrım ve ileri hız izdüşümü denetimi.
  3. Dinamik LoRa hedef güncellemesi (hedef_guncelle_uygun): kilitten önce güvenli güncelleme, kilit sonrası ve aşırı/engelli kayma reddi.
  4. 50 farklı tohumlu uzak çember senaryosunda (senaryo.py) dalış İHA yer_plani + keşif İHA kesif_inis karşılıklı ayrım ve engel denetimi.
  5. Kinematik akış (--uav0-kaynak aninda):
       (a) İlk LoRa paketinde beklemeden kalkış + uçuşta gelen yüksek gözlemli LoRa paketiyle hedef iyileştirme → 3B ≤ 20 m durma → iniş → disarm,
       (b) uav0 hedef üstünde oyalanırken uav1'in çarpışma yerine H çemberinde bekleyip koridor açılınca dalışı tamamlaması.
  6. 19 aşamalı görev çizelgesi (gorev_durum.FAZLAR) ve görev paneli (gorev_paneli.py) eksiksiz 19/19 çizim testi.
  8. uav1 EKF origin'indeki GNSS biasının dalış ıskalamasına geçişi ve --home-latlon ile giderilmesi
     (bap_geo.home_ref); biassız durumda ve yanlış/uzak kalkış noktasında davranışın değişmemesi.
  7. Dalış durma kararının Gazebo gerçek poziyla ölçümü (degerlendir_tam.durma_gercek): sentetik izde fark
     ayrıştırmasının (PX4 konum hatası / hedef kestirim hatası) bilinen ofsetleri geri vermesi.
"""
import math
import os
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.expanduser(os.environ.get("BAPP", "~/bapp")))

import gorev_durum as gd  # noqa: E402
import gorev_paneli as gp  # noqa: E402
import kesif_inis as ki  # noqa: E402
import lora_yaklasma as ly  # noqa: E402
import senaryo as sn  # noqa: E402
import yer_gorevi as yg  # noqa: E402
import yer_gorevi_test as ygt  # noqa: E402

N_OK = 0


def dogrula(kosul, ad):
    global N_OK
    if not kosul:
        print(f"✘ {ad}")
        raise AssertionError(ad)
    N_OK += 1
    print(f"✔ {ad}")


def test_ongorulu_irtifa():
    geo = ly.dalis_geometrisi(alcalma_siniri=4.0, suzulme_siniri=2.4)
    # Nominal dalış çökme hızı (~1.9 m/s): 15.1 m'de erken tetiklemez, 3B <= 20 m tetikler
    dogrula(ly.durma_karari(-16.0, 0.0, 15.1, geo, alcalma_hizi=1.9) is None, "nominal çökmede erken pull-up yok")
    dogrula(ly.durma_karari(-13.0, 0.0, 15.0, geo, alcalma_hizi=1.9) == "durma-mesafesi (3b)", "nominal çökmede 3B 20 m durma")
    # Aşırı çökme hızı (4.5 m/s @ 14.0 m → 14.0 - 4.5*1.5 = 7.25 < 8.0 m): tabana inmeden erken pull-up
    k = ly.durma_karari(-30.0, 0.0, 14.0, geo, alcalma_hizi=4.5)
    dogrula(k is not None and k.startswith("öngörülü irtifa koruması"), f"aşırı çökmede öngörülü pull-up ({k})")
    # Yüksek irtifada (> durma_irtifa + 8 = 23 m) geçici çökme hızı yanlış tetiklemez
    dogrula(ly.durma_karari(-120.0, 0.0, 30.0, geo, alcalma_hizi=4.5) is None, "yüksek irtifada yanlış tetikleme yok")


def test_canli_trafik():
    geo = ly.dalis_geometrisi(alcalma_siniri=4.0, suzulme_siniri=2.4)
    yol = [q for q in ly.sabit_yol((180.0, 560.0), 68.0, geo)[0] if q[3] in ("hat", "tırmanış")]
    dogrula(not ly.canli_trafik_acik(None, None, yol)[0], "uav0 verisi yoksa trafik kapısı kapalı")
    # uav0 hedefin tam üstünde, 100 m irtifada (tırmanış yolu 15..120 m ile dikey çakışıyor) → kapalı
    dogrula(not ly.canli_trafik_acik((180.0, 560.0, 100.0), (0.0, 0.0, 0.0), yol)[0], "uav0 hedef üstünde 100 m → kapalı")
    # uav0 şu an 180 m uzakta ama 15 m/s hızla doğrudan hedefe giriyor → 12 sn öngörü yakalar → kapalı
    dogrula(not ly.canli_trafik_acik((0.0, 560.0, 60.0), (15.0, 0.0, 0.0), yol)[0], "uav0 koridora doğru geliyor → 4B öngörü kapalı")
    # uav0 165 m irtifada (tüm yol ≤ 120 m, dikey fark ≥ 45 m > 40 m) → dikey ayrık → açık
    ok_d, ac_d = ly.canli_trafik_acik((180.0, 560.0, 165.0), (-10.0, 5.0, 0.0), yol)
    dogrula(ok_d and "dikey ayrık" in ac_d, f"uav0 165 m'de dikey ayrık → açık ({ac_d})")
    # uav0 çemberden 260 m güneye çıkmış → yatay ayrık → açık
    ok_y, ac_y = ly.canli_trafik_acik((-120.0, 470.0, 100.0), (-12.0, 8.0, 0.0), yol)
    dogrula(ok_y and "koridor dışı" in ac_y, f"uav0 260 m uzakta → açık ({ac_y})")


def test_hedef_guncelleme():
    geo = ly.dalis_geometrisi(alcalma_siniri=4.0, suzulme_siniri=2.4)
    dN, dE = 200.0, -950.0
    T0 = (180.0, 560.0)
    eng = ly.dalis_engelleri(dN, dE, T0, uav0_yaricap=0.0, direk_pay=45.0)
    kw = dict(yaricap=80.0, guvenli_irtifa=120.0, tirmanma_hizi=3.0, tirmanma_tol=5.0)
    # Yaklaşma başı (s ≈ -480 m < -280 m), 2.2 m füzyon düzeltmesi → kabul
    ok, ac, hn = ly.hedef_guncelle_uygun((0.0, 120.0), T0, (181.5, 561.6), 68.0, geo, eng, kw)
    dogrula(ok and hn is not None, f"yaklaşmada 2.2 m LoRa füzyon güncellemesi kabul ({ac})")
    # Dalış kilidi geçildikten sonra (A yakınında, s ≈ -240 m) → ret
    d, _ = ly.yon_birim(68.0)
    yakin = (T0[0] - 240.0 * d[0], T0[1] - 240.0 * d[1])
    ok2, ac2, _ = ly.hedef_guncelle_uygun(yakin, T0, (181.5, 561.6), 68.0, geo, eng, kw)
    dogrula(not ok2 and "dalış kilidi" in ac2, f"dalış kilidi içinde güncelleme reddedildi ({ac2})")
    # Sahte büyük sıçrama (60 m > 25 m) → ret
    ok3, ac3, _ = ly.hedef_guncelle_uygun((0.0, 120.0), T0, (240.0, 560.0), 68.0, geo, eng, kw)
    dogrula(not ok3 and "sınır dışı" in ac3, f"aşırı hedef sıçraması reddedildi ({ac3})")


def test_50_tohum_senaryo():
    geo = ly.dalis_geometrisi(alcalma_siniri=4.0, suzulme_siniri=2.4)
    dN, dE = 200.0, -950.0
    desen1 = yg.inis_deseni(90.0, 50.0, 350.0, 25.0, 80.0)
    adaylar = [float(a) for a in range(0, 360, 5)]
    min_direk = math.inf
    min_orbit_ayrim = math.inf
    for tohum in range(1, 51):
        s = sn.uret(tohum)
        mn, me = s["gercek"]["ned"]
        T1 = (mn - dN, me - dE)
        eng = ly.dalis_engelleri(dN, dE, T1, uav0_yaricap=0.0, direk_pay=45.0)
        p1 = yg.yer_plani(T1, geo, eng, 90.0, 120.0, 25.0, 22.0, uav0=None, merkez=(-dN, -dE), desen=desen1)
        assert p1["uygun"], f"tohum {tohum}: dalış planı uygun değil: {p1.get('neden')}"
        pts, _ = ly.sabit_yol(T1, p1["yon_deg"], geo, bas_irtifa=120.0, guvenli_irtifa=120.0, tirmanma_hizi=3.0, tirmanma_tol=5.0)
        for qn, qe, qa, qt in pts:
            if qt != "hizalanma çemberi" and qa < 155.0:
                min_direk = min(min_direk, ygt.direk_mesafesi(qn, qe))
        # Keşif iniş planı (--kamikaze-us 200 -950 uzatılmış koridorla) ile dalış tırmanış sonu C ayrımı
        dn_k, de_k = mn - dN, me - dE
        uz_k = math.hypot(dn_k, de_k)
        kam_son = (mn + 550.0 * dn_k / uz_k, me + 550.0 * de_k / uz_k)
        d0, _ = ki.inis_plani(adaylar, kacin=[(mn, me, 60.0)], bas=(50.0, -420.0), tercih="kisa",
                              kamikaze_hat=((dN, dE), kam_son), kamikaze_pay=150.0, hedef=(mn, me))
        assert d0 is not None, f"tohum {tohum}: keşif iniş planı yok"
        C0 = (p1["C"][0] + dN, p1["C"][1] + dE)
        min_orbit_ayrim = min(min_orbit_ayrim, math.dist(C0, d0["Lc"]) - 80.0)
    dogrula(min_direk >= 46.5, f"50 tohumda dalış + tırmanış tüm 140 m direklerden ≥ 46.5 m uzak (en küçük {min_direk:.1f} m)")
    dogrula(min_orbit_ayrim >= 400.0, f"50 tohumda dalış tırmanış sonu C ile keşif iniş orbiti ≥ 400 m ayrık (en küçük {min_orbit_ayrim:.0f} m)")


def test_aninda_kalkis_ve_dinamik_guncelleme_akisi():
    """Sahte araçla --uav0-kaynak aninda akışı: ilk LoRa paketinde hemen kalkar, yaklaşmada 2. LoRa paketiyle hedefi
    günceller, uav0 çemberden ayrılmışken beklemeden dalar, 3B ≤ 20 m'de durur, üsse dönüp iner ve disarm olur."""
    s = sn.uret(1)
    mn_gercek, me_gercek = s["gercek"]["ned"]
    dN, dE = 200.0, -950.0
    # İlk rapor 2.5 m hatalı (n_obs=2), yaklaşmada gelecek füzyon raporu tam hedefte (n_obs=31)
    T_ilk = (mn_gercek + 2.0 - dN, me_gercek - 1.5 - dE)
    T_fuzyon = (mn_gercek - dN, me_gercek - dE)

    args = ly.build_parser().parse_args([
        "--profil", "dalis", "--alcalma-siniri", "4.0", "--baslangic", "yer",
        "--uav0-kaynak", "aninda", "--hedef-guncelle", "1",
        "--kaynak-fark-n", str(dN), "--kaynak-fark-e", str(dE), "--pist-yonu", "90.0",
    ])
    zaman = ygt._Zaman()
    desen = yg.inis_deseni(args.pist_yonu, args.td_uzaklik, args.inis_yaklasma, args.inis_giris_irtifa, args.loiter_yaricap)
    arac = ygt._YerArac(zaman, 90.0, args.kalkis_irtifa, desen)
    arac.hedef = T_ilk
    arac.son_rapor = {"marker_id": 0, "n_obs": 2, "sayac": 1, "uav1_n": T_ilk[0], "uav1_e": T_ilk[1]}
    # uav0 başlangıçta marker üstünde (100 m), sonra güneydoğuya (0, 0)'a doğru 15 m/s hızla uzaklaşıyor!
    u0_t0 = zaman.t

    def guncel_pos0(t_simdi):
        dt = t_simdi - u0_t0
        # (380, -388) → (0, -400) yönünde 15 m/s çıkış
        n0 = mn_gercek - 12.0 * dt
        e0 = me_gercek - 2.0 * dt
        alt0 = 100.0 if dt < 35.0 else min(160.0, 100.0 + 2.5 * (dt - 35.0))
        return types.SimpleNamespace(x=n0, y=e0, z=-alt0, vx=-12.0, vy=-2.0, vz=0.0, xy_global=False)

    arac.pos0 = guncel_pos0(zaman.t)
    guncellendi_bayrak = [False]

    def spin_once(node, timeout_sec=0.05):
        dt = max(0.02, min(timeout_sec, 0.1))
        zaman.t += dt
        node.pos0 = guncel_pos0(zaman.t)
        # Kalkıştan 8 sn sonra 2. LoRa paketi (n_obs=31) gelir!
        if not guncellendi_bayrak[0] and zaman.t - u0_t0 >= 8.0:
            guncellendi_bayrak[0] = True
            node.hedef = T_fuzyon
            node.son_rapor = {"marker_id": 0, "n_obs": 31, "sayac": 2, "uav1_n": T_fuzyon[0], "uav1_e": T_fuzyon[1]}
        node.adim(dt)

    adlar = {3: "AUTO_MISSION", 4: "AUTO_LOITER", 14: "OFFBOARD", 17: "AUTO_TAKEOFF"}
    nav = type("Nav", (), {"nav": property(lambda self: arac.nav()), "fresh": lambda self, a=2.0: True,
                           "name": lambda self: adlar[arac.nav()]})()
    res = {}
    c = types.SimpleNamespace(
        node=arac, nav=nav, res=res, rclpy=types.SimpleNamespace(spin_once=spin_once), LOOP_HZ=20, tespit_t=zaman.t,
        rtf_ort=lambda: 0.98, abort_nedeni=lambda: None, abort_nedeni_kritik=lambda: None, AUTO_LOITER=4,
        VehicleCommand=ygt._VC, VehicleCommandAck=ygt._VCA,
        make_vehicle_command=lambda uav, ts, cmd, *prm: (cmd, tuple(float(v) for v in prm)),
        ne_to_latlon=lambda n, e, rl, ro: (n, e),
        control_mode_name=lambda m: "OFFBOARD" if m.flag_control_offboard_enabled else "AUTO", arac=arac)
    satirlar = []
    eski = (ly.time, ly._log, yg.time, yg.kalkis_komutu, yg.gorev_yukle)
    ly.time = yg.time = zaman
    ly._log = lambda m: satirlar.append(m)
    yg.kalkis_komutu = lambda a, irtifa, param_bekleme=0.0, log=None: a.kalkis_komutu(irtifa)
    yg.gorev_yukle = lambda a, og, asim=10.0: (True, "sahte ACK")
    try:
        kod = ly._dalis_akisi(args, c)
    finally:
        ly.time, ly._log, yg.time, yg.kalkis_komutu, yg.gorev_yukle = eski

    dogrula(kod == 0 and res.get("sonuc") == "indi", f"anında kalkış akışı indi ve disarm oldu (kod={kod}, sonuc={res.get('sonuc')})")
    dogrula(res.get("tespit_kalkis_komutu_sn", 99) < 1.0, f"LoRa paketinden kalkış komutuna gecikme < 1 s ({res.get('tespit_kalkis_komutu_sn')} s)")
    dogrula(len(res.get("hedef_guncellemeleri", [])) == 1 and res["rapor"]["n_obs"] == 31,
            f"uçuşta yeni LoRa paketiyle hedef güncellendi ({res['hedef_guncellemeleri']})")
    dogrula(res["uav0"]["trafik_kapisi"]["durum"] == "acik", f"canlı trafik kapısı beklemesiz açık geçti ({res['uav0']['trafik_kapisi']})")
    dogrula(res["durma_nedeni"] == "durma-mesafesi (3b)" and res["durma"]["3b_m"] <= 20.0,
            f"güncellenen hedefe 3B ≤ 20 m durma ({res['durma']['3b_m']} m)")
    dogrula(res["dip_irtifa_m"] >= 8.0, f"pull-up dip irtifası güvenli ({res['dip_irtifa_m']} m ≥ 8 m)")


def test_trafik_bekleme_akisi():
    """uav0 hedef üstünde oyalanırken uav1 s >= -L - 40 m'de H çemberine geçip bekler; uav0 ayrılınca dalışı ve inişi tamamlar."""
    s = sn.uret(2)
    mn_gercek, me_gercek = s["gercek"]["ned"]
    dN, dE = 200.0, -950.0
    T = (mn_gercek - dN, me_gercek - dE)
    args = ly.build_parser().parse_args([
        "--profil", "dalis", "--alcalma-siniri", "4.0", "--baslangic", "yer",
        "--uav0-kaynak", "aninda", "--hedef-guncelle", "0",
        "--kaynak-fark-n", str(dN), "--kaynak-fark-e", str(dE), "--pist-yonu", "90.0",
    ])
    zaman = ygt._Zaman()
    desen = yg.inis_deseni(args.pist_yonu, args.td_uzaklik, args.inis_yaklasma, args.inis_giris_irtifa, args.loiter_yaricap)
    arac = ygt._YerArac(zaman, 90.0, args.kalkis_irtifa, desen)
    eski_komut = arac._komut

    def komut_reposition(msg):
        cmd, prm = msg
        if cmd == ygt._VC.VEHICLE_CMD_DO_REPOSITION and len(prm) >= 7:
            arac.hold_c = (prm[4], prm[5])
            arac.hold_alt = prm[6]
            arac.ack[cmd] = ygt._VCA.VEHICLE_CMD_RESULT_ACCEPTED
            return
        eski_komut(msg)

    arac.pub_cmd = types.SimpleNamespace(publish=komut_reposition)
    arac.hedef = T
    arac.son_rapor = {"marker_id": 0, "n_obs": 15, "sayac": 1, "uav1_n": T[0], "uav1_e": T[1]}
    u0_t0 = zaman.t

    def guncel_pos0(t_simdi):
        dt = t_simdi - u0_t0
        # İlk 50 sn boyunca uav0 hedefin tam üstünde 100 m'de oyalanır (uav1 ~33. sn'de s=-290 m'ye varır → H'de bekler!)
        if dt < 50.0:
            return types.SimpleNamespace(x=mn_gercek, y=me_gercek, z=-100.0, vx=0.0, vy=0.0, vz=0.0, xy_global=False)
        dt2 = dt - 50.0
        return types.SimpleNamespace(x=mn_gercek - 15.0 * dt2, y=me_gercek, z=-100.0, vx=-15.0, vy=0.0, vz=0.0, xy_global=False)

    arac.pos0 = guncel_pos0(zaman.t)

    def spin_once(node, timeout_sec=0.05):
        dt = max(0.02, min(timeout_sec, 0.1))
        zaman.t += dt
        node.pos0 = guncel_pos0(zaman.t)
        node.adim(dt)

    adlar = {3: "AUTO_MISSION", 4: "AUTO_LOITER", 14: "OFFBOARD", 17: "AUTO_TAKEOFF"}
    nav = type("Nav", (), {"nav": property(lambda self: arac.nav()), "fresh": lambda self, a=2.0: True,
                           "name": lambda self: adlar[arac.nav()]})()
    res = {}
    c = types.SimpleNamespace(
        node=arac, nav=nav, res=res, rclpy=types.SimpleNamespace(spin_once=spin_once), LOOP_HZ=20, tespit_t=zaman.t,
        rtf_ort=lambda: 0.98, abort_nedeni=lambda: None, abort_nedeni_kritik=lambda: None, AUTO_LOITER=4,
        VehicleCommand=ygt._VC, VehicleCommandAck=ygt._VCA,
        make_vehicle_command=lambda uav, ts, cmd, *prm: (cmd, tuple(float(v) for v in prm)),
        ne_to_latlon=lambda n, e, rl, ro: (n, e),
        control_mode_name=lambda m: "OFFBOARD" if m.flag_control_offboard_enabled else "AUTO", arac=arac)
    satirlar = []
    eski = (ly.time, ly._log, yg.time, yg.kalkis_komutu, yg.gorev_yukle)
    ly.time = yg.time = zaman
    ly._log = lambda m: satirlar.append(m)
    yg.kalkis_komutu = lambda a, irtifa, param_bekleme=0.0, log=None: a.kalkis_komutu(irtifa)
    yg.gorev_yukle = lambda a, og, asim=10.0: (True, "sahte ACK")
    try:
        kod = ly._dalis_akisi(args, c)
    finally:
        ly.time, ly._log, yg.time, yg.kalkis_komutu, yg.gorev_yukle = eski

    dogrula(kod == 0 and res.get("sonuc") == "indi",
            f"trafik beklemeli dalış akışı güvenle indi ve disarm oldu (kod={kod}, sonuc={res.get('sonuc')})")
    dogrula(res["uav0"]["trafik_kapisi"]["durum"] == "bekledi_ve_acildi",
            f"uav0 koridordayken H çemberinde bekledi ve açılınca daldı ({res['uav0']['trafik_kapisi']})")
    dogrula(res["durma_nedeni"] == "durma-mesafesi (3b)" and res["durma"]["3b_m"] <= 20.0,
            f"bekleme sonrası 3B ≤ 20 m durma ({res['durma']['3b_m']} m)")


def test_gorev_cizelgesi_19_faz_panel():
    """19 fazın tamamının gorev_paneli.py tarafından eksiksiz işlendiğini ve çizildiğini doğrular."""
    a = gp.arguman_ayristir(["--headless"])
    panel = gp.Panel(a)
    faz_zaman = {fz: round(i * 22.5, 1) for i, fz in enumerate(gd.FAZLAR)}
    olaylar = [{"t": 1797281000.0 + z, "gorev_sn": z, "faz": fz, "aciklama": f"{fz} açıklaması"}
               for fz, z in faz_zaman.items()]
    panel.D.gorev_yaz({
        "faz": "tamam",
        "faz_no": len(gd.FAZLAR) - 1,
        "fazlar": gd.FAZLAR,
        "aciklama": "görev eksiksiz tamamlandı",
        "t": 1797281500.0,
        "gorev_sn": faz_zaman["tamam"],
        "faz_zamanlari": faz_zaman,
        "olaylar": olaylar,
    })
    dogrula(len(gd.FAZLAR) == 19, f"görev çizelgesi 19 faz ({len(gd.FAZLAR)})")
    dogrula(len(panel.D.gecmis) == 19 and panel.D.gecmis[-1][0] == faz_zaman["tamam"],
            "panel 19 fazın tamamını Unix saati yerine görev saniyesiyle kaydetti (atlanan faz yok)")
    kare = panel.ciz()
    dogrula(kare.shape == (gp.H, gp.W, 3), "19/19 görev çizelgesi panel karesi 1600×900 boyutunda çizildi")


def test_durma_gercek_olcumu():
    """degerlendir_tam.durma_gercek: durma anının Gazebo gerçek poziyla ölçümü ve fark ayrıştırması.

    Sentetik gerçek iz (gercek_oku çıktısı biçiminde) + 'kusursuz PX4' girdisi → hata ~0; bilinen ofisler
    verildiğinde ayrıştırma o ofsetleri geri vermeli (ölçümün kendisi doğru mu?).
    """
    import importlib.util
    import numpy as np
    from bap_geo.geodesy import MapProjection
    yol = os.path.join(HERE, "test/gorev_tam_2026-12-15/degerlendir_tam.py")
    spec = importlib.util.spec_from_file_location("degerlendir_tam", yol)
    dt = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dt)

    s = sn.uret(1)
    gc = s["gercek"]
    orijin = sn.dunya_orijini(os.path.join(HERE, s["dunya"]["kaynak_sdf"]))
    mk = np.array(gc["enu_gz"], float)
    # Marker'ın 15 m doğusunda, 12 m yükseklikte duran uçak; iz 10 sn, 0,1 sn adımlı (t_sim 220 = durma anı)
    t = np.arange(215.0, 230.0, 0.1)
    ac = mk + np.array([15.0, 0.0, 12.0 - mk[2]])
    enu = np.repeat(ac[None, :], len(t), axis=0)
    g1 = (t, enu, np.zeros_like(enu), np.tile(np.array([1.0, 0.0, 0.0, 0.0]), (len(t), 1)))
    bekl_3b, bekl_yatay = math.hypot(15.0, 12.0 - mk[2]), 15.0

    ref = [gc["lat"], gc["lon"], 0.0]                      # uav1 EKF orijini (marker'ın üstü: uzak orijin etkisi dışı)
    mp = MapProjection(ref[0], ref[1])

    def ned_of(e_enu, yukseklik):
        la, lo, _ = sn.enu_latlon(e_enu[0], e_enu[1], e_enu[2], orijin)
        n, e = mp.project(la, lo)
        return [n, e, yukseklik]

    kusursuz = ned_of(ac, ac[2])
    hedef_kusursuz = ned_of(mk, 0.0)[:2]
    temel = {"3b_m": round(bekl_3b, 2), "yatay_m": round(bekl_yatay, 2), "irtifa_m": round(ac[2], 2),
             "t_sim": 220.0, "px4_ned": kusursuz, "hedef_ned": hedef_kusursuz, "ref_latlon_alt": ref}
    r = dt.durma_gercek(g1, temel, gc, orijin)
    dogrula(abs(r["gercek_3b_m"] - bekl_3b) <= 0.02 and abs(r["gercek_yatay_m"] - bekl_yatay) <= 0.02,
            f"durma_gercek: gerçek 3B/yatay doğrudan gz ENU'dan ({r['gercek_3b_m']:.2f} / {r['gercek_yatay_m']:.2f} m, "
            f"beklenen {bekl_3b:.2f} / {bekl_yatay:.2f})")
    dogrula(abs(r["uav1_konum_hatasi_m"]) <= 0.05 and abs(r["hedef_kestirim_hatasi_m"]) <= 0.05
            and abs(r["fark_3b_m"]) <= 0.05,
            f"durma_gercek: kusursuz PX4 girdisinde fark ve ayrıştırma ~0 (konum {r['uav1_konum_hatasi_m']}, "
            f"hedef {r['hedef_kestirim_hatasi_m']}, fark3B {r['fark_3b_m']} m)")

    # Bilinen ofsetler: PX4 kendini 2 m kuzeyde + 1 m yüksekte sanıyor; hedefi 3 m doğuda sanıyor
    sapan = dict(temel, px4_ned=[kusursuz[0] + 2.0, kusursuz[1], kusursuz[2] + 1.0],
                 hedef_ned=[hedef_kusursuz[0], hedef_kusursuz[1] + 3.0])
    r2 = dt.durma_gercek(g1, sapan, gc, orijin)
    dogrula(abs(r2["uav1_konum_hatasi_yatay_m"] - 2.0) <= 0.05 and abs(r2["uav1_konum_hatasi_dikey_m"] - 1.0) <= 0.05,
            f"durma_gercek: PX4 konum ofseti geri ölçülüyor (yatay {r2['uav1_konum_hatasi_yatay_m']} ≈ 2,0; "
            f"dikey {r2['uav1_konum_hatasi_dikey_m']} ≈ 1,0 m)")
    dogrula(abs(r2["hedef_kestirim_hatasi_m"] - 3.0) <= 0.05,
            f"durma_gercek: hedef kestirim ofseti geri ölçülüyor ({r2['hedef_kestirim_hatasi_m']} ≈ 3,0 m)")

    dogrula("t_sim yok" in (dt.durma_gercek(g1, {"3b_m": 20.0}, gc, orijin).get("not") or ""),
            "durma_gercek: t_sim'siz eski koşuda çökmeden not döner")
    dogrula("dışında" in (dt.durma_gercek(g1, {"3b_m": 20.0, "t_sim": 1e9}, gc, orijin).get("not") or ""),
            "durma_gercek: kayıt aralığı dışındaki durma anı reddedilir")


def test_home_ref_bias_giderme():
    """uav1 EKF origin'indeki GNSS biasının (b1) dalış ıskalamasına geçişi ve --home-latlon ile giderilmesi.

    Model (saf geometri, sim yok): PX4 yerel konumu origin'e göre biassızdır; hedefin enlem/boylamı HAM origin'le
    çevrilince b1 hedefe geçer → uçak nişan noktasına vardığında gerçek konumu marker + e − b1 olur. Ölçülmüş
    kalkış noktasıyla (bap_geo.home_ref) origin düzeltilince ıskalama yalnız rapor hatası e'ye iner.
    """
    import numpy as np
    from bap_geo.geodesy import MapProjection
    from bap_geo.home_ref import HomeOriginCorrector

    s = sn.uret(1)
    gc = s["gercek"]
    orijin = sn.dunya_orijini(os.path.join(HERE, s["dunya"]["kaynak_sdf"]))
    M = np.array(gc["enu_gz"][:2], float)               # gerçek marker (gz ENU)
    X0 = np.array([-950.0, 200.0])                      # uav1'in gerçek doğma noktası (UAV1_POSE, gz ENU)

    def ll(p, z=0.0):
        return sn.enu_latlon(p[0], p[1], z, orijin)[:2]

    def varis(ref_ll, o_ll, r_ll, b1):
        """Hedefi ref_ll ile yerel NED'e çevir → uçağın o noktaya vardığındaki GERÇEK konumu."""
        tn, te = MapProjection(*ref_ll).project(*r_ll)
        g_la, g_lo = MapProjection(*o_ll).reproject(tn, te)     # uçağın kendi GNSS'inin okuduğu konum
        return np.array(sn.latlon_enu(g_la, g_lo, 0.0, orijin)[:2]) - b1

    def duzeltici(o_ll):
        hc = HomeOriginCorrector(*ll(X0), rest_s=0.0)
        for t in (0.0, 1.0):                            # yerde duruyor: yerel konum (0, 0), hız 0
            hc.add(t, 0.0, 0.0, 0.0, 0.0, o_ll[0], o_ll[1], True)
        return hc

    rng = np.random.default_rng(7)
    ham, duz, model = [], [], []
    for _ in range(200):
        b1 = rng.normal(0.0, 1.0, 2)
        e = rng.normal(0.0, 1.7, 2)
        o_ll = ll(X0 + b1)                              # PX4'ün bildirdiği EKF origin'i = gerçek nokta + b1
        r_ll = ll(M + e, gc["enu_gz"][2])               # keşif raporu = gerçek marker + e
        iska = varis(o_ll, o_ll, r_ll, b1) - M
        ham.append(float(np.linalg.norm(iska)))
        model.append(float(np.linalg.norm(iska - (e - b1))))
        hc = duzeltici(o_ll)
        assert hc.ready, hc.note
        duz.append(float(np.linalg.norm(varis(hc.corrected_ref(*o_ll), o_ll, r_ll, b1) - M)))

    dogrula(max(model) < 0.05,
            f"home_ref: ıskalama = rapor hatası − b1 modeli 200 örnekte tutuyor (en büyük sapma {max(model):.3f} m)")
    dogrula(np.median(duz) < np.median(ham),
            f"home_ref: düzeltme medyan ıskalamayı küçültüyor ({np.median(ham):.2f} → {np.median(duz):.2f} m)")

    # b1 = 0 iken düzeltme bir şey değiştirmemeli (gereksiz kazanç eklemediğinin denetimi)
    o0 = ll(X0)
    r0 = ll(M + np.array([1.0, -0.5]), gc["enu_gz"][2])
    s0 = np.linalg.norm(varis(o0, o0, r0, np.zeros(2)) - M)
    s1 = np.linalg.norm(varis(duzeltici(o0).corrected_ref(*o0), o0, r0, np.zeros(2)) - M)
    dogrula(abs(s0 - s1) < 0.02 and abs(s0 - math.hypot(1.0, 0.5)) < 0.05,
            f"home_ref: biassız durumda ıskalama değişmiyor ve yalnız rapor hatası kadar ({s0:.2f} → {s1:.2f} m)")

    # Araç kalkış noktasında değilse düzeltme UYGULANMAZ (yanlış noktayla hedefi kaydırmasın)
    hc_uzak = HomeOriginCorrector(*ll(X0 + np.array([100.0, 0.0])), rest_s=0.0)
    for t in (0.0, 1.0):
        hc_uzak.add(t, 0.0, 0.0, 0.0, 0.0, o0[0], o0[1], True)
    dogrula(not hc_uzak.ready and "kalkış noktasında değil" in hc_uzak.note,
            f"home_ref: 100 m uzaktaki kalkış noktasıyla düzeltme reddedilir ({hc_uzak.note})")

    # Hareket hâlindeyken (havada) birikim başlamaz
    hc_hiz = HomeOriginCorrector(*ll(X0), rest_s=0.0)
    for t in (0.0, 1.0):
        hc_hiz.add(t, 0.0, 0.0, 15.0, 0.0, o0[0], o0[1], True)
    dogrula(not hc_hiz.ready, "home_ref: 15 m/s hızdayken (havada) bias kestirimi başlamaz")


def test_yanal_duzeltme_geometri():
    """Saf fonksiyon yanal_duzeltme_degerlendir: yalnız yanal bileşen, kalite kapısı (n_obs/s95_filter/içerik),
    üst sınır kırpma ve kaydırılmış hattın engel yeniden denetimi (dalışın son fazı, uav1 kendi kamerası)."""
    geo = ly.dalis_geometrisi(alcalma_siniri=4.0, suzulme_siniri=2.4)
    dN, dE = 200.0, -950.0
    T0 = (180.0, 560.0)
    eng = ly.dalis_engelleri(dN, dE, T0, uav0_yaricap=0.0, direk_pay=45.0)
    kw = dict(yaricap=80.0, guvenli_irtifa=120.0, tirmanma_hizi=3.0, tirmanma_tol=5.0)
    d, r = ly.yon_birim(68.0)
    iyi = {"n_obs": 12, "s95f": 1.8, "icerik": "ARUCO-0"}
    # Kamera: gerçek marker hattın 2,2 m SAĞINDA ve 5 m İLERİDE → yalnız yanal (2,2 m) uygulanmalı, boyuna yok sayılmalı
    T_cam = (T0[0] + 2.2 * r[0] + 5.0 * d[0], T0[1] + 2.2 * r[1] + 5.0 * d[1])
    kabul, hedef, ac = ly.yanal_duzeltme_degerlendir(T0, 68.0, T_cam, iyi, geo, eng, kw, hedef_id=0)
    dogrula(kabul and abs(hedef - 2.2) < 1e-6, f"yalnız yanal bileşen uygulanıyor (boyuna 5 m yok sayıldı → {hedef:.2f} m)")
    # Üst sınır: 20 m yanal kayma maks 5 m'ye kırpılır
    T_uzak = (T0[0] + 20.0 * r[0], T0[1] + 20.0 * r[1])
    kabul2, hedef2, _ = ly.yanal_duzeltme_degerlendir(T0, 68.0, T_uzak, iyi, geo, eng, kw, maks=5.0, hedef_id=0)
    dogrula(kabul2 and abs(hedef2 - 5.0) < 1e-6, f"kayma üst sınıra kırpıldı (20 → {hedef2:.1f} m)")
    # Kalite kapısı: düşük n_obs / yüksek s95_filter / yanlış içerik → ret
    dogrula(not ly.yanal_duzeltme_degerlendir(T0, 68.0, T_cam, {"n_obs": 3, "s95f": 1.8, "icerik": "ARUCO-0"},
            geo, eng, kw, nobs_min=5, hedef_id=0)[0], "düşük n_obs okuması reddedildi")
    dogrula(not ly.yanal_duzeltme_degerlendir(T0, 68.0, T_cam, {"n_obs": 12, "s95f": 4.5, "icerik": "ARUCO-0"},
            geo, eng, kw, s95f_max=3.0, hedef_id=0)[0], "yüksek s95_filter okuması reddedildi")
    dogrula(not ly.yanal_duzeltme_degerlendir(T0, 68.0, T_cam, {"n_obs": 12, "s95f": 1.8, "icerik": "ARUCO-7"},
            geo, eng, kw, hedef_id=0)[0], "beklenmeyen marker içeriği reddedildi")
    # Güvenlik: kaydırılmış hattın durma noktasına sentetik engel → ret (engelsiz hâlde kabul)
    Ts = (T0[0] + 4.0 * r[0], T0[1] + 4.0 * r[1])
    Snt = (Ts[0] - geo["x_durma_m"] * d[0], Ts[1] - geo["x_durma_m"] * d[1])
    eng_blok = list(eng) + [{"ad": "sentetik", "n": Snt[0], "e": Snt[1], "yuk": 60.0, "r": 10.0, "pay_y": 15.0, "pay_d": 10.0}]
    T_cam4 = (T0[0] + 4.0 * r[0], T0[1] + 4.0 * r[1])
    dogrula(ly.yanal_duzeltme_degerlendir(T0, 68.0, T_cam4, iyi, geo, eng, kw, hedef_id=0)[0], "engelsiz 4 m kayma kabul")
    dogrula(not ly.yanal_duzeltme_degerlendir(T0, 68.0, T_cam4, iyi, geo, eng_blok, kw, hedef_id=0)[0],
            "kaydırılmış hat engele girerse yeniden denetimde reddedilir")


def _yanal_akis_kosu(yanal, T_lora, dN, dE, T_cam=None):
    """test_aninda ölçeğinde sahte dalış akışı; --yanal-duzeltme ve (T_cam verilirse) dalışta kamera okuması
    enjeksiyonu. uav0 çemberden uzaklaşır (trafik kapısı açılır). Dönüş: (kod, res)."""
    args = ly.build_parser().parse_args([
        "--profil", "dalis", "--alcalma-siniri", "4.0", "--baslangic", "yer",
        "--uav0-kaynak", "aninda", "--hedef-guncelle", "0", "--yanal-duzeltme", str(yanal),
        "--kaynak-fark-n", str(dN), "--kaynak-fark-e", str(dE), "--pist-yonu", "90.0",
    ])
    zaman = ygt._Zaman()
    desen = yg.inis_deseni(args.pist_yonu, args.td_uzaklik, args.inis_yaklasma, args.inis_giris_irtifa, args.loiter_yaricap)
    arac = ygt._YerArac(zaman, 90.0, args.kalkis_irtifa, desen)
    arac.hedef = T_lora
    arac.son_rapor = {"marker_id": 0, "n_obs": 19, "sayac": 1, "uav1_n": T_lora[0], "uav1_e": T_lora[1]}
    u0_t0 = zaman.t
    mn, me = T_lora[0] + dN, T_lora[1] + dE

    def guncel_pos0(t):
        dt = t - u0_t0
        alt0 = 100.0 if dt < 35.0 else min(160.0, 100.0 + 2.5 * (dt - 35.0))
        return types.SimpleNamespace(x=mn - 12.0 * dt, y=me - 2.0 * dt, z=-alt0, vx=-12.0, vy=-2.0, vz=0.0, xy_global=False)
    arac.pos0 = guncel_pos0(zaman.t)
    say = [0]

    def spin_once(node, timeout_sec=0.05):
        dt = max(0.02, min(timeout_sec, 0.1)); zaman.t += dt
        node.pos0 = guncel_pos0(zaman.t)
        if T_cam is not None and node.offboard() and math.hypot(node.n - T_lora[0], node.e - T_lora[1]) < 55.0:
            say[0] += 1
            node.son_okuma_duz = {"tN": T_cam[0], "tE": T_cam[1], "n_obs": min(19, 3 + say[0]),
                                  "s95f": 1.5, "icerik": "ARUCO-0", "t_sim": zaman.t, "seq": say[0]}
        node.adim(dt)
    adlar = {3: "AUTO_MISSION", 4: "AUTO_LOITER", 14: "OFFBOARD", 17: "AUTO_TAKEOFF"}
    nav = type("Nav", (), {"nav": property(lambda self: arac.nav()), "fresh": lambda self, a=2.0: True,
                           "name": lambda self: adlar[arac.nav()]})()
    res = {}
    c = types.SimpleNamespace(
        node=arac, nav=nav, res=res, rclpy=types.SimpleNamespace(spin_once=spin_once), LOOP_HZ=20, tespit_t=zaman.t,
        rtf_ort=lambda: 0.98, abort_nedeni=lambda: None, abort_nedeni_kritik=lambda: None, AUTO_LOITER=4,
        VehicleCommand=ygt._VC, VehicleCommandAck=ygt._VCA,
        make_vehicle_command=lambda uav, ts, cmd, *prm: (cmd, tuple(float(v) for v in prm)),
        ne_to_latlon=lambda n, e, rl, ro: (n, e),
        control_mode_name=lambda m: "OFFBOARD" if m.flag_control_offboard_enabled else "AUTO", arac=arac)
    eski = (ly.time, ly._log, yg.time, yg.kalkis_komutu, yg.gorev_yukle)
    ly.time = yg.time = zaman
    ly._log = lambda m: None
    yg.kalkis_komutu = lambda a, irtifa, param_bekleme=0.0, log=None: a.kalkis_komutu(irtifa)
    yg.gorev_yukle = lambda a, og, asim=10.0: (True, "sahte ACK")
    try:
        kod = ly._dalis_akisi(args, c)
    finally:
        ly.time, ly._log, yg.time, yg.kalkis_komutu, yg.gorev_yukle = eski
    return kod, res


def test_yanal_duzeltme_akisi():
    """Uçtan uca (sahte araç): KAPALI iken res birebir eski; AÇIK iken dalışta enjekte edilen kamera okuması hattı
    yanal kaydırıp duruşu kamera hedefine (gerçek marker) yaklaştırır — 3B ≤ 20 m durma ve güvenli dip korunur."""
    s = sn.uret(1)
    mn, me = s["gercek"]["ned"]
    dN, dE = 200.0, -950.0
    T_lora = (mn - dN, me - dE)
    kod0, r0 = _yanal_akis_kosu(0, T_lora, dN, dE)
    dogrula("yanal_duzeltme" not in r0 and kod0 == 0 and r0.get("sonuc") == "indi",
            "yanal düzeltme KAPALI: res'te anahtar yok, akış birebir eski (indi)")
    yon = r0["plan"]["yon_deg"]
    d, r = ly.yon_birim(yon)
    T_cam = (T_lora[0] + 3.0 * r[0], T_lora[1] + 3.0 * r[1])     # kamera gerçek marker'ı hattın 3 m sağında görüyor
    kod1, r1 = _yanal_akis_kosu(1, T_lora, dN, dE, T_cam)
    dogrula(kod1 == 0 and r1["durma_nedeni"] == "durma-mesafesi (3b)" and r1["durma"]["3b_m"] <= 20.0,
            f"yanal düzeltme AÇIK: 3B ≤ 20 m durma ölçütü korunur ({r1['durma']['3b_m']} m)")
    yd = r1.get("yanal_duzeltme", {})
    dogrula(yd.get("aktif") and len(yd.get("guncellemeler", [])) >= 1 and 0.2 < r1["durma"]["yanal_kayma_m"] <= 5.0 + 1e-6,
            f"okuma kabul edildi, yanal kayma uygulandı ve ≤ maks ({r1['durma'].get('yanal_kayma_m')} m)")
    lat = lambda P, Tt: abs((P[0] - Tt[0]) * r[0] + (P[1] - Tt[1]) * r[1])
    P0, P1 = r0["durma"]["px4_ned"], r1["durma"]["px4_ned"]
    dogrula(lat(P1, T_cam) < lat(P0, T_cam) - 0.5,
            f"duruş noktası kamera hedefine (gerçek marker) yaklaştı (yanal {lat(P0, T_cam):.2f} → {lat(P1, T_cam):.2f} m)")
    dogrula(r1["dip_irtifa_m"] >= 8.0, f"pull-up dip güvenli, temas yok korunur ({r1['dip_irtifa_m']} m)")


def main():
    test_ongorulu_irtifa()
    test_canli_trafik()
    test_hedef_guncelleme()
    test_50_tohum_senaryo()
    test_aninda_kalkis_ve_dinamik_guncelleme_akisi()
    test_trafik_bekleme_akisi()
    test_gorev_cizelgesi_19_faz_panel()
    test_durma_gercek_olcumu()
    test_home_ref_bias_giderme()
    test_yanal_duzeltme_geometri()
    test_yanal_duzeltme_akisi()
    print(f"\nTAMAM: {N_OK} yeni doğrulama eksiksiz geçti ✔")


if __name__ == "__main__":
    main()
