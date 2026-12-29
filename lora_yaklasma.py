#!/usr/bin/env python3
"""
lora_yaklasma.py — uav1, /hedef_konum_role'den gelen hedefe Offboard ile KONTROLLÜ YAKLAŞMA (SİMÜLASYON testi).
İşaretçiye ~durma-mesafesi kala durur, güvenli irtifaya yükselir, Hold'a geçer. KAMİKAZE DEĞİL: temas yok,
dalış yok (düz/yatay yaklaşma, pull-up + tırmanış).

Çerçeve: /hedef_konum_role hedefi uav0 yerel NED'de (x_kuzey, y_dogu; yer, z=0). uav1 kaynağı uav0'dan
(--kaynak-fark-n, --kaynak-fark-e) ötede (uav1 = uav0 + N15 E−15) → uav1 NED hedefi = (x_kuzey−ΔN, y_dogu−ΔE).

Yaklaşma hattı (DÜZ ÇİZGİ, tavşan değil): setpoint = hedefin yatay konumu, hız = V·birim(hedef−konum),
ivme NaN; z = −yaklasma-irtifa (düz terminal irtifa, dalış yok). Seçim nedeni: hedef bir NOKTA (çember değil),
qr_pass'teki düz-çizgi yöntemi (konum+sonlu hız, NPFG) kanıtlı ve zamandan bağımsız (RTF jitter'ına dayanıklı);
tavşan lookahead orbit'te +6 m dışa kayma yapıyordu, nokta yaklaşmada istenmez.

Durma: hedefe 3B uzaklık < --durma-mesafesi (ya da güvenlik için irtifa < --min-irtifa) → pull-up: setpoint
z = −guvenli-irtifa, ileri hız; irtifa ≥ guvenli−tol olunca DO_SET_MODE(AUTO_LOITER) ve nav_state doğrula.
3B uzaklık yerdeki hedefe göre; düz yaklaşmada yaklasma-irtifa seviyesinde en küçük 3B = yaklasma-irtifa, bu
yüzden yaklasma-irtifa < durma-mesafesi olmalı (yatay tetik noktası sqrt(durma²−yaklasma²)).

Gecikme/kayıp toleransı: --zaman-asimi (3 s) mesaj gelmezse EKSTRAPOLASYON YOK, son bilinen hedefe gitmeyi
sürdür; 2×zaman-asimi (6 s) geçerse dur ve Hold. Abort (düğüm içinde — global kural: uçan araca ayrı abort
süreci bağlama): nav_state RTL/iniş, irtifa tabanı, RTF < --rtf-min, gz RSS > --rss-max-mb → Hold'a geç.

Çıktı: --sonuc JSONL (bir satır/koşum), --log klasörüne. Parametreler komut satırından (sabit gömme yok).

--home-latlon (2026-12-22, yalnız --girdi paket): uav1'in ÖLÇÜLMÜŞ kalkış noktası. PX4'ün yerel konumu kendi EKF
origin'ine göre biassızdır, ama hedefin enlem/boylamı bu origin'le yerel NED'e çevrildiğinde origin'deki GNSS biası
(b1) hedefe geçer: uçak nişan noktasına vardığında gerçek konumu (marker + rapor hatası − b1) olur, yani dalış
marker'ı b1 kadar ıskalar. Araç yerde dururken b1 kestirilir (bap_geo.home_ref.HomeOriginCorrector) ve çevrimde
giderilir; PX4'e verilen görev noktaları HAM origin'le çevrilmeye devam eder (PX4 enlem/boylamı kendi GNSS'iyle
yorumlar). Verilmezse eski davranış. Kestirim araç yerde durdukça `--home-pencere` saniyelik pencerelerle YENİLENİR,
kalkışta donar: tek seferlik kestirim bu görevde yetmez, çünkü PX4 EKF origin'i açılıştan sonra yeniden kurulabilir
ve biasın gezinen bileşeni (Gauss–Markov, τ ~300 s) uav1'in pistte beklediği dakikalar içinde değişir. Kalan hata:
kalkıştan dalışa kadarki gezinme ve ölçülen noktanın kendi hatası.

--profil dalis (2026-11-10; uçuşta 3 aşamada doğrulandı 2026-11-11, gerçek açı 5,5–7,8°; kuru test lora_dalis_test.py): yukarıdaki düz yaklaşmada alçalma
toplam mesafeyle orantılıydı — yakın Hold'dan başlayınca alçalma olmuyordu. dalis profili hedefin çevresinde SABİT
bir son yaklaşma hattı kurar: hizalanma noktası A (hedefin --hat-uzunlugu gerisi) → --duz-giris → sabit açılı alçalma
→ hedefe 3B --durma-mesafesi kala (irtifa --durma-irtifa) DUR → hat yönünde --guvenli-irtifa'ya tırmanış → Hold.
uav1 önce A'daki Hold çemberine gider (yakınsa önce uzaklaşır), giriş irtifasına çemberde iner, qr_pass ölçütleriyle
hatta devralır. Yön = geliş yönü; arena engelleri (direk, bina) ve uav0'ın geçiş sonrası Hold çemberi açısından açık
değilse en küçük sapmayla döndürülür; açık yön yoksa NO-GO (Hold'da kalır). Alçalma açısı PX4 TECS alçalma sınırına
(--alcalma-siniri) kırpılır. Ayrıntı: "dalis profili" bölümündeki fonksiyon belgeleri.

--yanal-duzeltme (2026-12-23, yalnız --profil dalis; OPSİYONEL, varsayılan KAPALI): dalışın son fazında uav1'in
KENDİ burun kamerası okumasıyla (geolocator füzyon tahmini, /bap/uav1/okuma) dalış hattının YANAL kaydırılması.
Kestirim uçağın kendi pozundan türediği için EKF orijinindeki GNSS biası (b1) kapalı çevrimde söner → ıskalama
uçağın kendi algılama hatasına iner (Aşama 2 §4; dalış ıskalaması neredeyse tümüyle yanal). Yalnız yanal bileşen,
kalite kapısından (--yanal-duzeltme-nobs, --yanal-duzeltme-s95f: ortak biası İÇERMEYEN filtre σ; içerik) geçen
okumalarda, --yanal-duzeltme-maks ile kırpılarak, kaydırılmış hattın engel/ayrım yeniden denetimiyle ve
--yanal-duzeltme-hiz yumuşatmasıyla uygulanır; durma kararına yaklaşınca dondurulur. 20 m durma ölçütü ve "temas
yok" kuralı DEĞİŞMEZ (yalnız nişan alınan nokta yanal olarak gerçek marker'a kayar). Verilmezse davranış birebir
eski; görev betiğinde yalnız IYILESTIRME=1 iken açılır, ideal mod ve launch_all varsayılanı değişmez.

Kullanım:
  source /opt/ros/humble/setup.bash && source ~/ros2_ws/install/setup.bash
  python3 lora_yaklasma.py --uav 1 --sonuc test/.../yaklasma_sonuc.jsonl
"""
import argparse
import json
import math
import os
import sys
import time

import ayrim as ayrim_mod          # saf yardımcı (ROS'suz): öteki aracın Hold çemberi kestirimi
import ortam                       # benzetim / gerçek uçak ayrımı (BAP_ORTAM)

# ---- Saf geometri/karar (ROS'suz; lora_yaklasma_test.py bunları içe aktarır) ----------------------

def uav1_hedef(x_kuzey, y_dogu, dN, dE):
    """uav0 NED hedefini uav1 NED'ine çevir (uav1 = uav0 + (dN,dE))."""
    return x_kuzey - dN, y_dogu - dE


def mesafe_3b(pN, pE, palt, tN, tE, tz=0.0):
    return math.sqrt((pN - tN) ** 2 + (pE - tE) ** 2 + (palt - tz) ** 2)


def yaklasma_plani(start, tN, tE, yaklasma_irtifa, durma_mesafesi, guvenli_irtifa, hiz, tirmanma_hizi=3.0,
                   mesafe_turu="3b"):
    """start=(N,E,alt). Düz yaklaşma + pull-up geometrisi ve süre tahmini (dry test tablosu için).
    mesafe_turu: '3b' (yerdeki hedefe 3B) ya da 'yatay' (yalnız yatay mesafe). İniş açısı güvenlik göstergesi."""
    sN, sE, salt = start
    yatay = math.hypot(tN - sN, tE - sE)
    dist0 = math.sqrt(yatay ** 2 + salt ** 2)
    yon = math.degrees(math.atan2(tE - sE, tN - sN)) % 360          # NED: atan2(E,N)
    if mesafe_turu == "yatay":
        durma_yatay = min(durma_mesafesi, yatay)
    elif durma_mesafesi > yaklasma_irtifa:                           # 3B: düz yaklaşmada irtifa=yaklasma_irtifa
        durma_yatay = math.sqrt(durma_mesafesi ** 2 - yaklasma_irtifa ** 2)
    else:
        durma_yatay = 0.0                                            # tetik yalnız tam tepede (ya da min-irtifa)
    durma_alt = yaklasma_irtifa
    durma_3b = math.sqrt(durma_yatay ** 2 + durma_alt ** 2)
    yol = max(yatay - durma_yatay, 0.0)                              # kat edilecek yatay yol
    inis = max(salt - yaklasma_irtifa, 0.0)
    inis_aci_deg = round(math.degrees(math.atan2(inis, yol)), 1) if yol > 0 else 90.0   # iniş eğimi (güvenlik)
    yaklasma_sn = yol / hiz if hiz > 0 else math.inf
    tirmanma_sn = max(guvenli_irtifa - yaklasma_irtifa, 0.0) / max(tirmanma_hizi, 0.1)
    return {"yon_deg": round(yon, 1), "yatay_mesafe_m": round(yatay, 1), "baslangic_3b_m": round(dist0, 1),
            "durma_yatay_m": round(durma_yatay, 1), "durma_3b_m": round(durma_3b, 1), "durma_irtifa_m": round(durma_alt, 1),
            "kat_edilen_yatay_m": round(yol, 1), "inis_aci_deg": inis_aci_deg, "yaklasma_sn": round(yaklasma_sn, 1),
            "tirmanma_sn": round(tirmanma_sn, 1), "toplam_sn": round(yaklasma_sn + tirmanma_sn, 1)}


# ---- "dalis" profili: saf geometri/karar (ROS'suz; lora_dalis_test.py bunları içe aktarır) -------
# Hedefin çevresinde SABİT bir son yaklaşma hattı: hizalanma noktası A (hedefin hat-uzunlugu gerisi) → düz giriş
# → sabit açılı alçalma → hedefe 3B durma-mesafesi kala DUR (S) → hat yönünde tırmanış → Hold. Başlangıç konumu
# yalnızca A'ya nasıl gidileceğini değiştirir; A'dan sonrası her koşuda aynıdır (2026-11-10).
#
# Çerçeve: uav1 yerel NED (N, E), irtifa yukarı +. Hat boyu s = (P − T)·d (hedefte 0, öncesinde −), yanal
# x = (P − T)·r (sağ +); d = (cos ψ, sin ψ), r = (−sin ψ, cos ψ) — qr_pass ile aynı kural.

# Arena engelleri, uav0 yerel NED: (ad, N, E, yükseklik, yarıçap). Kaynak gz_worlds/make_iha_arena.py
# (Gazebo ENU: x = Doğu, y = Kuzey); direkler qr_pass.PYLONS ile aynı. Bina yarıçapı = yarı köşegen.
_SIM_ARENA_ENGELLER = (
    ("direk_K", 140.0, 0.0, 140.0, 1.5), ("direk_G", -140.0, 0.0, 140.0, 1.5),
    ("direk_B", 0.0, -140.0, 140.0, 1.5), ("direk_D", 70.0, 121.2, 140.0, 1.5),
    ("ev", 60.0, -200.0, 8.0, 8.6), ("depo", -100.0, -190.0, 10.0, 17.0), ("kule", 210.0, -80.0, 24.0, 7.1),
    ("atolye", -230.0, 60.0, 9.0, 10.8), ("silo", -220.0, -250.0, 16.0, 8.5), ("hangar", 220.0, 200.0, 12.0, 14.1),
)
# Benzetimde arena engelleri (birebir eski değer); gerçek kipte saha engel dosyası (BAP_ENGEL_DOSYASI, ortam.py).
ARENA_ENGELLER_UAV0 = ortam.engeller(_SIM_ARENA_ENGELLER)


def yon_birim(yon_deg):
    """Hat yönü ψ [°] → (d, r): ilerleme ve sağ-dik birim vektörleri (N, E)."""
    a = math.radians(yon_deg)
    return (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))


def hat_koordinat(pN, pE, T, yon_deg):
    """(s, x): hedefe göre hat boyu ilerleme (hedef öncesi −) ve yanal sapma (sağ +)."""
    d, r = yon_birim(yon_deg)
    dn, de = pN - T[0], pE - T[1]
    return dn * d[0] + de * d[1], dn * r[0] + de * r[1]


def aci_farki(a_deg, b_deg):
    """a − b, (−180, 180] aralığında."""
    return (a_deg - b_deg + 180.0) % 360.0 - 180.0


def dalis_geometrisi(durma_mesafesi=20.0, durma_irtifa=15.0, dalis_acisi=12.0, hat_uzunlugu=250.0, duz_giris=75.0,
                     hiz=15.0, alcalma_siniri=2.0, alcalma_payi=0.9, irtifa_onalma=3.5, min_irtifa=8.0,
                     pullup_tepki=1.5, azami_aci=20.0, suzulme_siniri=None):
    """Başlangıçtan BAĞIMSIZ son yaklaşma profili.

    Durma noktası S: yerdeki hedefe 3B uzaklık = durma_mesafesi, irtifa = durma_irtifa → hedefin
    x_durma = sqrt(d² − h²) gerisinde. Alçalma hattı S'den geçer, eğimi dalis_acisi.
    Uçulabilir açı sınırı: PX4 konum+hız Offboard'da (AUTO_PATH) dikey hız setpoint'ini YOK SAYAR; irtifa TECS
    referansıyla izlenir ve referans min(FW_T_SINK_R_SP, FW_T_SINK_MAX) ile sınırlıdır (2026-11-10 kaynak
    incelemesi; uav1'de 2,0 m/s). İstenen açı bu sınırın alcalma_payi katını aşarsa aci_etkin'e KIRPILIR —
    hat izlenebilir kalsın (aksi halde uçak hattın üstünde kalır, 3B durma hiç tetiklenmez).
    irtifa_onalma [sn]: TECS izleme gecikmesi ≈ (1 − FW_T_HRATE_FF)·FW_T_ALT_TC = 0,7·5 = 3,5 sn; irtifa komutu
    hattın bu kadar ilerisinden okunur (komut_irtifa).
    suzulme_siniri [m/s]: uçağın dalışta GERÇEKTEN ulaşabildiği ortalama alçalma hızı (uçuşta ölçülür). PX4 sınırı
    4,0 m/s iken beş dalışta ölçülen ortalama 2,1–2,35 m/s (2026-11-10…12; TECS −4 m/s isterken uçak izleyemedi,
    hedef üstünde profilin 6–10 m üstünde kaldı, 3B durma ya kıl payı tetiklendi ya da hiç). Verilirse açı sınırı
    min(alcalma_siniri, suzulme_siniri) ile hesaplanır — hat UÇULABİLİR olsun, TECS kapalı çevrimde izleyebilsin."""
    nedenler = []
    if durma_irtifa >= durma_mesafesi:
        nedenler.append(f"durma-irtifa ({durma_irtifa}) ≥ durma-mesafesi ({durma_mesafesi}): 3B durma tanımsız")
        x_durma = 0.0
    else:
        x_durma = math.sqrt(durma_mesafesi ** 2 - durma_irtifa ** 2)
    etkin_sinir = alcalma_siniri if suzulme_siniri is None else min(alcalma_siniri, suzulme_siniri)
    aci_sinir = math.degrees(math.atan2(alcalma_payi * etkin_sinir, hiz))
    aci = min(dalis_acisi, aci_sinir, azami_aci)
    egim = math.tan(math.radians(aci))
    dalis_yatay = hat_uzunlugu - duz_giris - x_durma
    if dalis_yatay <= 0:
        nedenler.append("hat-uzunlugu, duz-giris + durma payından kısa")
        dalis_yatay = 0.0
    alcalma = hiz * egim
    giris = durma_irtifa + dalis_yatay * egim
    dip = durma_irtifa - alcalma * pullup_tepki          # pull-up tepki süresinde kaybedilen irtifa (tahmin)
    if dip < min_irtifa:
        nedenler.append(f"pull-up dip tahmini {dip:.1f} m < min-irtifa {min_irtifa}")
    # x_durma, giris_irtifa, dalis_yatay hesapta kullanılır → YUVARLANMAZ (profil sürekliliği; lora_dalis_test)
    return {"durma_mesafesi_m": durma_mesafesi, "durma_irtifa_m": durma_irtifa, "x_durma_m": x_durma,
            "aci_istenen_deg": dalis_acisi, "aci_sinir_deg": round(aci_sinir, 2), "aci_etkin_deg": round(aci, 2),
            "aci_kirpildi": aci < dalis_acisi - 1e-9, "egim": egim, "alcalma_m_s": round(alcalma, 2),
            "hat_uzunlugu_m": hat_uzunlugu, "duz_giris_m": duz_giris, "dalis_yatay_m": dalis_yatay,
            "dalis_irtifa_kaybi_m": round(dalis_yatay * egim, 1), "giris_irtifa_m": giris,
            "dalis_sn": round(dalis_yatay / hiz, 1) if hiz > 0 else math.inf, "hiz": hiz,
            "irtifa_onalma_sn": irtifa_onalma, "min_irtifa_m": min_irtifa, "pullup_dip_tahmin_m": round(dip, 1),
            "alcalma_siniri_etkin_m_s": etkin_sinir,
            "uygun": not nedenler, "nedenler": nedenler}


def hat_irtifa(s, geo, on_irtifa=None):
    """Hat boyu s'de profil irtifası [m]. s ≤ −L: giriş irtifası (on_irtifa verilirse — 'dogrudan' giriş —
    A'dan geriye aynı eğimle on_irtifa'ya kadar yükselen ön-alçalma); düz giriş; alçalma (S'den sonra da aynı
    eğimle sürer). Taban: min_irtifa (komut hiçbir zaman tabanın altına inmez)."""
    L, duz, gir = geo["hat_uzunlugu_m"], geo["duz_giris_m"], geo["giris_irtifa_m"]
    if s <= -L:
        h = gir if on_irtifa is None else min(on_irtifa, gir + (-L - s) * geo["egim"])
    elif s <= -L + duz:
        h = gir
    else:
        h = geo["durma_irtifa_m"] + (-geo["x_durma_m"] - s) * geo["egim"]
    return max(h, geo["min_irtifa_m"])


def komut_irtifa(s, geo, on_irtifa=None):
    """TECS gecikmesini karşılamak için hattın irtifa_onalma·hız ilerisinden okunan irtifa komutu."""
    return hat_irtifa(s + geo["hiz"] * geo["irtifa_onalma_sn"], geo, on_irtifa)


def dalis_engelleri(dN, dE, T, uav0_gecis_yonu=210.0, uav0_gecis_bitis=150.0, uav0_irtifa=60.0,
                    uav0_yaricap=80.0, uav0_pay=20.0, ayrim=40.0, direk_pay=40.0, dikey_pay=15.0, uav0_merkez=None):
    """Engel listesi, uav1 NED. Her engel: ad, n, e, yuk (tepe), r, pay_y (yatay), pay_d (dikey).
    Bir yol noktası (N, E, irtifa) engelle çakışır ⇔ irtifa < yuk + pay_d VE yatay uzaklık < r + pay_y.
    uav0: QR geçişinden sonra hedefin gecis_bitis m ilerisinde, gecis irtifasında Hold çemberine girer
    (qr_pass --heading/--end/--alt); çember bir silindir engel sayılır (yarıçap + konum belirsizliği payı,
    yatay ve dikey ayrım = iki araç arası en küçük mesafe kuralı, 40 m). uav0_yaricap ≤ 0 → uav0 engeli yok.
    uav0_merkez (uav1 NED) verilirse (2026-11-11, --uav0-kaynak canli) çember ÖN-HESAPLANMAZ: uav0'ın canlı
    ölçülen Hold merkezi ve uav0_irtifa (ölçülen) kullanılır; gecis_yonu / gecis_bitis yok sayılır."""
    out = [{"ad": ad, "n": n - dN, "e": e - dE, "yuk": yuk, "r": r, "pay_y": direk_pay, "pay_d": dikey_pay}
           for ad, n, e, yuk, r in ARENA_ENGELLER_UAV0]
    if uav0_yaricap > 0:
        d0, _ = yon_birim(uav0_gecis_yonu)
        mn, me = uav0_merkez if uav0_merkez is not None else (T[0] + uav0_gecis_bitis * d0[0], T[1] + uav0_gecis_bitis * d0[1])
        out.append({"ad": "uav0_bekleme", "n": mn, "e": me,
                    "yuk": uav0_irtifa, "r": uav0_yaricap + uav0_pay, "pay_y": ayrim, "pay_d": ayrim})
    return out


def yol_ihlalleri(noktalar, engeller):
    """noktalar: [(N, E, irtifa, etiket)]. Dönüş: (ihlaller [(etiket, engel adı, açık m)], en küçük açıklık
    {engel adı: m} — yalnızca dikeyde çakışan noktalar için; açıklık = yatay uzaklık − r − pay_y)."""
    ihlal, en_kucuk = [], {}
    for n, e, alt, etiket in noktalar:
        for g in engeller:
            if alt >= g["yuk"] + g["pay_d"]:
                continue
            acik = math.hypot(n - g["n"], e - g["e"]) - g["r"] - g["pay_y"]
            if acik < en_kucuk.get(g["ad"], math.inf):
                en_kucuk[g["ad"]] = acik
            if acik < 0 and (not ihlal or ihlal[-1][:2] != (etiket, g["ad"])):
                ihlal.append((etiket, g["ad"], round(acik, 1)))
    return ihlal, en_kucuk


def _parca(a, b, alt_a, alt_b, etiket, adim=5.0):
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    k = max(1, int(math.ceil(L / adim)))
    return [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k, alt_a + (alt_b - alt_a) * i / k, etiket)
            for i in range(k + 1)]


def _cember(c, R, alt, etiket, n=36):
    return [(c[0] + R * math.cos(2 * math.pi * i / n), c[1] + R * math.sin(2 * math.pi * i / n), alt, etiket)
            for i in range(n)]


def hat_noktalari(T, yon_deg, geo, yaricap=80.0, guvenli_irtifa=120.0, tirmanma_hizi=4.0, tirmanma_tol=5.0):
    """Hattın sabit noktaları (uav1 NED): A hizalanma, H hizalanma Hold merkezi (A'nın yaricap m sağı; PX4 Hold
    saat yönünde döner → rota ψ olduğunda uçak A'da, hattın üstünde — qr_pass deseni), D alçalma başı, S durma,
    C tırmanış sonu (Hold'un verileceği yer; tahmin)."""
    d, r = yon_birim(yon_deg)
    L = geo["hat_uzunlugu_m"]
    A = (T[0] - L * d[0], T[1] - L * d[1])
    H = (A[0] + yaricap * r[0], A[1] + yaricap * r[1])
    sD = -L + geo["duz_giris_m"]
    D = (T[0] + sD * d[0], T[1] + sD * d[1])
    S = (T[0] - geo["x_durma_m"] * d[0], T[1] - geo["x_durma_m"] * d[1])
    dip = max(geo["pullup_dip_tahmin_m"], geo["min_irtifa_m"])
    t_tir = max(guvenli_irtifa - tirmanma_tol - dip, 0.0) / max(tirmanma_hizi, 0.1)
    cikis = geo["hiz"] * (t_tir + 1.5)
    C = (S[0] + cikis * d[0], S[1] + cikis * d[1])
    return {"A": A, "H": H, "D": D, "S": S, "C": C, "cikis_m": cikis, "tirmanma_sn": t_tir, "dip": dip}


def sabit_yol(T, yon_deg, geo, yaricap=80.0, guvenli_irtifa=120.0, bas_irtifa=120.0, **kw):
    """Başlangıçtan bağımsız yol örnekleri: hizalanma çemberi (giriş irtifası … başlangıç irtifası arası tüm
    katmanlar — çemberde alçalınır), hat (A → S, profil irtifasında), tırmanış (S → C), son Hold çemberi."""
    hn = hat_noktalari(T, yon_deg, geo, yaricap, guvenli_irtifa, **kw)
    d, _ = yon_birim(yon_deg)
    pts = _cember(hn["H"], yaricap, min(geo["giris_irtifa_m"], bas_irtifa), "hizalanma çemberi")
    s0, s1 = -geo["hat_uzunlugu_m"], -geo["x_durma_m"]
    k = max(1, int(math.ceil((s1 - s0) / 5.0)))
    for i in range(k + 1):
        s = s0 + (s1 - s0) * i / k
        pts.append((T[0] + s * d[0], T[1] + s * d[1], hat_irtifa(s, geo), "hat"))
    pts += _parca(hn["S"], hn["C"], hn["dip"], guvenli_irtifa, "tırmanış")
    pts += _cember(hn["C"], yaricap, guvenli_irtifa, "son Hold çemberi")
    return pts, hn


def gecis_plani(bas, H, engeller, yaricap=80.0, merkez=(0.0, 0.0)):
    """Başlangıç (N, E, irtifa) → hizalanma Hold merkezi H geçişi, BAŞLANGIÇ İRTİFASINDA (alçalma H çemberinde
    yapılır → geçişte uav0 ile dikey ayrım korunur; direkler yine denetlenir).
    Dönüş: ara nokta listesi [(N, E)] (boş = düz yol) ya da None (güvenli yol yok). Düz yol açık değilse arena
    merkezi çevresindeki halkalardan iki bacağı da açık en kısa TEK ara nokta (qr_pass.plan_via deseni; ama
    burada son bacak da denetlenir ve bulunamazsa None döner — denetimsiz düz gidiş YOK)."""
    b, alt = (bas[0], bas[1]), bas[2]

    def acik(a, c):
        return not yol_ihlalleri(_parca(a, c, alt, alt, "geçiş"), engeller)[0]
    if acik(b, H):
        return []
    en_iyi = None
    for R in (250.0, 350.0, 450.0, 550.0):
        for k in range(36):
            a = math.radians(10 * k)
            w = (merkez[0] + R * math.cos(a), merkez[1] + R * math.sin(a))
            if yol_ihlalleri(_cember(w, yaricap, alt, "ara nokta çemberi"), engeller)[0]:
                continue                                 # ara noktada Hold çemberine girilebilir
            if acik(b, w) and acik(w, H):
                uz = math.dist(b, w) + math.dist(w, H)
                if en_iyi is None or uz < en_iyi[0]:
                    en_iyi = (uz, w)
    return None if en_iyi is None else [en_iyi[1]]


def giris_karari(bas, T, yon_deg, geo, donus_payi=150.0, yanal_esik=30.0):
    """'dogrudan': uçak zaten hattın uzantısında (yanal ≤ yanal_esik) ve A'nın, başlangıç irtifasından giriş
    irtifasına AYNI eğimle inmeye + dönüş payına yetecek kadar gerisinde → Hold çemberine dolanmadan hatta girer.
    Aksi halde 'hizalan' (A'daki Hold çemberi; yakın başlangıçta önce UZAKLAŞIR — mesafe 'ücretsiz' kısalmaz)."""
    s, x = hat_koordinat(bas[0], bas[1], T, yon_deg)
    on_mesafe = max(bas[2] - geo["giris_irtifa_m"], 0.0) / max(geo["egim"], 1e-6)
    gerekli = geo["hat_uzunlugu_m"] + on_mesafe + donus_payi
    if abs(x) <= yanal_esik and -s >= gerekli:
        return "dogrudan", {"s": round(s, 1), "x": round(x, 1), "gerekli_m": round(gerekli, 1)}
    return "hizalan", {"s": round(s, 1), "x": round(x, 1), "gerekli_m": round(gerekli, 1)}


def dalis_plani(bas, T, geo, engeller, tercih_yon=None, yaricap=80.0, guvenli_irtifa=120.0, tirmanma_hizi=4.0,
                tirmanma_tol=5.0, cember_alcalma=1.5, yon_adim=5.0, merkez=(0.0, 0.0)):
    """Tam plan. Yön: tercih (verilmezse uçağın GELİŞ yönü = başlangıç → hedef kerterizi); sabit yol + geçiş
    engel/ayrım açısından açık değilse en küçük sapmayla (±yon_adim) döndürülür. bas = (N, E, irtifa)."""
    yatay = math.hypot(T[0] - bas[0], T[1] - bas[1])
    gelis = math.degrees(math.atan2(T[1] - bas[1], T[0] - bas[0])) % 360.0 if yatay > 1.0 else 0.0
    tercih = gelis if tercih_yon is None else tercih_yon % 360.0
    plan = {"hedef": [round(T[0], 1), round(T[1], 1)], "baslangic_yatay_m": round(yatay, 1),
            "gelis_yonu_deg": round(gelis, 1), "tercih_yon_deg": round(tercih, 1), "geo": geo, "uygun": False}
    if not geo["uygun"]:
        plan["neden"] = "; ".join(geo["nedenler"])
        return plan
    adaylar = [0.0]
    for k in range(1, int(180 / yon_adim) + 1):
        adaylar += [k * yon_adim, -k * yon_adim]
    ilk_red = None
    for sapma in adaylar:
        if abs(sapma) > 180.0 or (sapma == -180.0):
            continue
        yon = (tercih + sapma) % 360.0
        kw = dict(yaricap=yaricap, guvenli_irtifa=guvenli_irtifa, tirmanma_hizi=tirmanma_hizi,
                  tirmanma_tol=tirmanma_tol)
        giris, gd = giris_karari(bas, T, yon, geo)
        pts, hn = sabit_yol(T, yon, geo, bas_irtifa=bas[2], **kw)
        if giris == "dogrudan":                          # çember yok; ön-alçalma hattı denetlenir
            pts = [q for q in pts if q[3] != "hizalanma çemberi"]
            d, _ = yon_birim(yon)
            k = max(1, int(math.ceil((-geo["hat_uzunlugu_m"] - gd["s"]) / 5.0)))
            for i in range(k + 1):
                s = gd["s"] + (-geo["hat_uzunlugu_m"] - gd["s"]) * i / k
                pts.append((T[0] + s * d[0], T[1] + s * d[1], hat_irtifa(s, geo, bas[2]), "ön-alçalma"))
        ihl, acik = yol_ihlalleri(pts, engeller)
        ara = [] if giris == "dogrudan" else gecis_plani(bas, hn["H"], engeller, yaricap, merkez)
        if ihl or ara is None:
            if ilk_red is None:
                ilk_red = (f"{ihl[0][0]} ↔ {ihl[0][1]} ({ihl[0][2]} m)" if ihl else "geçiş yolu yok")
            continue
        # süre tahmini
        if giris == "dogrudan":
            gecis_m, cember_sn = -gd["s"] - geo["hat_uzunlugu_m"], 0.0
        else:
            dur = [(bas[0], bas[1])] + ara + [hn["H"]]
            gecis_m = sum(math.dist(dur[i], dur[i + 1]) for i in range(len(dur) - 1))
            tur = 2 * math.pi * yaricap / geo["hiz"]
            cember_sn = max(max(bas[2] - geo["giris_irtifa_m"], 0.0) / cember_alcalma, 0.5 * tur)
        hat_sn = (geo["hat_uzunlugu_m"] - geo["x_durma_m"]) / geo["hiz"]
        toplam = gecis_m / geo["hiz"] + cember_sn + hat_sn + hn["tirmanma_sn"]
        plan.update({
            "uygun": True, "yon_deg": round(yon, 1), "yon_sapma_deg": sapma, "ilk_red": ilk_red,
            "giris": giris, "giris_detay": gd, "ara_noktalar": [[round(w[0], 1), round(w[1], 1)] for w in ara],
            "A": [round(v, 1) for v in hn["A"]], "H": [round(v, 1) for v in hn["H"]],
            "S": [round(v, 1) for v in hn["S"]], "C": [round(v, 1) for v in hn["C"]],
            "cikis_m": round(hn["cikis_m"], 1), "gecis_m": round(gecis_m, 1),
            "en_kucuk_aciklik_m": {k_: round(v, 1) for k_, v in sorted(acik.items(), key=lambda kv: kv[1])[:3]},
            "sure_sn": {"gecis": round(gecis_m / geo["hiz"], 1), "cember": round(cember_sn, 1),
                        "hat": round(hat_sn, 1), "dalis": geo["dalis_sn"],
                        "tirmanma": round(hn["tirmanma_sn"], 1), "toplam": round(toplam, 1)}})
        return plan
    plan["neden"] = f"hiçbir yön açık değil (ilk ret: {ilk_red})"
    return plan


def devralma_kosulu(s, x, rota_hata_deg, irtifa, geo, yanal_esik=20.0, irtifa_tol=5.0, dikey_hiz=None,
                    ust_tol=2.0, tirmanma_esik=0.5, alcalma_esik=-0.3):
    """Hizalanma çemberinden hatta devralma (qr_pass ölçütleri): rota hatası ∈ [−15°, +5°] (saat yönü dönüşte
    rota artar; komut gecikmesi için erken), |x| < yanal_esik, irtifa giriş irtifasında, uçak A çevresinde ve
    alçalma başından en az yarım düz-giriş geride. Dönüş: (uygun mu, neden).
    dikey_hiz (yukarı +, m/s) verilirse enerji durumu da denetlenir ("dikey"): uçak tırmanıyorsa (> tirmanma_esik)
    ya da giriş irtifasının ust_tol'den fazla üstünde olup alçalmıyorsa (> alcalma_esik) devralınmaz — çemberdeki
    alçalmanın taşma/toparlanma evresinde devralınan iki dalış (2026-11-12) alçalmaya 4,2–4,4 sn geç ve ~3 m
    yüksekten başladı. Bir sonraki turda yeniden denenir."""
    L, duz = geo["hat_uzunlugu_m"], geo["duz_giris_m"]
    if not -15.0 <= rota_hata_deg <= 5.0:
        return False, "rota"
    if abs(x) >= yanal_esik:
        return False, "yanal"
    if abs(irtifa - geo["giris_irtifa_m"]) >= irtifa_tol:
        return False, "irtifa"
    if not -(L + 60.0) <= s <= -(L - 0.5 * duz):
        return False, "konum"
    if dikey_hiz is not None and (dikey_hiz > tirmanma_esik or
                                  (irtifa - geo["giris_irtifa_m"] > ust_tol and dikey_hiz > alcalma_esik)):
        return False, "dikey"
    return True, ""


def durma_karari(s, x, irtifa, geo, yanal_sinir=40.0, alcalma_hizi=None):
    """Alçalma döngüsünün durma ölçütü. Dönüş: neden (str) ya da None. Öncelik: 3B durma mesafesi (asıl hedef);
    irtifa tabanı; öngörülü çökme hızı koruması (yüksek çökme hızında pull-up tepki süresinde taban altına sarkmayı
    önler); hedefin geçilmesi (ıskalama — uçak hattın üstünde kaldıysa 3B hiç tetiklenmez); hat dışı."""
    if math.sqrt(s * s + x * x + irtifa * irtifa) <= geo["durma_mesafesi_m"]:
        return "durma-mesafesi (3b)"
    if irtifa < geo["min_irtifa_m"]:
        return f"irtifa tabanı (<{geo['min_irtifa_m']})"
    if (alcalma_hizi is not None and alcalma_hizi > 0.0 and irtifa <= geo["durma_irtifa_m"] + 8.0
            and irtifa - alcalma_hizi * geo.get("pullup_tepki", 1.5) < geo["min_irtifa_m"]):
        return f"öngörülü irtifa koruması (dip tahmini <{geo['min_irtifa_m']})"
    if s >= 0.0:
        return "hedef geçildi (3B tetiklenmedi)"
    if s >= -geo["hat_uzunlugu_m"] and abs(x) > yanal_sinir:      # yalnız son hatta; ön-alçalmada hat yakalanıyor olabilir
        return f"hat dışı (|x| > {yanal_sinir:.0f} m)"
    return None


def dogrudan_kosulu(s, x, rota_hata_deg, irtifa, geo, yaricap=80.0, donus_payi=150.0):
    """'dogrudan' girişte Hold çemberinden hatta devralma. Hold'da rota rastgeledir; ters rotada devralınırsa uçak
    dönerken hattan açılır (2026-11-10 duman testi: 180° ters → 40 m'den fazla sapma). Koşul: rota hat yönüne
    ±30°, yanal ≤ Hold çapı + 10 m, ve A'ya kadar mevcut irtifadan giriş irtifasına inmeye + yarım dönüş payına
    yetecek mesafe. Dönüş: (uygun mu, neden)."""
    if abs(rota_hata_deg) > 30.0:
        return False, "rota"
    if abs(x) > 2.0 * yaricap + 10.0:
        return False, "yanal"
    on_mesafe = max(irtifa - geo["giris_irtifa_m"], 0.0) / max(geo["egim"], 1e-6)
    if -s < geo["hat_uzunlugu_m"] + on_mesafe + 0.5 * donus_payi:
        return False, "mesafe"
    return True, ""


def uav0_kapisi(p0, yol, c0, r0_payli, ayrim=40.0, uzak=200.0, uav0_tavan=100.0):
    """Devralma anında CANLI uav0 denetimi. p0 = uav0'ın (N, E) konumu (uav1 NED) ya da None; yol = kalan yol
    örnekleri [(N, E, irtifa, etiket)]; c0 = öngörülen uav0 Hold merkezi, r0_payli = yarıçap + pay.
    Geç ⇔ uav0 öngörülen çemberinde (plan zaten bu çemberi engel saydı) YA DA yolun uav0 tavanı altındaki her
    noktasına ≥ uzak. p0 yoksa (veri gelmiyor) geçilmez — bilinmeyen trafiğe doğru alçalma yok."""
    if p0 is None:
        return False, "uav0 konumu yok"
    if c0 is not None and math.hypot(p0[0] - c0[0], p0[1] - c0[1]) <= r0_payli:
        return True, "uav0 öngörülen Hold çemberinde"
    en_yakin = min((math.hypot(p0[0] - n, p0[1] - e) for n, e, alt, _ in yol if alt < uav0_tavan), default=math.inf)
    if en_yakin >= uzak:
        return True, f"uav0 yola {en_yakin:.0f} m"
    return False, f"uav0 çember dışında ve yola {en_yakin:.0f} m (< {uzak:.0f})"


def canli_trafik_acik(u0, u0_hiz, kalan_yol, yatay_min=150.0, dikey_min=40.0, on_tahmin_sn=12.0):
    """Anında kalkış kipinde (--uav0-kaynak aninda) dalış hattına girişten hemen önce CANLI 4B (3B + ileri öngörü)
    uav0 trafik denetimi. u0 = (N, E, irtifa) [uav1 NED] ya da None; u0_hiz = (vn, ve, vz_yukari) [m/s].
    uav0'ın anlık konumu ve [0, on_tahmin_sn] ileri izdüşümü kalan dalış + tırmanış yoluyla karşılaştırılır:
    uav0 tüm dalış/tırmanış tavanının en az dikey_min üstünde değilse (a0 < yol_tavan + dikey_min) yolun tüm
    izdüşümüne yatay uzaklığı ≥ yatay_min olmalı; ayrıca her durumda 3B uzaklık ≥ dikey_min olmalı."""
    if u0 is None:
        return False, "uav0 konumu yok"
    vn, ve, vz = (0.0, 0.0, 0.0) if u0_hiz is None else u0_hiz
    adimlar = (0.0, 3.0, 6.0, 9.0, float(on_tahmin_sn)) if on_tahmin_sn > 0 else (0.0,)
    yol_tavan = max((alt for _, _, alt, _ in kalan_yol), default=0.0)
    en_yatay, en_3b = math.inf, math.inf
    for dt in adimlar:
        n0, e0, a0 = u0[0] + vn * dt, u0[1] + ve * dt, u0[2] + vz * dt
        dikey_ayrik = a0 >= yol_tavan + dikey_min
        for n, e, alt, _ in kalan_yol:
            y = math.hypot(n0 - n, e0 - e)
            d = abs(a0 - alt)
            en_3b = min(en_3b, math.hypot(y, d))
            if not dikey_ayrik or d < dikey_min:
                en_yatay = min(en_yatay, y)
    if en_3b < dikey_min:
        return False, f"uav0 3B yakın ({en_3b:.0f} m < {dikey_min:.0f} m)"
    if en_yatay < yatay_min:
        return False, f"uav0 dalış koridorunda (yatay {en_yatay:.0f} m < {yatay_min:.0f} m)"
    if math.isinf(en_yatay):
        return True, f"uav0 dikey ayrık (3B ≥ {en_3b:.0f} m)"
    return True, f"uav0 koridor dışı (yatay ≥ {en_yatay:.0f} m, 3B ≥ {en_3b:.0f} m)"


def hedef_guncelle_uygun(konum, T_eski, T_yeni, yon_deg, geo, engeller, yol_kw, maks_kayma=25.0,
                         maks_yanal_fark=15.0, kilit_payi=30.0):
    """Anında kalkış sonrası yaklaşma sürerken gelen daha yüksek gözlem sayılı LoRa raporlarıyla hedef T'nin
    dalış kilidinden (s < −L − kilit_payi) önce güvenle güncellenebilirliğini sınar (ROS'suz, saf geometri).
    Dönüş: (uygun_mu, açıklama, yeni_hat_noktalari | None)."""
    kayma = math.hypot(T_yeni[0] - T_eski[0], T_yeni[1] - T_eski[1])
    if kayma < 0.05 or kayma > maks_kayma:
        return False, f"kayma sınır dışı ({kayma:.2f} m)", None
    s_eski, x_eski = hat_koordinat(konum[0], konum[1], T_eski, yon_deg)
    s_yeni, x_yeni = hat_koordinat(konum[0], konum[1], T_yeni, yon_deg)
    kilit_s = -geo["hat_uzunlugu_m"] - kilit_payi
    if s_eski >= kilit_s or s_yeni >= kilit_s:
        return False, f"dalış kilidi geçildi (s={s_eski:.0f} m)", None
    if abs(x_yeni - x_eski) > maks_yanal_fark:
        return False, f"yanal kayma büyük ({abs(x_yeni - x_eski):.1f} m > {maks_yanal_fark:.0f} m)", None
    pts, hn = sabit_yol(T_yeni, yon_deg, geo, bas_irtifa=yol_kw.get("guvenli_irtifa", 120.0), **yol_kw)
    pts_hat = [q for q in pts if q[3] != "hizalanma çemberi"]
    ihl, _ = yol_ihlalleri(pts_hat, engeller)
    if ihl:
        return False, f"engel ihlali: {ihl[0][0]} ↔ {ihl[0][1]}", None
    return True, f"kayma {kayma:.2f} m", hn


def yanal_duzeltme_degerlendir(T, yon_deg, T_cam, oku, geo, engeller, yol_kw,
                               maks=5.0, nobs_min=5, s95f_max=3.0, hedef_id=None):
    """Dalışın son fazında uav1'in KENDİ burun kamerası okumasından (geolocator füzyon tahmini; uav1 RAW EKF
    NED'inde — uçağın yerel konumuyla AYNI çerçeve) YANAL hat düzeltmesi. T_cam = (x_kuzey, y_dogu).

    Kestirim uçağın kendi pozundan türediği için EKF orijinindeki GNSS biası (b1) kapalı çevrimde söner: kaydırılmış
    hatta uçmak uçağı gerçek marker'a (± kameranın kendi hatası) götürür, b1'den bağımsız (Aşama 2 §4). Yalnız YANAL
    bileşen uygulanır — ıskalama Aşama 2'de neredeyse tümüyle dalış eksenine dikti; boyuna düzeltme doğrulanmış durma
    geometrisini/zamanlamasını bozardı. Dönüş: (kabul, hedef_yanal_kayma_m, neden).

    Kapılar: (1) içerik beklenen marker (hedef_id); (2) n_obs ≥ nobs_min; (3) s95_filter ≤ s95f_max — ortak GNSS
    biasını İÇEREN s95 DEĞİL, yalnız N ile küçülen filtre belirsizliği (ortak bias zaten kapalı çevrimde sönüyor,
    t1'de s95 6,3 m iken s95_filter 1,2–2,4 m ölçüldü); (4) kayma [−maks, +maks] kırpılır; (5) kaydırılmış hat arena
    engelleri + uav0 çemberi açısından yeniden denetlenir (hedef_guncelle_uygun ile aynı desen)."""
    if hedef_id is not None and hedef_id >= 0 and oku.get("icerik") not in (None, f"ARUCO-{hedef_id}"):
        return False, 0.0, f"içerik ({oku.get('icerik')})"
    n_obs = oku.get("n_obs") or 0
    if n_obs < nobs_min:
        return False, 0.0, f"n_obs {n_obs} < {nobs_min}"
    s95f = oku.get("s95f")
    if s95f is None or s95f > s95f_max:
        return False, 0.0, f"s95_filter {s95f} > {s95f_max}"
    _d, r = yon_birim(yon_deg)
    dy = (T_cam[0] - T[0]) * r[0] + (T_cam[1] - T[1]) * r[1]            # yanal bileşen (sağ +)
    hedef = max(-maks, min(maks, dy))
    T_shift = (T[0] + hedef * r[0], T[1] + hedef * r[1])
    pts, _hn = sabit_yol(T_shift, yon_deg, geo, bas_irtifa=yol_kw.get("guvenli_irtifa", 120.0), **yol_kw)
    ihl, _ = yol_ihlalleri([q for q in pts if q[3] != "hizalanma çemberi"], engeller)
    if ihl:
        return False, 0.0, f"engel ihlali ({ihl[0][0]} ↔ {ihl[0][1]})"
    return True, hedef, f"yanal {dy:+.2f}→{hedef:+.2f} m (n_obs={n_obs}, s95f={s95f:.2f})"


class Uav0Izleyici:
    """uav0'ın canlı konum geçmişinden (uav1 NED) KARARLI Hold çemberi kestirimi (ayrim.hold_tahmini).
    ekle() her yeni örnekte çağrılır; kararli() → {"merkez", "irtifa", "tur", "sure"} ya da None.
    Kararlı ⇔ kestirim en az `sure` sn boyunca kesintisiz "hold" (ya da yerde "duruyor") ve merkez ilk kestirimden
    ≤ `kayma` m oynamış. Tarama düğümü tespitten sonra hattı bitirip Hold'a geçer, sonra merkezi kaydırır —
    plan ancak bu oturduktan sonra kurulur."""

    def __init__(self, sure=8.0, kayma=25.0, yaricap=80.0):
        self.sure, self.kayma, self.yaricap = sure, kayma, yaricap
        self.gecmis = []
        self.ilk = None            # (t, merkez)
        self.son = None

    ORNEK_ARALIGI = 0.05   # [s] en sık örnek: 400 örnek ≥ 20 sn (2026-11-20: bekleme döngüsü spin_once ile ~100+ Hz
                           # dönünce 400 örnek < 4 sn kalıyor, hold_tahmini "geçmiş kısa" → uav1 240 sn sonra NO-GO)

    def ekle(self, t, n, e, irtifa, vn, ve):
        if self.gecmis and t - self.gecmis[-1][0] < self.ORNEK_ARALIGI:
            return
        self.gecmis.append((t, n, e, irtifa, vn, ve))
        del self.gecmis[:-400]
        d = ayrim_mod.hold_tahmini(self.gecmis, t, self.yaricap)
        self.son = d
        if d["tur"] not in ("hold", "duruyor"):
            self.ilk = None
            return
        if self.ilk is None or math.dist(self.ilk[1], d["merkez"]) > self.kayma or self.ilk[2] != d["tur"]:
            self.ilk = (t, d["merkez"], d["tur"])

    def kararli(self, t):
        if self.ilk is None or self.son is None or t - self.ilk[0] < self.sure or t - self.gecmis[-1][0] > 2.0:
            return None
        d = self.son
        return {"merkez": d["merkez"], "irtifa": d.get("irtifa_max", d["irtifa"]), "tur": d["tur"],
                "sure": round(t - self.ilk[0], 1)}


# ---- Uçuş düğümü (ROS) -----------------------------------------------------------------------------

def _log(msg):
    print(f"{time.strftime('%H:%M:%S')}  {msg}", flush=True)


def _dalis_akisi(args, c):
    """'dalis' profili uçuş akışı (c: _run_flight bağlamı). Akış:
      plan (NO-GO → uav1 Hold'da kalır) → [hizalan: Hold modunda DO_REPOSITION ile (ara nokta →) H, başlangıç
      irtifasında; H çemberinde giriş irtifasına alçal; rota/yanal/irtifa/RTF/uav0 kapısı] → OFFBOARD →
      hat (en yakın nokta + V·d, irtifa = komut_irtifa) → DUR (3B) → hat yönünde tırmanış → Hold.
    Hedef PLAN ANINDA kilitlenir (hat alçalma sırasında kaydırılmaz); sonraki role mesajları yalnızca kayma
    olarak loglanır. Abort düğüm içinde: alçalmada her abort = tırmanış + Hold."""
    node, nav, res, rclpy = c.node, c.nav, c.res, c.rclpy
    VC, VCA = c.VehicleCommand, c.VehicleCommandAck
    dN, dE = args.kaynak_fark_n, args.kaynak_fark_e
    R = args.loiter_yaricap
    def uav0_ne():
        m = node.pos0
        if m is None:
            return None
        p1 = node.pos
        if (p1 is not None and getattr(m, "xy_global", False) and getattr(p1, "xy_global", False)
                and math.isfinite(getattr(m, "ref_lat", math.nan)) and math.isfinite(getattr(p1, "ref_lat", math.nan))):
            import gorev_alani as ga
            la0, lo0 = ga.ne_to_latlon(m.x, m.y, m.ref_lat, m.ref_lon)
            n1, e1 = ga.latlon_to_ne(la0, lo0, p1.ref_lat, p1.ref_lon)
            return (n1, e1, -m.z)
        return (m.x - dN, m.y - dE, -m.z)

    def uav0_hiz():
        m = node.pos0
        return None if m is None else (float(getattr(m, "vx", 0.0)), float(getattr(m, "vy", 0.0)),
                                       -float(getattr(m, "vz", 0.0)))

    def komut(cmd, *params, timeout=1.0, tries=5):
        for _ in range(tries):
            node.ack.pop(cmd, None)
            node.pub_cmd.publish(c.make_vehicle_command(args.uav, node.ts(), cmd, *params))
            t = time.monotonic()
            while cmd not in node.ack and time.monotonic() - t < timeout:
                rclpy.spin_once(node, timeout_sec=0.05)
            if node.ack.get(cmd) == VCA.VEHICLE_CMD_RESULT_ACCEPTED:
                return True
        return False

    def reposition(n, e, alt):
        lat, lon = c.ne_to_latlon(n, e, node.pos.ref_lat, node.pos.ref_lon)
        return komut(VC.VEHICLE_CMD_DO_REPOSITION, -1.0, 1.0, 0.0, math.nan, lat, lon, node.pos.ref_alt + alt)

    def hold_bekle(kosul, asim, ad):
        """Hold modunda kosul() sağlanana kadar bekle. Dönüş: None (tamam) ya da neden."""
        t0 = time.monotonic(); nxt = t0
        while True:
            rclpy.spin_once(node, timeout_sec=0.1)
            nk = c.abort_nedeni_kritik()
            if nk:
                return f"abort: {nk}"
            if nav.fresh(2.0) and nav.nav != c.AUTO_LOITER:
                return f"abort: Hold dışı mod ({nav.name()})"
            if kosul():
                return None
            if time.monotonic() - t0 > asim:
                return f"zaman aşımı ({ad}, {asim:.0f} sn)"
            if time.monotonic() >= nxt:
                nxt += 5.0
                pp = node.pos
                _log(f"{ad}: ({pp.x:.0f}, {pp.y:.0f}, {-pp.z:.0f} m)")

    yer = getattr(args, "baslangic", "hava") == "yer"      # 2026-11-15: uav1 üste, yerde, disarmed bekler (yer_gorevi.py)
    yg = None
    if yer:
        import yer_gorevi as yg

    def no_go(neden, kod=3):
        _log(f"NO-GO: {neden} — uav1 {'YERDE, KALKMADI (disarmed)' if yer and not node.mode.flag_armed else 'Hold' + chr(39) + 'da bırakıldı'}")
        res["sonuc"] = "no-go" if kod == 3 else "abort"; res["neden"] = neden
        return kod

    if yer and args.yalniz_kalkis_inis:                    # Aşama 1: hedef / dalış yok
        eng0 = dalis_engelleri(dN, dE, (0.0, 0.0), uav0_yaricap=0.0, direk_pay=max(args.direk_pay, 45.0))
        return yg.yalniz_kalkis_inis(args, c, c.arac, eng0, _log)

    # uav0'ın yeri (2026-11-11): --uav0-kaynak canli → uav0'ın ölçülen KARARLI Hold çemberi beklenir, plan ona göre
    # kurulur (hangi şerit / yön / çıkış Hold'u olursa olsun). sabit → eski ön-hesap (qr_pass 210° hattı).
    # aninda (2026-12-15): ilk LoRa paketi geldiği anda yerde BEKLEMEDEN kalkış; havada dinamik rapor iyileştirme ve
    # dalış girişinde canlı 4B trafik ayrımı (canli_trafik_acik) uygulanır.
    aninda = args.uav0_kaynak == "aninda"
    uav0_statik_r = 0.0 if aninda else args.uav0_yaricap
    uav0_merkez, uav0_irtifa = None, args.uav0_irtifa
    if args.uav0_kaynak == "canli" and args.uav0_yaricap > 0:
        izl = Uav0Izleyici(args.uav0_hold_kararli, yaricap=args.uav0_yaricap)

        def uav0_oturdu():
            m = node.pos0
            if m is not None:
                u = uav0_ne()
                izl.ekle(time.monotonic(), u[0], u[1], u[2], m.vx, m.vy)
            return izl.kararli(time.monotonic()) is not None
        _log(f"uav0 canlı: kararlı Hold çemberi bekleniyor (≥ {args.uav0_hold_kararli:.0f} sn kararlı, en fazla "
             f"{args.uav0_bekleme_asimi:.0f} sn); uav1 Hold'da")
        hata = (yg.yerde_bekle(args, c, uav0_oturdu, args.uav0_bekleme_asimi, "uav0 Hold bekleniyor", _log) if yer
                else hold_bekle(uav0_oturdu, args.uav0_bekleme_asimi, "uav0 Hold bekleniyor"))
        if hata:
            son = izl.son["tur"] if izl.son else "veri yok"
            return no_go(f"uav0 kararlı Hold'a geçmedi ({hata}; son durum: {son})", 2 if hata.startswith("abort") else 3)
        k = izl.kararli(time.monotonic())
        uav0_merkez, uav0_irtifa = k["merkez"], k["irtifa"]
        res["uav0"] = {"kaynak": "canli", "tur": k["tur"], "merkez_uav1_ned": [round(v, 1) for v in uav0_merkez],
                       "irtifa_m": round(uav0_irtifa, 1), "bekleme_sn": round(time.monotonic() - c.tespit_t, 1)}
        _log(f"uav0 {k['tur']}: Hold merkezi (uav1 NED) ({uav0_merkez[0]:.0f}, {uav0_merkez[1]:.0f}), irtifa "
             f"{uav0_irtifa:.0f} m; tespitten {res['uav0']['bekleme_sn']:.0f} sn sonra — plan buna göre kuruluyor")
    elif aninda and args.uav0_yaricap > 0:
        res["uav0"] = {"kaynak": "aninda", "trafik_yatay_m": args.uav0_trafik_yatay, "ayrim_min_m": args.ayrim_min}
        _log(f"uav0 anında kip: LoRa mesajı alındı, yerde beklemeden kalkış planlanıyor "
             f"(havada canlı trafik ayrımı ≥ {args.uav0_trafik_yatay:.0f} m yatay / {args.ayrim_min:.0f} m dikey)")
    elif args.uav0_yaricap > 0:
        res["uav0"] = {"kaynak": "sabit", "gecis_yonu": args.uav0_gecis_yonu, "gecis_bitis": args.uav0_gecis_bitis}
    p = node.pos
    T = (node.hedef[0], node.hedef[1])
    geo = dalis_geometrisi(args.durma_mesafesi, args.durma_irtifa, args.dalis_acisi, args.hat_uzunlugu,
                           args.duz_giris, args.hiz, args.alcalma_siniri, args.alcalma_payi, args.irtifa_onalma,
                           args.min_irtifa, args.pullup_tepki, suzulme_siniri=args.suzulme_siniri)
    engeller = dalis_engelleri(dN, dE, T, args.uav0_gecis_yonu, args.uav0_gecis_bitis, uav0_irtifa,
                               uav0_statik_r, args.uav0_pay, args.ayrim_min, args.direk_pay, uav0_merkez=uav0_merkez)
    yol_kw = dict(yaricap=R, guvenli_irtifa=args.guvenli_irtifa, tirmanma_hizi=args.tirmanma_hizi,
                  tirmanma_tol=args.tirmanma_tol)
    desen = None
    if yer:
        # Plan KALKIŞTAN ÖNCE: doğrudan kerteriz (± sapma), direk payı ≥ 45 m, uav0 çıkış Hold'una 3B ≥ uav0-min-3b,
        # katılma mesafesi, dönüş rotası + iniş deseni. Uygun değilse uav1 hiç kalkmaz.
        engeller = dalis_engelleri(dN, dE, T, args.uav0_gecis_yonu, args.uav0_gecis_bitis, uav0_irtifa, uav0_statik_r,
                                   args.uav0_pay, args.ayrim_min, max(args.direk_pay, 45.0), uav0_merkez=uav0_merkez)
        u0e = next((g for g in engeller if g["ad"] == "uav0_bekleme"), None)
        desen = yg.inis_deseni(args.pist_yonu, args.td_uzaklik, args.inis_yaklasma, args.inis_giris_irtifa, R)
        plan = yg.yer_plani(T, geo, engeller, args.pist_yonu, args.kalkis_mesafe, args.kalkis_irtifa, args.kalkis_hizi,
                            uav0=None if u0e is None else {"merkez": (u0e["n"], u0e["e"]), "irtifa": u0e["yuk"]},
                            sapma_max=args.sapma_max, uav0_min=args.uav0_min_3b, merkez=(-dN, -dE), desen=desen,
                            desen_irtifa=args.inis_desen_irtifa, **yol_kw)
    else:
        plan = dalis_plani((p.x, p.y, -p.z), T, geo, engeller, args.yaklasma_yonu, merkez=(-dN, -dE), **yol_kw)
    res["profil"] = "dalis"
    res["plan"] = plan
    ilk_rap = getattr(node, "son_rapor", None)
    res["ilk_rapor"] = dict(ilk_rap) if isinstance(ilk_rap, dict) else None
    res["rapor"] = dict(ilk_rap) if isinstance(ilk_rap, dict) else ilk_rap     # --girdi paket: planda kullanılan son TargetReport + uav1 ref
    res["hedef_guncellemeleri"] = []
    _log(f"hedef (uav1 NED) ({T[0]:.1f}, {T[1]:.1f}); dalış planı {json.dumps(plan, ensure_ascii=False)}")
    if geo["aci_kirpildi"]:
        _log(f"UYARI: istenen dalış açısı {geo['aci_istenen_deg']}° → {geo['aci_etkin_deg']}° (alçalma sınırı "
             f"{geo['alcalma_siniri_etkin_m_s']} m/s = min(PX4 {args.alcalma_siniri}, süzülme {args.suzulme_siniri}) "
             f"× pay {args.alcalma_payi}, hız {args.hiz} m/s)")
    if not plan["uygun"]:
        _log(f"NO-GO: {plan.get('neden')} — uav1 {'YERDE, KALKMADI (disarmed)' if yer else 'Hold' + chr(39) + 'da bırakıldı'}")
        res["sonuc"] = "no-go"; res["neden"] = plan.get("neden")
        return 3
    if yer:
        ok_g, acik_g = yg.gorev_yukle(c.arac, yg.inis_gorevi(desen, c.ne_to_latlon, node.pos.ref_lat, node.pos.ref_lon))
        _log(f"iniş görevi yükleme: {'✔' if ok_g else '✘'} ({acik_g})")
        if not ok_g:
            return no_go(f"iniş görevi PX4'e yüklenemedi ({acik_g})")

    yon = plan["yon_deg"]
    d, _r = yon_birim(yon)
    H = (plan["H"][0], plan["H"][1])
    on_irtifa = -p.z if plan["giris"] == "dogrudan" else None
    c0 = next(((g["n"], g["e"]) for g in engeller if g["ad"] == "uav0_bekleme"), None)
    kalan_yol = [q for q in sabit_yol(T, yon, geo, bas_irtifa=-p.z, **yol_kw)[0] if q[3] in ("hat", "tırmanış")]
    guncelle_aktif = bool(getattr(args, "hedef_guncelle", None)
                          if getattr(args, "hedef_guncelle", None) is not None
                          else (aninda or getattr(args, "girdi", "json") == "paket"))
    hedef_kilitli = False

    def hedef_yenile(pp):
        nonlocal T, H, kalan_yol, hedef_kilitli
        if not guncelle_aktif or hedef_kilitli or node.hedef is None:
            return
        s_now, _ = hat_koordinat(pp.x, pp.y, T, yon)
        if s_now >= -geo["hat_uzunlugu_m"] - 30.0:
            hedef_kilitli = True
            return
        T_aday = (node.hedef[0], node.hedef[1])
        if math.hypot(T_aday[0] - T[0], T_aday[1] - T[1]) < 0.05:
            return
        sr = getattr(node, "son_rapor", None)
        eski_rap = res.get("rapor")
        if isinstance(sr, dict) and isinstance(eski_rap, dict) and sr.get("n_obs", 0) < eski_rap.get("n_obs", 0):
            return
        uyg, acik_g, hn_y = hedef_guncelle_uygun(
            (pp.x, pp.y), T, T_aday, yon, geo, engeller, yol_kw,
            maks_kayma=getattr(args, "hedef_guncelle_maks", 25.0))
        if not uyg:
            return
        don_y = None
        if yer and desen is not None:
            don_y = yg.donus_rotasi(hn_y["C"], yon, desen["Lc"], engeller, args.guvenli_irtifa, (-dN, -dE),
                                    lc_alt=desen["giris_irtifa_m"],
                                    son_bacak_alt=min(args.inis_desen_irtifa, args.guvenli_irtifa))
            if don_y is None:
                return
        kayma_m = round(math.hypot(T_aday[0] - T[0], T_aday[1] - T[1]), 2)
        T = T_aday
        H = (hn_y["H"][0], hn_y["H"][1])
        kalan_yol = [q for q in sabit_yol(T, yon, geo, bas_irtifa=max(-pp.z, geo["giris_irtifa_m"]), **yol_kw)[0]
                     if q[3] in ("hat", "tırmanış")]
        plan["hedef"] = [round(T[0], 1), round(T[1], 1)]
        for k_ in ("A", "H", "S", "C"):
            plan[k_] = [round(v, 1) for v in hn_y[k_]]
        if don_y is not None:
            plan["donus"] = don_y
        if isinstance(sr, dict):
            res["rapor"] = dict(sr)
        kayit_g = {"hedef": [round(T[0], 2), round(T[1], 2)], "kayma_m": kayma_m, "s_m": round(s_now, 1),
                   "n_obs": sr.get("n_obs") if isinstance(sr, dict) else None,
                   "sayac": sr.get("sayac") if isinstance(sr, dict) else None}
        res["hedef_guncellemeleri"].append(kayit_g)
        _log(f"HEDEF GÜNCELLENDİ: LoRa füzyon güncellemesi ({acik_g}, n_obs={kayit_g['n_obs']}) → "
             f"yeni hedef ({T[0]:.1f}, {T[1]:.1f})")

    # Dalışta uav1'in KENDİ kamera okumasıyla YANAL hat düzeltmesi (opsiyonel, 2026-12-23). Okuma uçağın kendi
    # pozundan türediğinden GNSS biası kapalı çevrimde söner (Aşama 2 §4); yalnız yanal bileşen uygulanır (boyuna
    # değil). Kalite kapısı + kırpma + engel/ayrım yeniden denetimi yanal_duzeltme_degerlendir'de; setpoint'te
    # yumuşatma (slew) ve durma kararına yaklaşınca dondurma burada. Kapalıyken (varsayılan) Td = T → birebir eski.
    yanal_aktif = getattr(args, "yanal_duzeltme", 0) == 1
    yanal_kayma = 0.0            # uygulanan yanal kayma [m] (sağ +)
    yanal_hedef = 0.0            # okumadan kabul edilen hedef kayma [m]
    yanal_son_okuma = -1
    yanal_dondu = False
    if yanal_aktif:
        res["yanal_duzeltme"] = {"aktif": True, "maks_m": args.yanal_duzeltme_maks, "nobs_min": args.yanal_duzeltme_nobs,
                                 "s95f_max": args.yanal_duzeltme_s95f, "guncellemeler": []}

    def yanal_guncelle(pp):
        """HAT döngüsünde her turda: durma kararına yaklaşıldıysa dondur; değilse yeni okumayı değerlendirip hedef
        yanal kaymayı ayarla; uygulanan kaymayı hedefe doğru yumuşat (slew). yanal_kayma'yı günceller."""
        nonlocal yanal_kayma, yanal_hedef, yanal_son_okuma, yanal_dondu
        if not yanal_aktif:
            return
        Td0 = (T[0] + yanal_kayma * _r[0], T[1] + yanal_kayma * _r[1])
        s0, x0 = hat_koordinat(pp.x, pp.y, Td0, yon)
        uz0 = math.sqrt(s0 * s0 + x0 * x0 + (-pp.z) ** 2)
        if uz0 <= geo["durma_mesafesi_m"] + args.yanal_duzeltme_dondur_pay:
            yanal_dondu = True
        oku = getattr(node, "son_okuma_duz", None)
        if not yanal_dondu and oku and oku.get("seq", -1) != yanal_son_okuma:
            yanal_son_okuma = oku["seq"]
            kabul, hedef_k, neden = yanal_duzeltme_degerlendir(
                T, yon, (oku["tN"], oku["tE"]), oku, geo, engeller, yol_kw,
                maks=args.yanal_duzeltme_maks, nobs_min=args.yanal_duzeltme_nobs,
                s95f_max=args.yanal_duzeltme_s95f, hedef_id=getattr(args, "hedef_id", -1))
            if kabul:
                yanal_hedef = hedef_k
                res["yanal_duzeltme"]["guncellemeler"].append(
                    {"s_m": round(s0, 1), "3b_m": round(uz0, 1), "hedef_kayma_m": round(hedef_k, 2),
                     "n_obs": oku.get("n_obs"), "s95f": oku.get("s95f")})
                _log(f"YANAL DÜZELTME: okuma (n_obs={oku.get('n_obs')}, s95f={oku.get('s95f')}) → "
                     f"hedef yanal kayma {hedef_k:+.2f} m [{neden}]")
        adim = args.yanal_duzeltme_hiz / c.LOOP_HZ
        yanal_kayma += max(-adim, min(adim, yanal_hedef - yanal_kayma))

    # A) HİZALANMA (Hold modunda; OFFBOARD yok)
    t_hiz = time.monotonic()
    if plan["giris"] == "hizalan":
        h0 = -p.z
        duraklar = [(w[0], w[1]) for w in plan["ara_noktalar"]] + [H]
        for i, w in enumerate(duraklar):
            son = i == len(duraklar) - 1
            if not reposition(w[0], w[1], h0):
                return no_go("DO_REPOSITION kabul edilmedi")
            _log(f"DO_REPOSITION → {'H' if son else 'ara nokta'} ({w[0]:.0f}, {w[1]:.0f}), {h0:.0f} m: kabul")

            def vardi(w=w, son=son):
                pp = node.pos
                if math.hypot(pp.x - w[0], pp.y - w[1]) > R + 40.0:
                    return False
                # ara noktadan H'ye bacak, uçağın GERÇEK konumundan yeniden denetlenir (açık olana dek çemberde bekle)
                return son or not yol_ihlalleri(_parca((pp.x, pp.y), H, -pp.z, -pp.z, "geçiş"), engeller)[0]
            hata = hold_bekle(vardi, args.gecis_asimi, "geçiş")
            if hata:
                return no_go(hata, 2 if hata.startswith("abort") else 3)
        if not reposition(H[0], H[1], geo["giris_irtifa_m"]):
            return no_go("DO_REPOSITION (giriş irtifası) kabul edilmedi")
        _log(f"H çemberinde giriş irtifasına alçalma: {h0:.0f} → {geo['giris_irtifa_m']:.0f} m")
    elif plan["giris"] == "yer":
        # A') YERDEN KALKIŞ: arm + pist kalkışı (komutla birlikte); kalkış irtifası geçilince doğrudan hatta katılma
        res["tespit_kalkis_komutu_sn"] = round(time.monotonic() - c.tespit_t, 2)
        _log(f"KALKIŞ KOMUTU: tespitten {res['tespit_kalkis_komutu_sn']:.1f} sn sonra; hat yönü {yon:.0f}° "
             f"(pist {args.pist_yonu:.0f}°, sapma {plan['yon_sapma_deg']:+.0f}°)")
        ok_k, _olc = yg.kalkis(args, c, c.arac, _log)
        if not ok_k:
            res["sonuc"] = "kalkis_basarisiz"; res["neden"] = _olc.get("hata")
            return 4
        t_hiz = time.monotonic()

    # B) DEVRALMA KAPISI (setpoint akışı başlar; Hold'da PX4 yok sayar)
    t_kapi = time.monotonic(); son_cmd = 0.0; nxt = t_kapi; deneme = 0; son_neden = ""
    asil_engel = ""             # geometri (rota/yanal/irtifa/konum) sağlanmışken geçişi durduran neden (RTF, uav0)
    while not node.offboard():
        rclpy.spin_once(node, timeout_sec=1.0 / c.LOOP_HZ)
        nk = c.abort_nedeni_kritik()
        if nk:
            return no_go(f"abort (kapı): {nk}", 2)
        pp = node.pos
        alt = -pp.z
        hedef_yenile(pp)
        s, x = hat_koordinat(pp.x, pp.y, T, yon)
        node.stream((T[0] + s * d[0], T[1] + s * d[1], -komut_irtifa(s, geo, on_irtifa)),
                    (args.hiz * d[0], args.hiz * d[1], 0.0))
        rota_hata = aci_farki(math.degrees(math.atan2(pp.vy, pp.vx)), yon)
        ok, son_neden = ((True, "") if plan["giris"] == "yer" else
                         dogrudan_kosulu(s, x, rota_hata, alt, geo, R) if plan["giris"] == "dogrudan"
                         else devralma_kosulu(s, x, rota_hata, alt, geo, dikey_hiz=-getattr(pp, "vz", 0.0)))
        if ok:
            rr = c.rtf_ort()
            if rr is not None and rr < args.rtf_min:
                ok, son_neden = False, f"RTF(5s) {rr:.3f} < {args.rtf_min}"
                asil_engel = son_neden
        if ok and args.uav0_yaricap > 0:
            u = uav0_ne()
            if aninda and plan["giris"] == "yer":
                # Kalkış sonrası üs çevresinde hemen OFFBOARD'a geçilir; yalnız yakın 3B çakışma önlenir, dalış
                # koridoru denetimi A noktasına yaklaşırken (s ≥ −L − 40 m) yapılır.
                if u is None:
                    ok, son_neden = False, "uav0 konumu yok"
                elif mesafe_3b(pp.x, pp.y, alt, u[0], u[1], u[2]) < max(args.ayrim_min, 80.0):
                    ok, son_neden = False, f"uav0 kalkış bölgesine yakın ({mesafe_3b(pp.x, pp.y, alt, u[0], u[1], u[2]):.0f} m)"
            else:
                ok, son_neden = uav0_kapisi(None if u is None else u[:2], kalan_yol, c0,
                                            args.uav0_yaricap + args.uav0_pay, args.ayrim_min)
            if not ok:
                asil_engel = son_neden
        now = time.monotonic()
        if ok and now - t_kapi >= 1.5 and now - son_cmd >= 1.0:
            son_cmd = now; deneme += 1
            node.pub_cmd.publish(c.make_vehicle_command(args.uav, node.ts(), VC.VEHICLE_CMD_DO_SET_MODE, 1.0, 6.0))
            _log(f"DO_SET_MODE → OFFBOARD (deneme {deneme}): s={s:+.0f} m, x={x:+.1f} m, rota hatası={rota_hata:+.1f}°, "
                 f"irtifa={alt:.1f} m")
        if now - t_kapi > args.hizalama_asimi:
            return no_go(f"hizalama zaman aşımı ({args.hizalama_asimi:.0f} sn; engel: {asil_engel or son_neden})")
        if now >= nxt:
            nxt += 5.0
            _log(f"hizalama: s={s:+.0f} m  x={x:+.1f} m  rota hatası={rota_hata:+.1f}°  irtifa={alt:.1f} m  "
                 f"bekleyen: {son_neden or '-'}")
    pp = node.pos
    s, x = hat_koordinat(pp.x, pp.y, T, yon)
    res["hizalama_sn"] = round(time.monotonic() - t_hiz, 1)
    res["tespit_hareket_sn"] = round(time.monotonic() - c.tespit_t, 2)
    res["devralma"] = {"s_m": round(s, 1), "x_m": round(x, 2), "irtifa_m": round(-pp.z, 1)}
    _log(f"OFFBOARD ✔ (hizalama {res['hizalama_sn']:.0f} sn): s={s:+.0f} m, x={x:+.1f} m, irtifa={-pp.z:.1f} m; "
         f"hat yönü {yon:.0f}°")

    # C) HAT: düz giriş + alçalma, 3B durma mesafesine kadar
    s_d0 = -geo["hat_uzunlugu_m"] + geo["duz_giris_m"]
    dalis_bas = None; neden = None; nxt = time.monotonic(); kayma_log = 0.0
    nxt0 = nxt
    en_buyuk_x = 0.0
    Td = T                      # kontrol hedefi (yanal düzeltme kapalıysa = T; HAT döngüsünde güncellenir)
    trafik_kapisi_gecildi = not (aninda and args.uav0_yaricap > 0)
    while True:
        rclpy.spin_once(node, timeout_sec=1.0 / c.LOOP_HZ)
        if not node.offboard():
            _log(f"ABORT: OFFBOARD kaybı (mod={c.control_mode_name(node.mode)})")
            res["sonuc"] = "abort"; res["neden"] = "OFFBOARD kaybı"; return 2
        pp = node.pos
        alt = -pp.z
        hedef_yenile(pp)
        yanal_guncelle(pp)
        Td = (T[0] + yanal_kayma * _r[0], T[1] + yanal_kayma * _r[1]) if yanal_aktif else T
        s, x = hat_koordinat(pp.x, pp.y, Td, yon)
        n = c.abort_nedeni()
        u = uav0_ne() if args.uav0_yaricap > 0 else None
        if not trafik_kapisi_gecildi and s >= -geo["hat_uzunlugu_m"] - 40.0:
            acik_tr, neden_tr = canli_trafik_acik(u, uav0_hiz(), kalan_yol, args.uav0_trafik_yatay, args.ayrim_min)
            if acik_tr:
                trafik_kapisi_gecildi = True
                res.setdefault("uav0", {})["trafik_kapisi"] = {"durum": "acik", "aciklama": neden_tr, "s_m": round(s, 1)}
                _log(f"TRAFİK KAPISI AÇIK (s={s:+.0f} m): {neden_tr}")
            else:
                # uav0 henüz dalış bölgesinden ayrılmadı: çarpışma / görev iptali yerine engelden uzak H bekleme
                # çemberinde güvenli irtifada tur at, koridor açılınca giriş irtifasına alçalıp dalışa devam et.
                bekleme_alt = max(geo["giris_irtifa_m"], 60.0)
                H_bekle, s_bekle = H, -geo["hat_uzunlugu_m"]
                for ek_geri in (0.0, 100.0, 200.0, 300.0):
                    sb = -geo["hat_uzunlugu_m"] - ek_geri
                    Ab = (T[0] + sb * d[0], T[1] + sb * d[1])
                    Hb = (Ab[0] + R * _r[0], Ab[1] + R * _r[1])
                    if (not yol_ihlalleri(_cember(Hb, R, bekleme_alt, "hizalanma çemberi"), engeller)[0]
                            and not yol_ihlalleri(_cember(Hb, R, geo["giris_irtifa_m"], "hizalanma çemberi"), engeller)[0]):
                        H_bekle, s_bekle = Hb, sb
                        break
                _log(f"TRAFİK BEKLEME (s={s:+.0f} m): {neden_tr} → H ({H_bekle[0]:.0f}, {H_bekle[1]:.0f}) @ {bekleme_alt:.0f} m çemberinde beklenecek")
                t_hb = time.monotonic(); son_hc = 0.0; hold_gec = False
                while time.monotonic() - t_hb < 10.0:
                    rclpy.spin_once(node, timeout_sec=1.0 / c.LOOP_HZ)
                    node.stream((T[0] + s * d[0], T[1] + s * d[1], -bekleme_alt), (args.hiz * d[0], args.hiz * d[1], 0.0))
                    if nav.nav == c.AUTO_LOITER and nav.fresh(1.5) and not node.offboard():
                        hold_gec = True; break
                    if time.monotonic() - son_hc >= 0.5:
                        son_hc = time.monotonic()
                        node.pub_cmd.publish(c.make_vehicle_command(args.uav, node.ts(), VC.VEHICLE_CMD_DO_SET_MODE, 1.0, 4.0, 3.0))
                if not hold_gec or not reposition(H_bekle[0], H_bekle[1], bekleme_alt):
                    return no_go("trafik bekleme Hold'una geçilemedi", 2)
                hata_tr = hold_bekle(lambda: canli_trafik_acik(uav0_ne(), uav0_hiz(), kalan_yol,
                                                               args.uav0_trafik_yatay, args.ayrim_min)[0],
                                     args.uav0_bekleme_asimi, "uav0 koridor boşaltma bekleniyor")
                if hata_tr:
                    return no_go(f"uav0 koridoru boşaltmadı ({hata_tr})", 2 if hata_tr.startswith("abort") else 3)
                if not reposition(H_bekle[0], H_bekle[1], geo["giris_irtifa_m"]):
                    return no_go("DO_REPOSITION (trafik sonrası giriş irtifası) kabul edilmedi")
                s_fark = s_bekle + geo["hat_uzunlugu_m"]
                t_k2 = time.monotonic(); son_c2 = 0.0
                while not node.offboard():
                    rclpy.spin_once(node, timeout_sec=1.0 / c.LOOP_HZ)
                    nk2 = c.abort_nedeni_kritik()
                    if nk2:
                        return no_go(f"abort (trafik sonrası kapı): {nk2}", 2)
                    pp2 = node.pos; alt2 = -pp2.z
                    s2, x2 = hat_koordinat(pp2.x, pp2.y, T, yon)
                    node.stream((T[0] + s2 * d[0], T[1] + s2 * d[1], -komut_irtifa(s2, geo, None)),
                                (args.hiz * d[0], args.hiz * d[1], 0.0))
                    rh2 = aci_farki(math.degrees(math.atan2(pp2.vy, pp2.vx)), yon)
                    ok2, _ = devralma_kosulu(s2 - s_fark, x2, rh2, alt2, geo, dikey_hiz=-getattr(pp2, "vz", 0.0))
                    if ok2:
                        ok2, _ = canli_trafik_acik(uav0_ne(), uav0_hiz(), kalan_yol, args.uav0_trafik_yatay, args.ayrim_min)
                    now2 = time.monotonic()
                    if ok2 and now2 - son_c2 >= 1.0:
                        son_c2 = now2
                        node.pub_cmd.publish(c.make_vehicle_command(args.uav, node.ts(), VC.VEHICLE_CMD_DO_SET_MODE, 1.0, 6.0))
                    if now2 - t_k2 > args.hizalama_asimi:
                        return no_go("trafik sonrası hizalama zaman aşımı")
                on_irtifa = None
                trafik_kapisi_gecildi = True
                res.setdefault("uav0", {})["trafik_kapisi"] = {"durum": "bekledi_ve_acildi"}
                continue
        if n is None and u is not None and mesafe_3b(pp.x, pp.y, alt, u[0], u[1], u[2]) < args.ayrim_min:
            n = f"uav0 ayrımı < {args.ayrim_min:.0f} m"
        if n:
            _log(f"ABORT (hat): {n} → tırmanış"); res["sonuc"] = "abort"; res["neden"] = n
            neden = f"abort: {n}"; break
        neden = durma_karari(s, x, alt, geo, alcalma_hizi=getattr(pp, "vz", None))
        if neden:
            break
        if dalis_bas is None and s >= s_d0:
            dalis_bas = (s, alt, time.monotonic())
        if "hat_girisi" not in res and s >= -geo["hat_uzunlugu_m"]:
            res["hat_girisi"] = {"s_m": round(s, 1), "yanal_m": round(x, 2), "irtifa_m": round(alt, 1),
                                 "rota_hatasi_deg": round(aci_farki(math.degrees(math.atan2(pp.vy, pp.vx)), yon), 1),
                                 "yer_hizi_m_s": round(math.hypot(pp.vx, pp.vy), 1),
                                 "devralmadan_sn": round(time.monotonic() - nxt0, 1)}
            _log(f"HAT GİRİŞİ (A): yanal {x:+.1f} m, irtifa {alt:.1f} m (giriş {geo['giris_irtifa_m']:.1f}), "
                 f"rota hatası {res['hat_girisi']['rota_hatasi_deg']:+.1f}°")
        if s >= s_d0:
            en_buyuk_x = max(en_buyuk_x, abs(x))
        node.stream((Td[0] + s * d[0], Td[1] + s * d[1], -komut_irtifa(s, geo, on_irtifa)),
                    (args.hiz * d[0], args.hiz * d[1], 0.0))
        kayma = math.hypot(node.hedef[0] - T[0], node.hedef[1] - T[1])
        if kayma > 10.0 and kayma - kayma_log > 5.0:
            kayma_log = kayma
            _log(f"UYARI: role hedefi plandan {kayma:.1f} m kaydı (hat kilitli, değiştirilmedi)")
        if time.monotonic() >= nxt:
            nxt += 1.0
            _log(f"hat: s={s:+7.1f} m  x={x:+5.1f} m  irtifa={alt:5.1f} m (profil {hat_irtifa(s, geo, on_irtifa):5.1f})  "
                 f"3B={math.sqrt(s*s + x*x + alt*alt):6.1f} m  yer_hızı={math.hypot(pp.vx, pp.vy):4.1f}  vz={-pp.vz:+.1f} m/s")
    res["durma_nedeni"] = neden
    res["durma"] = {"3b_m": round(math.sqrt(s * s + x * x + alt * alt), 2), "yatay_m": round(math.hypot(s, x), 2),
                    "irtifa_m": round(alt, 2), "s_m": round(s, 1), "x_m": round(x, 2)}
    # Gazebo gerçek pozuyla ölçüm için ham veri (degerlendir_tam.py): karar anının sim zamanı (PX4 timestamp =
    # gz sim saati, UXRCE_DDS_SYNCT=0), PX4'ün o andaki kendi konumu ve hedef olarak kullandığı kestirim — hepsi
    # uav1'in KENDİ EKF NED'inde; ref_lat/lon/alt o çerçevenin orijini.
    res["durma"]["t_sim"] = round(pp.timestamp / 1e6, 3) if getattr(pp, "timestamp", 0) else None
    res["durma"]["px4_ned"] = [round(pp.x, 3), round(pp.y, 3), round(alt, 3)]
    res["durma"]["hedef_ned"] = ([round(node.hedef[0], 3), round(node.hedef[1], 3)]
                                 if getattr(node, "hedef", None) else None)
    res["durma"]["ref_latlon_alt"] = ([pp.ref_lat, pp.ref_lon, pp.ref_alt]
                                      if getattr(pp, "xy_global", False) and math.isfinite(pp.ref_lat) else None)
    if yanal_aktif:
        # Kontrol hedefi = LoRa hedefi (hedef_ned) + uygulanan yanal kayma. Gerçek ıskalama degerlendir_tam'da
        # px4_ned ↔ gercek_poz'dan ölçülür (hedeften bağımsız); bu alanlar kaymayı açıklamak için.
        res["durma"]["hedef_ctrl_ned"] = [round(Td[0], 3), round(Td[1], 3)]
        res["durma"]["yanal_kayma_m"] = round(yanal_kayma, 2)
    if dalis_bas and s - dalis_bas[0] > 1.0:
        res["dalis"] = {"olculen_aci_deg": round(math.degrees(math.atan2(dalis_bas[1] - alt, s - dalis_bas[0])), 1),
                        "irtifa_kaybi_m": round(dalis_bas[1] - alt, 1), "sure_sn": round(time.monotonic() - dalis_bas[2], 1),
                        "en_buyuk_yanal_m": round(en_buyuk_x, 1)}
    _log(f"DURDU: 3B {res['durma']['3b_m']:.1f} m, yatay {res['durma']['yatay_m']:.1f} m, irtifa {alt:.1f} m "
         f"(neden {neden}); dalış {res.get('dalis')}; tırmanış → {args.guvenli_irtifa:.0f} m")

    # D) TIRMANIŞ: hat yönünde (denetlenmiş çıkış yolu), z = −guvenli
    t_pu = time.monotonic(); dip = alt
    while -node.pos.z < args.guvenli_irtifa - args.tirmanma_tol:
        rclpy.spin_once(node, timeout_sec=1.0 / c.LOOP_HZ)
        if not node.offboard():
            _log(f"ABORT: OFFBOARD kaybı (tırmanış, mod={c.control_mode_name(node.mode)})")
            res["sonuc"] = "abort"; res["neden"] = "OFFBOARD kaybı (tırmanış)"; return 2
        pp = node.pos
        dip = min(dip, -pp.z)
        s, _x = hat_koordinat(pp.x, pp.y, Td, yon)
        node.stream((Td[0] + (s + 200.0) * d[0], Td[1] + (s + 200.0) * d[1], -args.guvenli_irtifa),
                    (args.hiz * d[0], args.hiz * d[1], 0.0))
        if time.monotonic() - t_pu > args.tirmanma_asimi:
            _log(f"UYARI: {args.tirmanma_asimi:.0f} sn'de güvenli irtifaya ulaşılamadı (irtifa {-pp.z:.1f})")
            break
    res["dip_irtifa_m"] = round(dip, 2)
    res["yukselis_irtifa_m"] = round(-node.pos.z, 1)
    res["tirmanma_sn"] = round(time.monotonic() - t_pu, 1)
    _log(f"tırmanış tamam: irtifa {-node.pos.z:.1f} m ({res['tirmanma_sn']:.1f} sn), dip {dip:.1f} m; Hold veriliyor")

    if yer and res.get("sonuc") != "abort":
        # E') ÜSSE DÖNÜŞ + İNİŞ (yer_gorevi): denetlenmiş dönüş rotası → PX4 görev inişi → disarm
        res["tespit_tirmanis_sonu_sn"] = round(time.monotonic() - c.tespit_t, 1)
        return yg.donus_inis(args, c, c.arac, plan, T, yon, _log)

    # E) HOLD (DO_SET_MODE AUTO_LOITER), nav_state doğrula; akış mod değişene kadar sürer
    hold_ok, last_cmd, t_hold = False, 0.0, time.monotonic()
    while time.monotonic() - t_hold < 10.0:
        rclpy.spin_once(node, timeout_sec=1.0 / c.LOOP_HZ)
        pp = node.pos
        s, _x = hat_koordinat(pp.x, pp.y, Td, yon)
        node.stream((Td[0] + (s + 200.0) * d[0], Td[1] + (s + 200.0) * d[1], -args.guvenli_irtifa),
                    (args.hiz * d[0], args.hiz * d[1], 0.0))
        ack = node.ack.get(VC.VEHICLE_CMD_DO_SET_MODE)
        if (ack == VCA.VEHICLE_CMD_RESULT_ACCEPTED and node.mode and node.mode.flag_control_auto_enabled
                and not node.mode.flag_control_offboard_enabled and nav.nav == c.AUTO_LOITER and nav.fresh(1.5)):
            hold_ok = True; break
        if time.monotonic() - last_cmd >= 0.5:
            last_cmd = time.monotonic()
            node.ack.pop(VC.VEHICLE_CMD_DO_SET_MODE, None)
            node.pub_cmd.publish(c.make_vehicle_command(args.uav, node.ts(), VC.VEHICLE_CMD_DO_SET_MODE, 1.0, 4.0, 3.0))
    res["nav_bitis"] = nav.name()
    res["hold"] = hold_ok
    res["toplam_manevra_sn"] = round(time.monotonic() - c.tespit_t, 1)
    if "sonuc" not in res:
        res["sonuc"] = "tamam" if hold_ok else "hold_dogrulanamadi"
    _log(f"Hold: {'✔ nav_state=AUTO_LOITER' if hold_ok else '✘ doğrulanamadı'} (nav_bitis {nav.name()}); "
         f"toplam manevra {res['toplam_manevra_sn']:.1f} sn")
    return 0 if hold_ok else 4


def _run_flight(args):
    import collections
    import types
    import rclpy
    from px4_msgs.msg import (OffboardControlMode, TrajectorySetpoint, VehicleCommand, VehicleCommandAck,
                              VehicleControlMode, VehicleLandDetected, VehicleLocalPosition)
    from rclpy.node import Node
    from v2_orbit_mission import (NAN3, PX4_QOS, SENSOR_QOS, control_mode_name, get_fmu_prefix, make_vehicle_command,
                                  ne_to_latlon)
    from nav_izleyici import AUTO_LOITER, AUTO_RTL, OFFBOARD, NavIzleyici
    from std_msgs.msg import String
    GzNode = None                  # gerçek kipte gerçek zaman çarpanı (RTF) denetimi yok: rtf_ort() None döner
    if not ortam.gercek():
        try:
            from gz.transport13 import Node as GzNode
            from gz.msgs10.world_stats_pb2 import WorldStatistics
        except ImportError:
            GzNode = None

    pre = get_fmu_prefix(args.uav)
    LOOP_HZ = 20

    class Yaklasma(Node):
        def __init__(self):
            super().__init__(f"lora_yaklasma_uav{args.uav}")
            self.mode = self.pos = None
            self.landed = None
            self.ack = {}
            self.pub_ocm = self.create_publisher(OffboardControlMode, f"{pre}/in/offboard_control_mode", PX4_QOS)
            self.pub_sp = self.create_publisher(TrajectorySetpoint, f"{pre}/in/trajectory_setpoint", PX4_QOS)
            self.pub_cmd = self.create_publisher(VehicleCommand, f"{pre}/in/vehicle_command", PX4_QOS)
            self.create_subscription(VehicleControlMode, f"{pre}/out/vehicle_control_mode",
                                     lambda m: setattr(self, "mode", m), SENSOR_QOS)
            self.create_subscription(VehicleLocalPosition, f"{pre}/out/vehicle_local_position_v1",
                                     self.on_pos, SENSOR_QOS)
            self.create_subscription(VehicleLandDetected, f"{pre}/out/vehicle_land_detected",
                                     lambda m: setattr(self, "landed", m.landed), SENSOR_QOS)
            self.create_subscription(VehicleCommandAck, f"{pre}/out/vehicle_command_ack_v1",
                                     lambda m: self.ack.__setitem__(m.command, m.result), SENSOR_QOS)
            # Hedef uav0 NED'de; kendi ad alanından dinle (/hedef_konum_role küresel)
            self.hedef = None            # (tN_uav1, tE_uav1)
            self.hedef_sayac = 0
            # Kendi EKF origin'indeki GNSS biasının giderilmesi (ölçülmüş kalkış noktasıyla). PX4 yerel konumu
            # origin'e göre biassızdır, ama hedefin enlem/boylamı yerel çerçeveye ÇEVRİLİRKEN bias origin
            # üzerinden girer → dalış, gerçek marker'ı b1 kadar ıskalar (ıskalama = rapor hatası − b1).
            self.home_corr = None        # kabul edilen (en son) kestirim
            self._hc_aday = None         # biriken aday pencere
            self._hc_n = 0               # kaç kez yenilendi
            self._HC = None
            if args.home_latlon:
                sys.path.insert(0, os.path.expanduser(os.environ.get("BAPP", "~/bapp")))
                from bap_geo.home_ref import HomeOriginCorrector
                self._HC = HomeOriginCorrector
            self.son_mesaj_t = None
            # Kamikaze kamerası okuması (bapp aruco_geolocator uav1 örneği, /bap/uav1/okuma JSON): dalış hedefini
            # DEĞİŞTİRMEZ; kare başına kayıt + özet (res["okuma"]): ilk/son okuma anında 3B mesafe, kenar px, kendi
            # kestirimi (uav1 NED'ine çevrilmiş) ile dalış hedefi farkı.
            self.okuma = {"n": 0, "ilk": None, "son": None, "kenar_max_px": 0.0}
            self.son_okuma_duz = None    # yanal düzeltme tüketicisi için son okuma (füzyon tahmini + kalite)
            self.create_subscription(String, args.okuma_konu, self.on_okuma, 20)
            if args.girdi == "paket":
                # bapp TargetReport (24 bayt, LoRa yükü): enlem/boylam → uav1'in KENDİ EKF origin'i (ref_lat/lon,
                # vehicle_local_position) ile yerel NED. --kaynak-fark-n/-e hedef zincirinde kullanılmaz.
                from std_msgs.msg import UInt8MultiArray
                sys.path.insert(0, os.path.expanduser(os.environ.get("BAPP", "~/bapp")))
                from bap_geo.pipeline import TargetReport
                self._TargetReport = TargetReport
                self.son_rapor = None
                self.create_subscription(UInt8MultiArray, args.paket_konu, self.on_paket, 50)
            else:
                self.create_subscription(String, "/hedef_konum_role", self.on_role, 50)
            # dalis profili: uav0 konumu (canlı ayrım denetimi); uav0 yerel NED'inde gelir
            self.pos0 = None
            self.uav0_ayrim_min = None
            if args.profil == "dalis" and args.uav0_yaricap > 0:
                self.create_subscription(VehicleLocalPosition, f"{get_fmu_prefix(0)}/out/vehicle_local_position_v1",
                                         self.on_pos0, SENSOR_QOS)

        def on_pos0(self, m):
            self.pos0 = m
            p1 = self.pos
            if p1 is None or self.landed is not False:
                return
            if (getattr(m, "xy_global", False) and getattr(p1, "xy_global", False)
                    and math.isfinite(getattr(m, "ref_lat", math.nan)) and math.isfinite(getattr(p1, "ref_lat", math.nan))):
                import gorev_alani as ga
                la0, lo0 = ga.ne_to_latlon(m.x, m.y, m.ref_lat, m.ref_lon)
                n0, e0 = ga.latlon_to_ne(la0, lo0, p1.ref_lat, p1.ref_lon)
            else:
                n0, e0 = m.x - args.kaynak_fark_n, m.y - args.kaynak_fark_e
            yat = math.hypot(p1.x - n0, p1.y - e0)
            dik = abs((-p1.z) - (-m.z))
            d3 = math.hypot(yat, dik)
            if self.uav0_ayrim_min is None or d3 < self.uav0_ayrim_min["3b_m"]:
                self.uav0_ayrim_min = {"3b_m": round(d3, 1), "yatay_m": round(yat, 1), "dikey_m": round(dik, 1),
                                       "uav1_irtifa_m": round(-p1.z, 1), "uav0_irtifa_m": round(-m.z, 1)}

        def on_role(self, msg):
            try:
                d = json.loads(msg.data)
                xk = d.get("ort_x_kuzey", d.get("x_kuzey"))
                yd = d.get("ort_y_dogu", d.get("y_dogu"))
                if xk is None or yd is None:
                    return
            except (ValueError, TypeError):
                return
            self.hedef = uav1_hedef(float(xk), float(yd), args.kaynak_fark_n, args.kaynak_fark_e)
            self.hedef_sayac += 1
            self.son_mesaj_t = time.monotonic()

        def on_pos(self, m):
            self.pos = m
            # Bias kestirimi araç YERDE durdukça YENİLENİR (kalkışta donar). Tek seferlik kestirim bu görevde
            # yetmiyor: PX4 EKF origin'i açılıştan sonra yeniden kurulabiliyor ve GNSS biasının gezinen bileşeni
            # (Gauss–Markov, τ ~300 s) dakikalar içinde değişiyor; uav1 ise LoRa paketini pistte ~3 dk bekliyor.
            # Kalkışa en yakın pencere, dalış anındaki biasla en ilintili olanıdır.
            if self._HC is None or self.landed is False:
                return
            if self._hc_aday is None:
                self._hc_aday = self._HC(*args.home_latlon, rest_s=args.home_pencere)
            if self._hc_aday.add(m.timestamp / 1e6, m.x, m.y, m.vx, m.vy, m.ref_lat, m.ref_lon, bool(m.xy_global)):
                onceki = self.home_corr.bias_ne if self.home_corr is not None else None
                self.home_corr, self._hc_aday = self._hc_aday, None
                self._hc_n += 1
                d = (math.hypot(self.home_corr.bias_ne[0] - onceki[0], self.home_corr.bias_ne[1] - onceki[1])
                     if onceki else None)
                if onceki is None or d > 0.25 or self._hc_n % 20 == 0:
                    _log(f"kalkış noktası düzeltmesi #{self._hc_n}: {self.home_corr.note}"
                         + (f" (öncekine göre {d:.2f} m)" if d is not None else ""))

        def ref_duzeltilmis(self, p):
            """Hedefin enlem/boylamını yerel NED'e çevirirken kullanılacak origin: düzeltme hazırsa origin − bias."""
            hc = self.home_corr
            if hc is None or not hc.ready:
                return p.ref_lat, p.ref_lon
            return hc.corrected_ref(p.ref_lat, p.ref_lon)

        def on_paket(self, msg):
            data = bytes(msg.data)
            if len(data) != self._TargetReport.SIZE:
                return
            rep = self._TargetReport.unpack(data)
            if args.hedef_id >= 0 and rep.marker_id != args.hedef_id:
                return
            p = self.pos
            if p is None or not p.xy_global or not math.isfinite(p.ref_lat):
                return                                  # kendi global referansı yoksa çeviremez
            ref_la, ref_lo = self.ref_duzeltilmis(p)
            ned, cov = rep.to_local_ned(ref_la, ref_lo, p.ref_alt)
            self.hedef = (float(ned[0]), float(ned[1]))
            self.son_rapor = {"marker_id": rep.marker_id, "lat": rep.lat_deg, "lon": rep.lon_deg,
                              "sigma_n": rep.sigma_n_m, "sigma_e": rep.sigma_e_m, "n_obs": rep.n_obs,
                              "t_px4_ms": rep.t_px4_ms, "uav1_n": self.hedef[0], "uav1_e": self.hedef[1],
                              "uav1_ref": [p.ref_lat, p.ref_lon, p.ref_alt], "sayac": self.hedef_sayac + 1,
                              "ref_duzeltildi": (ref_la, ref_lo) != (p.ref_lat, p.ref_lon),
                              "home_bias_ne_m": (list(self.home_corr.bias_ne)
                                                 if self.home_corr is not None and self.home_corr.ready else None)}
            self.hedef_sayac += 1
            self.son_mesaj_t = time.monotonic()
            if self.hedef_sayac == 1 or self.hedef_sayac % 10 == 0:
                _log(f"rapor #{self.hedef_sayac}: id {rep.marker_id} ({rep.lat_deg:.7f}, {rep.lon_deg:.7f}) "
                     f"σ {rep.sigma_n_m:.2f}/{rep.sigma_e_m:.2f} m n={rep.n_obs} → uav1 NED "
                     f"({self.hedef[0]:.1f}, {self.hedef[1]:.1f})")

        def on_okuma(self, msg):
            try:
                d = json.loads(msg.data)
            except ValueError:
                return
            p = self.pos
            if p is None or self.hedef is None:
                return
            tN, tE = self.hedef
            r3 = math.sqrt((p.x - tN) ** 2 + (p.y - tE) ** 2 + p.z ** 2)
            ok = self.okuma
            ok["n"] += 1
            ok["kenar_max_px"] = max(ok["kenar_max_px"], float(d.get("kenar_px", 0.0)))
            # okumanın kendi kestirimi uav1 EKF NED'inde (geolocator geo_ref = uav1 EKF origin'i)
            kay = {"t_sim": d.get("damga_sim"), "mesafe_3b_m": round(r3, 1), "irtifa_m": round(-p.z, 1),
                   "kenar_px": d.get("kenar_px"), "id": d.get("icerik"),
                   "kestirim_hedef_farki_m": round(math.hypot(d["x_kuzey"] - tN, d["y_dogu"] - tE), 2),
                   "n_obs": d.get("n_obs")}
            if ok["ilk"] is None:
                ok["ilk"] = kay
                _log(f"KAMİKAZE OKUDU: {d.get('icerik')} — hedefe 3B {r3:.0f} m, irtifa {-p.z:.0f} m, "
                     f"kenar {d.get('kenar_px')} px; kendi kestirimi dalış hedefinden {kay['kestirim_hedef_farki_m']} m")
            ok["son"] = kay
            # Yanal düzeltme tüketicisi için (dalış akışı okur; özet davranışı değiştirmez): füzyon tahmini uav1
            # RAW EKF NED'inde + kalite. s95_filter = ortak GNSS biası HARİÇ filtre σ (kapalı çevrimde kullanılacak).
            try:
                self.son_okuma_duz = {"tN": float(d["x_kuzey"]), "tE": float(d["y_dogu"]),
                                      "n_obs": d.get("n_obs"), "s95f": d.get("s95_filter"),
                                      "icerik": d.get("icerik"), "t_sim": d.get("damga_sim"), "seq": ok["n"]}
            except (KeyError, TypeError, ValueError):
                pass

        def okuma_ozet(self):
            return dict(self.okuma)

        def ts(self):
            return int(self.get_clock().now().nanoseconds / 1000)

        def offboard(self):
            return bool(self.mode and self.mode.flag_control_offboard_enabled)

        def stream(self, position, velocity):
            ocm = OffboardControlMode(); ocm.timestamp = self.ts(); ocm.position = True
            self.pub_ocm.publish(ocm)
            sp = TrajectorySetpoint(); sp.timestamp = self.ts()
            sp.position = [float(v) for v in position]; sp.velocity = [float(v) for v in velocity]
            sp.acceleration = NAN3; sp.jerk = NAN3; sp.yaw = math.nan; sp.yawspeed = math.nan
            self.pub_sp.publish(sp)

    rclpy.init()
    node = Yaklasma()
    nav = NavIzleyici(args.uav)
    yer = args.profil == "dalis" and args.baslangic == "yer"
    arac = None
    # RTF: ETKİN RTF = 5 sn pencere boyunca sim_time Δ / real_time Δ. Anlık real_time_factor örneklerinin
    # ortalaması ağır yükte güvenilmez (abonelik kayıplı/asenkron; 2026-10-31: ortalama ~0,69 okurken etkin
    # RTF 0,945 idi; duraklama sonrası yakalama tepeleri 2,8–3,3). sim ve real aynı stats mesajından gelir,
    # pencere mesaj içindeki real_time ile kesilir (teslim gecikmesinden bağımsız).
    stats_win = collections.deque(maxlen=200)      # (varış monotonic, sim, real)
    if GzNode is not None:
        gzn = GzNode()

        def on_stats(m):
            stats_win.append((time.monotonic(), m.sim_time.sec + m.sim_time.nsec * 1e-9,
                              m.real_time.sec + m.real_time.nsec * 1e-9))
        gzn.subscribe(WorldStatistics, "/world/default/stats", on_stats)

    def rtf_ort():
        # veri bayatsa (>5 sn mesaj yok) ya da pencere <2 sn gerçek zaman ise None (abort tetiklemez)
        if len(stats_win) < 3 or time.monotonic() - stats_win[-1][0] > 5.0:
            return None
        son = stats_win[-1]
        win = [s for s in stats_win if son[2] - s[2] <= 5.0]
        if len(win) < 3 or son[2] - win[0][2] < 2.0:
            return None
        return (son[1] - win[0][1]) / (son[2] - win[0][2])

    res = {"uav": args.uav, "baslangic": time.strftime("%H:%M:%S"), "durma_mesafesi_m": args.durma_mesafesi,
           "guvenli_irtifa_m": args.guvenli_irtifa, "yaklasma_irtifa_m": args.yaklasma_irtifa, "hiz": args.hiz}
    sonuc_kod = 1
    try:
        nav.wait_first(8.0)
        if yer:
            # YERDEN KALKIŞ (2026-11-15): uav1 üste, yerde, disarmed. Bu düğüm uav1'in GCS kalp atışını ve MAVLink
            # bağlantısını (mavlink_takeoff.Vehicle) kendisi tutar; parametreleri yazar; kalkış komutunu kendisi verir.
            import mavlink_takeoff as mt
            import yer_gorevi as yg
            arac = mt.Vehicle(args.uav)
            if not arac.heartbeat_seen.wait(15):
                _log("HATA: 15 sn içinde uav1 MAVLink kalp atışı gelmedi (14541 başka süreçte mi?)"); return 1
            if not yg.parametreleri_yaz(arac, args.uav, _log):
                return 1
            t_ready = time.monotonic(); next_r = t_ready
            while True:
                rclpy.spin_once(node, timeout_sec=0.2)
                if os.path.exists(args.abort_file):
                    _log("abort-file — hazırlık beklenirken durduruldu"); return 2
                p = node.pos
                if p and node.mode and not node.mode.flag_armed and node.landed and abs(p.z) < 2.0 and p.xy_valid:
                    break
                if time.monotonic() - t_ready > args.hazir_asimi:
                    _log(f"HATA: uav1 {args.hazir_asimi:.0f} sn içinde 'yerde, disarmed, konum geçerli' olmadı "
                         f"(arm={node.mode.flag_armed if node.mode else '?'}, yerde={node.landed})"); return 1
                if time.monotonic() >= next_r:
                    next_r += 10.0
                    _log(f"uav1 yerde hazır bekleniyor (arm={node.mode.flag_armed if node.mode else '?'}, yerde={node.landed})")
            _log(f"uav1 ÜSTE HAZIR: yerde, disarmed, yerel ({p.x:.1f}, {p.y:.1f}); üs uav0 çerçevesinde "
                 f"({args.kaynak_fark_n:.0f}, {args.kaynak_fark_e:.0f}), pist yönü {args.pist_yonu:.0f}°; "
                 f"rota {math.degrees(p.heading):.0f}°")
            res["baslangic"] = "yer"
            res["us"] = {"n": args.kaynak_fark_n, "e": args.kaynak_fark_e, "pist_yonu_deg": args.pist_yonu,
                         "heading_deg": round(math.degrees(p.heading), 1)}
            if args.yaw_denetimi and not yg.sim_yaw_uygun(args.pist_yonu):
                _log(f"HATA: --pist-yonu {args.pist_yonu:.0f}° — SİMÜLATÖR KISITI: advanced_plane aerodinamiği yalnız "
                     f"{yg.SIM_PIST_YONU:.0f}° (gz yaw 0) pistte çalışıyor; başka yönde uçak kalkamıyor "
                     f"(2026-11-16 teşhisi). Denemek için --yaw-denetimi 0."); return 1
            if abs(aci_farki(math.degrees(p.heading), args.pist_yonu)) > 10.0:
                _log(f"HATA: araç yönü ({math.degrees(p.heading):.0f}°) pist yönünden ({args.pist_yonu:.0f}°) > 10° farklı — "
                     f"UAV1_POSE yaw ile --pist-yonu uyuşmuyor"); return 1
        # uav1 HAZIR olana kadar bekle (launch'ta YAKLASMA=1 ile düğüm uav1 kalkışından önce başlayabilir):
        # arm + havada (irtifa ≥ 30) + AUTO_LOITER. Çıkmaz, bekler (hazir-asimi'ye kadar).
        t_ready = time.monotonic()
        next_r = t_ready
        while not yer:
            rclpy.spin_once(node, timeout_sec=0.2)
            if os.path.exists(args.abort_file):
                _log("abort-file — hazırlık beklenirken durduruldu"); return 2
            p = node.pos
            if (p and node.mode and node.mode.flag_armed and not node.landed
                    and -p.z >= 30 and nav.nav == AUTO_LOITER):
                break
            alt_r = (-p.z) if p else 0.0
            if time.monotonic() - t_ready > args.hazir_asimi:
                _log(f"HATA: uav1 {args.hazir_asimi:.0f} sn içinde hazır olmadı "
                     f"(arm={node.mode.flag_armed if node.mode else '?'}, "
                     f"irtifa={alt_r:.1f}, nav={nav.name()})"); return 1
            if time.monotonic() >= next_r:
                next_r += 10.0
                _log(f"uav1 hazır bekleniyor (arm={node.mode.flag_armed if node.mode else '?'}, "
                     f"irtifa={(-p.z if p else 0):.0f} m, nav={nav.name()})")
        if yer and getattr(args, "baslat_dosya", None):
            # 2026-11-24 görev demosu: kamikaze, keşif İHA indikten ve disarm olduktan SONRA kalkar. Orkestratör
            # dosyayı oluşturana dek yerde, disarmed beklenir; bu sürede gelen raporlar node.hedef'i günceller.
            _log(f"kalkış izni bekleniyor: {args.baslat_dosya} (keşif İHA inişi); raporlar bu sürede de alınıyor")
            t_izin = time.monotonic(); nxt_izin = t_izin
            while not os.path.exists(args.baslat_dosya):
                rclpy.spin_once(node, timeout_sec=0.2)
                if os.path.exists(args.abort_file):
                    _log("abort-file — kalkış izni beklenirken durduruldu (uav1 YERDE, KALKMADI)"); return 2
                if node.mode is not None and node.mode.flag_armed:
                    _log("HATA: kalkış izni beklenirken uav1 beklenmedik biçimde arm oldu"); return 2
                if time.monotonic() - t_izin > args.baslat_asimi:
                    _log(f"HATA: {args.baslat_asimi:.0f} sn içinde kalkış izni gelmedi — uav1 YERDE, KALKMADI"); return 1
                if time.monotonic() >= nxt_izin:
                    nxt_izin += 30.0
                    _log(f"kalkış izni bekleniyor (uav1 yerde, disarmed; {node.hedef_sayac} rapor alındı)")
            _log(f"KALKIŞ İZNİ alındı ({args.baslat_dosya}); şimdiye dek {node.hedef_sayac} rapor")
        p = node.pos
        if yer and args.hedef is not None:              # bilinen hedef (uav0 NED) — role beklenmez (Aşama 2)
            node.hedef = uav1_hedef(args.hedef[0], args.hedef[1], args.kaynak_fark_n, args.kaynak_fark_e)
            node.hedef_sayac = args.esik_mesaj
            _log(f"hedef komut satırından: uav0 NED ({args.hedef[0]:.1f}, {args.hedef[1]:.1f})")
        elif yer and args.yalniz_kalkis_inis:
            node.hedef_sayac = args.esik_mesaj
        else:
            _log(f"uav1 {'üste (yerde)' if yer else f'hazır: ({p.x:.0f}, {p.y:.0f}, {-p.z:.0f} m) Hold'}; "
                 f"/hedef_konum_role bekleniyor (eşik {args.esik_mesaj} mesaj)")
        res["baslangic_konum"] = {"n": round(p.x, 1), "e": round(p.y, 1), "irtifa": round(-p.z, 1)}

        # 1) Hedef mesajı bekle
        t = time.monotonic()
        while node.hedef_sayac < args.esik_mesaj:
            rclpy.spin_once(node, timeout_sec=0.1)
            if os.path.exists(args.abort_file):
                _log("abort-file — beklerken durduruldu"); return 2
            if time.monotonic() - t > args.bekleme_asimi:
                _log(f"HATA: {args.bekleme_asimi:.0f} sn içinde /hedef_konum_role gelmedi"); return 1
        tespit_t = time.monotonic()
        res["tespit_bekleme_sn"] = round(tespit_t - t, 2)
        hc = getattr(node, "home_corr", None)
        self_n = getattr(node, "_hc_n", 0)
        if hc is not None:
            res["home_ref"] = {"home_latlon": list(args.home_latlon), "hazir": hc.ready, "yenileme": self_n,
                               "bias_ne_m": list(hc.bias_ne) if hc.ready else None,
                               "ekf_origin": list(hc.ref_used) if hc.ready else None, "not": hc.note}
            _log(f"home_ref: {'hazır' if hc.ready else 'HAZIR DEĞİL'} ({self_n} yenileme) — "
                 f"{hc.note or 'yerde örnek birikmedi'}")
        elif args.home_latlon:
            res["home_ref"] = {"home_latlon": list(args.home_latlon), "hazir": False, "yenileme": 0,
                               "bias_ne_m": None, "ekf_origin": None,
                               "not": "yerde geçerli küresel referanslı örnek birikmedi (havada başlangıç?)"}
            _log("home_ref: HAZIR DEĞİL — yerde örnek birikmedi, hedef HAM origin'le çevriliyor")
        if args.profil == "duz":
            plan = yaklasma_plani((p.x, p.y, -p.z), node.hedef[0], node.hedef[1], args.yaklasma_irtifa,
                                  args.durma_mesafesi, args.guvenli_irtifa, args.hiz, mesafe_turu=args.mesafe_turu)
            res["plan"] = plan
            _log(f"hedef (uav1 NED) ({node.hedef[0]:.1f}, {node.hedef[1]:.1f}); plan {json.dumps(plan, ensure_ascii=False)}")

        # 2) OFFBOARD'a geç (önce setpoint akışı)
        def abort_nedeni_kritik():
            if os.path.exists(args.abort_file):
                return "abort-file"
            if nav.nav == AUTO_RTL:
                return "failsafe/RTL (nav_state)"
            if node.landed:
                return "iniş algılandı"
            return None

        def abort_nedeni():
            n = abort_nedeni_kritik()
            if n:
                return n
            r = rtf_ort()
            if r is not None and r < args.rtf_min:
                return f"RTF(5s) {r:.3f} < {args.rtf_min}"
            return None

        if args.profil == "dalis":
            p = node.pos            # plan, hedefin geldiği andaki konumdan
            sonuc_kod = _dalis_akisi(args, types.SimpleNamespace(
                node=node, nav=nav, res=res, rclpy=rclpy, LOOP_HZ=LOOP_HZ, tespit_t=tespit_t, rtf_ort=rtf_ort,
                abort_nedeni=abort_nedeni, abort_nedeni_kritik=abort_nedeni_kritik, AUTO_LOITER=AUTO_LOITER,
                VehicleCommand=VehicleCommand, VehicleCommandAck=VehicleCommandAck,
                make_vehicle_command=make_vehicle_command, ne_to_latlon=ne_to_latlon,
                control_mode_name=control_mode_name, arac=arac))
            return sonuc_kod

        # Devralma anında (role mesajı geldiğinde) RTF'nin tek seferlik overflight çukuruna (uav0 kamera+arena
        # merkezi geçişi) denk gelmesi abort'a yol açıyordu (2026-10-31). Hedefi kilitleyip (node.hedef zaten
        # her yeni role mesajıyla güncelleniyor) RTF(5s) ortalaması --rtf-min'i geçene kadar bekle; yalnızca
        # --devralma-bekleme sn içinde toparlanmazsa gerçek abort.
        engaged = None
        rtf_latch_t0 = None
        t = time.monotonic()
        sonraki_komut = t + 1.0
        while engaged is None:
            rclpy.spin_once(node, timeout_sec=1.0 / LOOP_HZ)
            nk = abort_nedeni_kritik()
            if nk:
                _log(f"ABORT (hazırlık): {nk}"); res["sonuc"] = "abort"; res["neden"] = nk; return 2
            r = rtf_ort()
            if r is not None and r < args.rtf_min:
                if rtf_latch_t0 is None:
                    rtf_latch_t0 = time.monotonic()
                    _log(f"RTF(5s) {r:.3f} < {args.rtf_min} — hedef kilitlendi, toparlanma bekleniyor "
                         f"(en fazla {args.devralma_bekleme:.0f} sn)")
                elif time.monotonic() - rtf_latch_t0 > args.devralma_bekleme:
                    n = (f"RTF latch zaman aşımı ({args.devralma_bekleme:.0f} sn), "
                         f"RTF(5s) {r:.3f} < {args.rtf_min}")
                    _log(f"ABORT (hazırlık): {n}"); res["sonuc"] = "abort"; res["neden"] = n
                    res["rtf_latch_bekleme_sn"] = round(time.monotonic() - rtf_latch_t0, 1)
                    return 2
            elif rtf_latch_t0 is not None:
                _log(f"RTF(5s) {r:.3f} ≥ {args.rtf_min} — toparlandı, devralmaya devam "
                     f"({time.monotonic() - rtf_latch_t0:.1f} sn beklendi)")
                res["rtf_latch_bekleme_sn"] = round(time.monotonic() - rtf_latch_t0, 1)
                rtf_latch_t0 = None
            p = node.pos
            dirn, dire = node.hedef[0] - p.x, node.hedef[1] - p.y
            L = math.hypot(dirn, dire) or 1.0
            node.stream((node.hedef[0], node.hedef[1], -args.yaklasma_irtifa),
                        (args.hiz * dirn / L, args.hiz * dire / L, 0.0))
            if node.offboard():
                engaged = time.monotonic(); break
            # 1 sn setpoint akışından sonra, saniyede bir DO_SET_MODE(OFFBOARD). Eski koşul
            # (e > 1 + int(e)) hiç doğru olmuyordu → komut hiç gönderilmiyordu (2026-11-01).
            if time.monotonic() >= sonraki_komut:
                sonraki_komut = time.monotonic() + 1.0
                ack = node.ack.pop(VehicleCommand.VEHICLE_CMD_DO_SET_MODE, None)
                if ack is not None:
                    _log(f"DO_SET_MODE ack sonucu={ack} (0=kabul)")
                node.pub_cmd.publish(make_vehicle_command(args.uav, node.ts(),
                                     VehicleCommand.VEHICLE_CMD_DO_SET_MODE, 1.0, 6.0))
            if time.monotonic() - t > args.engage_asimi:
                _log("HATA: OFFBOARD'a geçilemedi"); return 1
        res["tespit_hareket_sn"] = round(engaged - tespit_t, 2)
        _log(f"OFFBOARD ✔ (tespitten {res['tespit_hareket_sn']:.1f} sn sonra); yaklaşma başlıyor")

        # 3) YAKLAŞMA
        d3b0 = mesafe_3b(p.x, p.y, -p.z, node.hedef[0], node.hedef[1])
        next_log = time.monotonic()
        durdu = False
        while not durdu:
            rclpy.spin_once(node, timeout_sec=1.0 / LOOP_HZ)
            if not node.offboard():
                _log(f"ABORT: OFFBOARD kaybı (mod={control_mode_name(node.mode)})")
                res["sonuc"] = "abort"; res["neden"] = "OFFBOARD kaybı"; return 2
            n = abort_nedeni()
            if n:
                _log(f"ABORT (yaklaşma): {n}"); res["sonuc"] = "abort"; res["neden"] = n
                break
            p = node.pos
            alt = -p.z
            # mesaj zaman aşımı: ekstrapolasyon yok, son hedefe devam; 2× → dur
            yas = (time.monotonic() - node.son_mesaj_t) if node.son_mesaj_t else 0.0
            za = zaman_asimi(args)
            if yas > 2 * za:
                _log(f"role {yas:.1f} s gelmedi (2×{za}) → dur, Hold")
                res["durma_nedeni"] = "role zaman aşımı"; durdu = True; break
            dirn, dire = node.hedef[0] - p.x, node.hedef[1] - p.y
            L = math.hypot(dirn, dire) or 1.0
            node.stream((node.hedef[0], node.hedef[1], -args.yaklasma_irtifa),
                        (args.hiz * dirn / L, args.hiz * dire / L, 0.0))
            yatay_m = math.hypot(dirn, dire)
            d3b = mesafe_3b(p.x, p.y, alt, node.hedef[0], node.hedef[1])
            d_stop = yatay_m if args.mesafe_turu == "yatay" else d3b
            if d_stop < args.durma_mesafesi:
                res["durma_nedeni"] = f"durma-mesafesi ({args.mesafe_turu})"; durdu = True
            elif alt < args.min_irtifa:
                res["durma_nedeni"] = f"irtifa tabanı (<{args.min_irtifa})"; durdu = True
            if time.monotonic() >= next_log:
                next_log += 1.0
                _log(f"yaklaşma: 3B={d3b:6.1f} m  yatay={math.hypot(dirn,dire):6.1f} m  irtifa={alt:5.1f} m  "
                     f"yer_hızı={math.hypot(p.vx,p.vy):4.1f} m/s  role_yaşı={yas:.1f} s")
        p = node.pos
        durma_3b = mesafe_3b(p.x, p.y, -p.z, node.hedef[0], node.hedef[1])
        res["durma"] = {"3b_m": round(durma_3b, 2), "yatay_m": round(math.hypot(p.x-node.hedef[0], p.y-node.hedef[1]), 2),
                        "irtifa_m": round(-p.z, 2)}
        res["kapanan_mesafe_m"] = round(d3b0 - durma_3b, 1)
        _log(f"DURDU: 3B {durma_3b:.1f} m, yatay {res['durma']['yatay_m']:.1f} m, irtifa {-p.z:.1f} m "
             f"(neden {res.get('durma_nedeni')}); pull-up → {args.guvenli_irtifa:.0f} m")

        # 4) PULL-UP: güvenli irtifaya tırman (ileri hız, z = −guvenli)
        t_pu = time.monotonic()
        while -node.pos.z < args.guvenli_irtifa - 5.0:
            rclpy.spin_once(node, timeout_sec=1.0 / LOOP_HZ)
            if not node.offboard():
                _log(f"ABORT: OFFBOARD kaybı (pull-up, mod={control_mode_name(node.mode)})")
                res["sonuc"] = "abort"; res["neden"] = "OFFBOARD kaybı (pull-up)"; return 2
            p = node.pos
            v = math.hypot(p.vx, p.vy) or 1.0
            node.stream((p.x + 200.0 * p.vx / v, p.y + 200.0 * p.vy / v, -args.guvenli_irtifa),
                        (args.hiz * p.vx / v, args.hiz * p.vy / v, 0.0))
            if time.monotonic() - t_pu > args.tirmanma_asimi:
                _log(f"UYARI: {args.tirmanma_asimi:.0f} sn'de güvenli irtifaya ulaşılamadı (irtifa {-p.z:.1f})")
                break
        res["yukselis_irtifa_m"] = round(-node.pos.z, 1)
        res["tirmanma_sn"] = round(time.monotonic() - t_pu, 1)
        _log(f"pull-up tamam: irtifa {-node.pos.z:.1f} m ({res['tirmanma_sn']:.1f} sn); Hold veriliyor")

        # 5) HOLD (DO_SET_MODE AUTO_LOITER), nav_state doğrula; akış mod değişene kadar sürer
        hold_ok, last_cmd, t_hold = False, 0.0, time.monotonic()
        while time.monotonic() - t_hold < 10.0:
            rclpy.spin_once(node, timeout_sec=1.0 / LOOP_HZ)
            p = node.pos
            v = math.hypot(p.vx, p.vy) or 1.0
            node.stream((p.x + 200.0 * p.vx / v, p.y + 200.0 * p.vy / v, -args.guvenli_irtifa),
                        (args.hiz * p.vx / v, args.hiz * p.vy / v, 0.0))
            ack = node.ack.get(VehicleCommand.VEHICLE_CMD_DO_SET_MODE)
            if (ack == VehicleCommandAck.VEHICLE_CMD_RESULT_ACCEPTED and node.mode
                    and node.mode.flag_control_auto_enabled and not node.mode.flag_control_offboard_enabled
                    and nav.nav == AUTO_LOITER and nav.fresh(1.5)):
                hold_ok = True; break
            if time.monotonic() - last_cmd >= 0.5:
                last_cmd = time.monotonic()
                node.ack.pop(VehicleCommand.VEHICLE_CMD_DO_SET_MODE, None)
                node.pub_cmd.publish(make_vehicle_command(args.uav, node.ts(),
                                     VehicleCommand.VEHICLE_CMD_DO_SET_MODE, 1.0, 4.0, 3.0))
        res["nav_bitis"] = nav.name()
        res["hold"] = hold_ok
        res["toplam_manevra_sn"] = round(time.monotonic() - tespit_t, 1)
        if "sonuc" not in res:
            res["sonuc"] = "tamam" if hold_ok else "hold_dogrulanamadi"
        _log(f"Hold: {'✔ nav_state=AUTO_LOITER' if hold_ok else '✘ doğrulanamadı'} (nav_bitis {nav.name()}); "
             f"toplam manevra {res['toplam_manevra_sn']:.1f} sn")
        sonuc_kod = 0 if hold_ok else 4
        return sonuc_kod
    finally:
        res["bitis"] = time.strftime("%H:%M:%S")
        try:
            res["okuma"] = node.okuma_ozet()
            if getattr(node, "uav0_ayrim_min", None) is not None:
                res["uav0_ayrim_min"] = node.uav0_ayrim_min
        except (NameError, AttributeError):
            pass
        if args.sonuc:
            os.makedirs(os.path.dirname(args.sonuc) or ".", exist_ok=True)
            with open(args.sonuc, "a") as f:
                f.write(json.dumps(res, ensure_ascii=False) + "\n")
        if arac is not None:
            arac.stop.set()
        nav.close()
        node.destroy_node()
        rclpy.shutdown()


def zaman_asimi(args):
    """Role mesaj zaman aşımı [s]: paket modunda (duty sınırlı LoRa) --zaman-asimi-paket, json modunda --zaman-asimi."""
    if getattr(args, "girdi", "json") == "paket":
        return getattr(args, "zaman_asimi_paket", 10.0)
    return args.zaman_asimi


def build_parser():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--uav", type=int, default=1)
    ap.add_argument("--kaynak-fark-n", type=float, default=15.0, help="uav1 kaynağı − uav0 kaynağı, Kuzey [m]")
    ap.add_argument("--kaynak-fark-e", type=float, default=-15.0, help="uav1 kaynağı − uav0 kaynağı, Doğu [m]")
    ap.add_argument("--esik-mesaj", type=int, default=1, help="yaklaşmaya başlamadan önce ardışık geçerli mesaj")
    ap.add_argument("--girdi", choices=("json", "paket"), default="paket" if ortam.gercek() else "json",
                    help="json: /hedef_konum_role (uav0 NED + kaynak farkı, eski); paket: bapp TargetReport "
                         "(enlem/boylam → uav1 kendi EKF origin'i; kaynak farkı hedefte kullanılmaz)")
    ap.add_argument("--paket-konu", default="/bap/hedef_rapor_role")
    ap.add_argument("--hedef-id", type=int, default=0, help="paket modu: beklenen ArUco id (-1 = hepsi)")
    ap.add_argument("--home-pencere", type=float, default=10.0,
                    help="[paket] --home-latlon bias kestiriminde ortalama alınan en kısa süre [s]; araç yerde "
                         "durdukça pencere yenilenir, kalkışta son kestirim donar")
    ap.add_argument("--home-latlon", nargs=2, type=float, default=None, metavar=("LAT", "LON"),
                    help="[paket] uav1'in ÖLÇÜLMÜŞ kalkış noktası: EKF origin'indeki GNSS biası yerde dururken "
                         "kestirilir ve hedefin enlem/boylamı yerel NED'e çevrilirken giderilir (bap_geo.home_ref). "
                         "Verilmezse eski davranış (ham origin). Gerçek uçuşta RTK/jeodezik ölçüm gerekir.")
    ap.add_argument("--okuma-konu", default="/bap/uav1/okuma", help="kamikaze kamerası okuma JSON'u (aruco_geolocator uav1)")
    ap.add_argument("--durma-mesafesi", type=float, default=20.0, help="durma mesafesi [m] (--mesafe-turu'na göre)")
    ap.add_argument("--mesafe-turu", choices=("3b", "yatay"), default="3b",
                    help="durma ölçütü: 3b (yerdeki hedefe 3B; düşük irtifa/dik iniş gerektirir) ya da yatay "
                         "(yalnız yatay; sabit güvenli irtifada yaklaşma için önerilir)")
    ap.add_argument("--yaklasma-irtifa", type=float, default=15.0, help="düz terminal yaklaşma irtifası [m] (<durma)")
    ap.add_argument("--guvenli-irtifa", type=float, default=120.0, help="pull-up sonrası tırmanma irtifası [m]")
    ap.add_argument("--min-irtifa", type=float, default=8.0, help="güvenlik tabanı; altına inince pull-up [m]")
    ap.add_argument("--hiz", type=float, default=15.0, help="yaklaşma hızı [m/s]")
    ap.add_argument("--zaman-asimi", type=float, default=3.0, help="role mesaj zaman aşımı [s] (2× → dur)")
    # 2026-11-24: paket modunda LoRa duty %1 (868 MHz g1) → rapor ≈ 6,7 s'de bir; 3 s'lik json-mod eşiği duz profilini
    # her aralıkta durdururdu. Paket modunda bu eşik kullanılır (dalis profili hedefi plan anında kilitler, etkilenmez).
    ap.add_argument("--zaman-asimi-paket", type=float, default=10.0,
                    help="--girdi paket iken role mesaj zaman aşımı [s] (2× → dur; duty %%1 aralığı ≈ 6,7 s)")
    ap.add_argument("--baslat-dosya", default=None,
                    help="[yer] bu dosya oluşana dek uav1 yerde, disarmed bekler (ör. keşif İHA inip disarm olunca "
                         "orkestratör oluşturur); raporlar bu sürede de alınır, plan en yeni rapora göre kurulur")
    ap.add_argument("--baslat-asimi", type=float, default=3600.0, help="[yer] --baslat-dosya bekleme sınırı [s]")
    ap.add_argument("--rtf-min", type=float, default=0.5,
                    help="etkin RTF (sim/real Δ, 5 sn) eşiği; yaklaşma NPFG ile zamandan bağımsız → qr_watch'tan (0,7) gevşek")
    ap.add_argument("--devralma-bekleme", type=float, default=15.0,
                    help="devralma anında RTF(5s) < rtf-min ise hedefi kilitleyip toparlanma için bekleme "
                         "sınırı [s] (dolarsa gerçek abort)")
    ap.add_argument("--rss-max-mb", type=float, default=4096.0)
    ap.add_argument("--hazir-asimi", type=float, default=600.0, help="uav1'in Hold'a geçmesini bekleme sınırı [s]")
    ap.add_argument("--bekleme-asimi", type=float, default=120.0, help="ilk role mesajı bekleme sınırı [s]")
    ap.add_argument("--engage-asimi", type=float, default=30.0, help="OFFBOARD'a geçiş sınırı [s]")
    ap.add_argument("--tirmanma-asimi", type=float, default=90.0, help="güvenli irtifaya tırmanma sınırı [s]")
    ap.add_argument("--abort-file", default="/tmp/lora_yaklasma.abort")
    # ---- dalis profili (2026-11-10; uçuşta doğrulandı 2026-11-11 — varsayılan profil yine duz) ----
    ap.add_argument("--profil", choices=("duz", "dalis"), default="duz",
                    help="duz: mevcut konumdan düz yaklaşma (uçuşta doğrulanmış). dalis: sabit son yaklaşma hattı + "
                         "sabit açılı alçalma + 3B durma (başlangıç konumundan bağımsız şekil)")
    ap.add_argument("--durma-irtifa", type=float, default=15.0,
                    help="[dalis] durma noktasının irtifası [m] (< durma-mesafesi; yatay pay = sqrt(d² − h²))")
    ap.add_argument("--dalis-acisi", type=float, default=12.0,
                    help="[dalis] istenen alçalma açısı [°]; alcalma-siniri'nin izin verdiğine kırpılır")
    ap.add_argument("--hat-uzunlugu", type=float, default=250.0, help="[dalis] hizalanma noktası A → hedef, yatay [m]")
    ap.add_argument("--duz-giris", type=float, default=75.0, help="[dalis] A'dan sonra düz (alçalmasız) giriş payı [m]")
    ap.add_argument("--alcalma-siniri", type=float, default=2.0,
                    help="[dalis] PX4'ün izleyebildiği alçalma hızı [m/s] = min(FW_T_SINK_R_SP, FW_T_SINK_MAX); "
                         "uav1'de 2,0 (2026-11-10). PX4 parametresi yükseltilmeden bunu büyütme")
    ap.add_argument("--suzulme-siniri", type=float, default=2.4,
                    help="[dalis] uçağın dalışta gerçekten ulaştığı ortalama alçalma hızı [m/s] (uçuşta ölçülen "
                         "2,1–2,35; 2026-11-12 teşhisi). Açı sınırı min(alcalma-siniri, bu) × pay ile hesaplanır; "
                         "PX4 sınırından büyük verilirse etkisiz")
    ap.add_argument("--alcalma-payi", type=float, default=0.9, help="[dalis] alçalma sınırının kullanılan oranı")
    ap.add_argument("--irtifa-onalma", type=float, default=3.5,
                    help="[dalis] irtifa komutu öne alma [sn] ≈ (1 − FW_T_HRATE_FF)·FW_T_ALT_TC")
    ap.add_argument("--pullup-tepki", type=float, default=1.5, help="[dalis] tırmanışa geçiş tepki süresi tahmini [sn]")
    ap.add_argument("--yaklasma-yonu", type=float, default=None,
                    help="[dalis] tercih edilen hat yönü ψ [°]; verilmezse uçağın geliş yönü. Açık değilse en küçük "
                         "sapmayla döndürülür")
    ap.add_argument("--loiter-yaricap", type=float, default=80.0, help="[dalis] PX4 Hold yarıçapı (NAV_LOITER_RAD) [m]")
    ap.add_argument("--tirmanma-hizi", type=float, default=3.0,
                    help="[dalis] tırmanış hızı tahmini (çıkış yolu) [m/s]; uçuşta 3,1–3,4 ölçüldü (2026-11-11)")
    ap.add_argument("--tirmanma-tol", type=float, default=5.0, help="[dalis] güvenli irtifa toleransı [m]")
    ap.add_argument("--direk-pay", type=float, default=40.0, help="[dalis] arena engellerine yatay pay [m]")
    ap.add_argument("--ayrim-min", type=float, default=40.0, help="[dalis] uav0 ile en küçük ayrım [m]")
    ap.add_argument("--uav0-kaynak", choices=("canli", "sabit", "aninda"), default="sabit" if ortam.gercek() else "canli",
                    help="[dalis] uav0 Hold çemberi: canli = uav0'ın ölçülen kararlı Hold'u beklenir (her şerit/yön/çıkış); "
                         "sabit = hedef + gecis_bitis·gecis_yonu ön-hesabı (qr_pass 210° testleri); "
                         "aninda = ilk LoRa paketinde yerde beklemeden kalkış + havada canlı 4B trafik ayrımı ve rapor iyileştirme")
    ap.add_argument("--uav0-trafik-yatay", type=float, default=150.0,
                    help="[dalis, aninda] dalış girişinde uav0 dikey ayrık değilse gereken en küçük yatay açıklık [m]")
    ap.add_argument("--hedef-guncelle", type=int, choices=(0, 1), default=None,
                    help="[dalis] dalış kilidinden (s < −L − 30 m) önce yeni LoRa raporlarıyla hedefi güncelle (vars. paket/aninda: 1)")
    ap.add_argument("--hedef-guncelle-maks", type=float, default=25.0,
                    help="[dalis] dinamik hedef güncellemesinde kabul edilen en büyük kayma [m]")
    ap.add_argument("--uav0-hold-kararli", type=float, default=8.0, help="[dalis, canli] Hold kestirimi bu kadar sn kararlı olmalı")
    ap.add_argument("--uav0-bekleme-asimi", type=float, default=240.0, help="[dalis, canli] uav0 Hold'u için en fazla bekleme [sn] → NO-GO")
    ap.add_argument("--uav0-gecis-yonu", type=float, default=210.0, help="[dalis] uav0 QR geçiş yönü (qr_pass --heading)")
    ap.add_argument("--uav0-gecis-bitis", type=float, default=150.0, help="[dalis] uav0 Hold'a geçiş noktası (qr_pass --end)")
    ap.add_argument("--uav0-irtifa", type=float, default=60.0, help="[dalis] uav0 geçiş/Hold irtifası (qr_pass --alt)")
    ap.add_argument("--uav0-yaricap", type=float, default=80.0, help="[dalis] uav0 Hold yarıçapı [m]; ≤ 0 → uav0 denetimi yok")
    ap.add_argument("--uav0-pay", type=float, default=20.0, help="[dalis] uav0 Hold merkezi belirsizlik payı [m]")
    ap.add_argument("--gecis-asimi", type=float, default=300.0, help="[dalis] hizalanma noktasına geçiş sınırı [s]")
    ap.add_argument("--hizalama-asimi", type=float, default=300.0, help="[dalis] H çemberinde devralma sınırı [s]")
    # --- yerden kalkış senaryosu (2026-11-15; yer_gorevi.py) ---
    ap.add_argument("--baslangic", choices=("yer", "hava"), default="yer",
                    help="[dalis] yer: uav1 üste, yerde, disarmed bekler; ilk role mesajıyla kalkar, doğrudan hatta "
                         "katılır, dalıştan sonra üsse döner ve iner (yer_gorevi.py). hava: eski davranış — uav1 havada "
                         "Hold'da bekler, hizalanma çemberi, sonunda Hold")
    ap.add_argument("--yaw-denetimi", type=int, default=0 if ortam.gercek() else 1,
                    help="[yer] 1: pist yönü simülatörün çalıştığı 90° (gz yaw 0) değilse başlama (2026-11-16 kısıtı)")
    ap.add_argument("--pist-yonu", type=float, default=90.0, help="[yer] pist / kalkış yönü, NED kerterizi [°] (UAV1_POSE yaw ile uyumlu)")
    ap.add_argument("--kalkis-irtifa", type=float, default=25.0, help="[yer] MIS_TAKEOFF_ALT; geçilince OFFBOARD devralınır [m]")
    ap.add_argument("--kalkis-mesafe", type=float, default=120.0, help="[yer] plan: üsten kalkış irtifasına yatay mesafe [m] (uçuşta ölçülür)")
    ap.add_argument("--kalkis-hizi", type=float, default=22.0, help="[yer] plan: kalkış sonu yer hızı [m/s] (uçuşta ölçülür)")
    ap.add_argument("--kalkis-asimi", type=float, default=40.0, help="[yer] teker kesme / kalkış irtifası sınırı [s]")
    ap.add_argument("--kalkis-irtifa-asimi", type=float, default=15.0,
                    help="[yer] kalkış komutundan sonra bu süre içinde --kalkis-irtifa-esik aşılmazsa güvenli durdurma [s]")
    ap.add_argument("--kalkis-irtifa-esik", type=float, default=3.0, help="[yer] havalanma sayılan en küçük irtifa [m]")
    ap.add_argument("--pist-boyu", type=float, default=400.0,
                    help="[yer] yerde kalkış koşusunun aşmaması gereken mesafe [m]; aşılırsa güvenli durdurma")
    ap.add_argument("--param-bekleme", type=float, default=1.5,
                    help="[yer] MIS_TAKEOFF_ALT yazıldıktan sonra PX4'ün parametreyi yayması için bekleme [s]")
    ap.add_argument("--sapma-max", type=float, default=20.0, help="[yer] doğrudan kerterizden en büyük hat yönü sapması [°]")
    ap.add_argument("--uav0-min-3b", type=float, default=110.0, help="[yer] uav0 çıkış Hold çemberine en kötü durum 3B ayrım [m] (ayrim.py)")
    ap.add_argument("--td-uzaklik", type=float, default=50.0, help="[yer] teker koyma noktası, üssün bu kadar gerisinde (iniş yönü = pist yönü) [m]")
    ap.add_argument("--inis-yaklasma", type=float, default=350.0, help="[yer] iniş yaklaşma hattı uzunluğu [m]")
    ap.add_argument("--inis-giris-irtifa", type=float, default=25.0, help="[yer] iniş orbiti çıkış / yaklaşma giriş irtifası [m]")
    ap.add_argument("--inis-desen-irtifa", type=float, default=60.0,
                    help="[yer] dönüşün son bacağında inilecek iniş deseni irtifası [m]; 120 m'de devirde PX4 "
                         "LOITER_TO_ALT'ı atlayıp dairesel iniş yaptı (2026-11-16)")
    ap.add_argument("--gorev-mesafe", type=float, default=250.0, help="[yer] iniş orbit merkezine bu kadar kala PX4 görevine devir [m]")
    ap.add_argument("--donus-asimi", type=float, default=400.0, help="[yer] dönüş rotası süre sınırı [s]")
    ap.add_argument("--inis-asimi", type=float, default=400.0, help="[yer] görev devrinden yer algılamaya süre sınırı [s]")
    ap.add_argument("--hedef", type=float, nargs=2, metavar=("N", "E"), default=None,
                    help="[yer] bilinen hedef, uav0 NED [m]; verilirse /hedef_konum_role beklenmez")
    ap.add_argument("--yalniz-kalkis-inis", action="store_true",
                    help="[yer] hedef / dalış yok: kalkış → pist doğrultusunda güvenli irtifaya tırmanış → dönüş → iniş")
    # Dalışta uav1'in KENDİ kamera okumasıyla yanal hat düzeltmesi (2026-12-23; opsiyonel, varsayılan KAPALI =
    # eski davranış). Ayrıntı: yanal_duzeltme_degerlendir ve modül belgesi. Görev betiğinde yalnız IYILESTIRME=1
    # iken açılır; ideal mod ve launch_all.sh varsayılanı değişmez.
    ap.add_argument("--yanal-duzeltme", type=int, choices=(0, 1), default=0,
                    help="[dalis] dalışta uav1 kamera okumasıyla yanal hat düzeltmesi (0 = eski davranış)")
    ap.add_argument("--yanal-duzeltme-maks", type=float, default=5.0,
                    help="[dalis] yanal kaymanın üst sınırı [m]")
    ap.add_argument("--yanal-duzeltme-nobs", type=int, default=5,
                    help="[dalis] okuma kabulü için asgari füzyon gözlem sayısı n_obs")
    ap.add_argument("--yanal-duzeltme-s95f", type=float, default=3.0,
                    help="[dalis] okuma kabulü için azami filtre σ95 (s95_filter; ortak GNSS biası HARİÇ) [m]")
    ap.add_argument("--yanal-duzeltme-hiz", type=float, default=2.0,
                    help="[dalis] yanal kaymanın setpoint'te en büyük değişim hızı (yumuşatma) [m/s]")
    ap.add_argument("--yanal-duzeltme-dondur-pay", type=float, default=5.0,
                    help="[dalis] hedefe 3B (durma-mesafesi + pay) m kalınca yeni okuma kabul edilmez (dondurma) [m]")
    ap.add_argument("--sonuc", default=None, help="sonuç JSONL yolu")
    return ap


def gercek_kip_denetimi(args):
    """Gerçek kipte benzetime bağlı seçenekleri reddeder. Dönüş: hata metni ya da None."""
    if not ortam.gercek():
        return None
    if args.uav0_kaynak != "sabit":
        return (f"gerçek kipte --uav0-kaynak {args.uav0_kaynak} kullanılmaz: keşif aracının anlık konumu benzetimde "
                f"aynı ROS ağından okunuyor, gerçekte iki uçak ayrı bilgisayarlarda ve aralarında yalnız LoRa hedef "
                f"raporu var (--uav0-kaynak sabit)")
    if args.girdi != "paket":
        return ("gerçek kipte --girdi json kullanılmaz: bu yol benzetimdeki röle konusunu ve sabit kaynak farkını "
                "varsayar (--girdi paket: lora_rx_node'un /bap/hedef_rapor_role'ü)")
    return None


def main():
    args = build_parser().parse_args()
    _log(ortam.kip_satiri())
    hata = gercek_kip_denetimi(args)
    if hata:
        _log(f"HATA: {hata}")
        return 1
    if ortam.gercek() and args.home_latlon is None:
        _log("UYARI: --home-latlon verilmedi; hedef, dalış aracının ham EKF orijinine göre çevrilecek (GNSS biası "
             "hedefe geçer). Gerçek uçuşta kalkış noktası RTK/jeodezik ölçümle verilmeli")
    if args.profil == "duz" and args.mesafe_turu == "3b" and args.yaklasma_irtifa >= args.durma_mesafesi:
        _log(f"UYARI: --mesafe-turu 3b iken yaklasma-irtifa ({args.yaklasma_irtifa}) ≥ durma-mesafesi "
             f"({args.durma_mesafesi}); 3B durma tetiklenmez, yalnızca irtifa tabanı ({args.min_irtifa}) ile durur")
    return _run_flight(args)


if __name__ == "__main__":
    raise SystemExit(main())
