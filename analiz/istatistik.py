#!/usr/bin/env python3
"""2×2 çarpanlı deneyin istatistiği: eşli Wilcoxon + bootstrap GA + etkileşim.

TASARIM. İki çarpan: **sensör** (ideal / gerçekçi) × **iyileştirme** (kapalı / açık).
Dört hücre, her hücrede aynı tohum kümesi (t1…t10) → her karşılaştırma **eşlidir**.
Eşli tasarımda Mann–Whitney U değil **Wilcoxon işaretli sıra** testi doğrudur; makalede
Mann–Whitney yazıyorsa düzeltilmelidir (bkz. ~/bapp/docs/makale_revizyon.md, B4).

YÖNTEM.
- ``wilcoxon_tam``: n ≤ 20 için 2^n işaret örüntüsünü **sayarak** tam iki yanlı p (scipy yok).
  Sıfır farklar Pratt yöntemiyle elenir; bağlar ortalama sıra alır.
- ``hodges_lehmann``: eşli farkların Walsh ortalamalarının medyanı — medyan farkın
  dayanıklı nokta kestirimi (eşli t'nin ortalamasının parametrik olmayan karşılığı).
- ``bootstrap_ga``: tohum üzerinden yeniden örnekleme (sabit tohumla, yinelenebilir),
  yüzdelik %95 güven aralığı.
- **Etkileşim**: (iyileştirmenin gerçekçi koldaki etkisi) − (ideal koldaki etkisi).
  Aynı tohum dört hücrede de bulunduğundan bu da eşli hesaplanır.

Kullanım:
    python analiz/istatistik.py --ideal-kapali DIZIN --gercekci-kapali DIZIN \
        --ideal-acik DIZIN --gercekci-acik DIZIN --out docs/sonuclar/2x2
Her DIZIN altında t<N>/tam_degerlendirme.json aranır.
"""
from __future__ import annotations

import argparse
import itertools
import json
import re
from pathlib import Path

import numpy as np

# Ölçüt: (JSON yolu, Türkçe ad, birim, küçük mü iyi)
OLCUTLER = [
    ("kesif_rapor.son_hata_m", "Füzyon konum hatası (son)", "m", True),
    ("kesif_rapor.son_s95_m", "Raporlanan σ95", "m", True),
    ("kesif_rapor.son_n_obs", "Gözlem sayısı", "adet", False),
    ("kesif_rapor.s95_icinde_oran", "σ95 kapsaması", "oran", False),
    ("hedef_dinamik_guncelleme.son_kilitli_rapor_hata_m", "Kilitli rapor hatası", "m", True),
    ("hedef_dinamik_guncelleme.ilk_rapor_hata_m", "İlk rapor hatası", "m", True),
    ("guvenlik_gercek_poz.uav1_hedefe_gercek_en_yakin_yatay_m", "Dalış yatay sapması (gerçek)", "m", True),
    ("dalis_durma_gercek.hedef_kestirim_hatasi_m", "Durmada hedef kestirim hatası", "m", True),
    ("rtf.ort", "Gerçek zaman çarpanı", "—", False),
]


def getp(d: dict, yol: str):
    for k in yol.split("."):
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d if isinstance(d, (int, float)) and not isinstance(d, bool) else None


def oku(dizin: Path) -> dict[int, dict]:
    """t<N>/tam_degerlendirme.json → {tohum: değerlendirme}."""
    out = {}
    for p in sorted(dizin.glob("t*/tam_degerlendirme.json")):
        m = re.match(r"^t(\d+)", p.parent.name)
        if m:
            out[int(m.group(1))] = json.load(open(p, encoding="utf-8"))
    return out


def siralar(x: np.ndarray) -> np.ndarray:
    """Bağlara ortalama sıra (1'den başlar)."""
    n = len(x)
    o = np.argsort(x, kind="mergesort")
    r = np.empty(n, float)
    i = 0
    while i < n:
        j = i
        while j + 1 < n and x[o[j + 1]] == x[o[i]]:
            j += 1
        r[o[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return r


def wilcoxon_tam(d: np.ndarray) -> tuple[float, float, int]:
    """Eşli farklar → (W, iki yanlı tam p, n_kullanılan). Sıfırlar atılır (Pratt)."""
    d = np.asarray([v for v in d if v != 0.0], float)
    n = len(d)
    if n == 0:
        return (float("nan"), float("nan"), 0)
    r = siralar(np.abs(d))
    W = float(r[d > 0].sum())
    if n > 20:                                        # tam sayım pahalı → normal yaklaşıklık
        mu, sd = r.sum() / 2.0, np.sqrt((r ** 2).sum() / 4.0)
        from math import erfc, sqrt
        return (W, float(erfc(abs(W - mu) / (sd * sqrt(2)))), n)
    toplam = r.sum()
    hedef = abs(W - toplam / 2.0)
    say = 0
    for isaret in itertools.product((0, 1), repeat=n):
        w = float(sum(ri for ri, s in zip(r, isaret) if s))
        if abs(w - toplam / 2.0) >= hedef - 1e-12:
            say += 1
    return (W, say / 2.0 ** n, n)


def hodges_lehmann(d: np.ndarray) -> float:
    """Walsh ortalamalarının medyanı."""
    d = np.asarray(d, float)
    w = [(d[i] + d[j]) / 2.0 for i in range(len(d)) for j in range(i, len(d))]
    return float(np.median(w)) if w else float("nan")


def bootstrap_ga(d: np.ndarray, n_boot: int = 20000, seed: int = 7) -> tuple[float, float]:
    d = np.asarray(d, float)
    if len(d) < 2:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(d), size=(n_boot, len(d)))
    med = np.median(d[idx], axis=1)
    return (float(np.percentile(med, 2.5)), float(np.percentile(med, 97.5)))


def f(x, nd=2):
    return "—" if x is None or not np.isfinite(x) else f"{x:.{nd}f}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ideal-kapali", required=True)
    ap.add_argument("--gercekci-kapali", required=True)
    ap.add_argument("--ideal-acik", required=True)
    ap.add_argument("--gercekci-acik", required=True)
    ap.add_argument("--out", default="docs/sonuclar/2x2")
    a = ap.parse_args(argv)

    H = {"ideal/kapalı": oku(Path(a.ideal_kapali)), "gerçekçi/kapalı": oku(Path(a.gercekci_kapali)),
         "ideal/açık": oku(Path(a.ideal_acik)), "gerçekçi/açık": oku(Path(a.gercekci_acik))}
    for k, v in H.items():
        print(f"{k:16s}: {len(v)} koşu, tohumlar {sorted(v)}")
    ortak = sorted(set.intersection(*(set(v) for v in H.values())))
    print(f"dört hücrede ortak tohum: {len(ortak)} → {ortak}")
    if not ortak:
        print("HATA: eşli karşılaştırma için ortak tohum yok")
        return 1

    L = ["# 2×2 çarpanlı deney: sensör × iyileştirme", "",
         f"Üreten: `analiz/istatistik.py`. Dört hücrede ortak **{len(ortak)} tohum** "
         f"({', '.join('t'+str(t) for t in ortak)}) üzerinden **eşli** karşılaştırma.", "",
         "Testler: **Wilcoxon işaretli sıra** (tam, iki yanlı), nokta kestirim **Hodges–Lehmann**, ",
         "güven aralığı tohum üzerinden **bootstrap** (20 000 yineleme, yüzdelik %95).", "",
         "`Δ` = açık − kapalı (negatif = iyileştirme hatayı küçülttü).", ""]

    sonuc = {"ortak_tohum": ortak, "olcutler": {}}
    for yol, ad, birim, kucuk_iyi in OLCUTLER:
        V = {k: np.array([getp(H[k][t], yol) for t in ortak], dtype=object) for k in H}
        if any(any(x is None for x in v) for v in V.values()):
            L += [f"## {ad} [{birim}]", "", "Bu ölçüt hücrelerin hepsinde kayıtlı değil, atlandı.", ""]
            continue
        V = {k: v.astype(float) for k, v in V.items()}

        L += [f"## {ad} [{birim}]", "",
              "| hücre | medyan | min | maks |", "|---|---|---|---|"]
        for k in ("ideal/kapalı", "ideal/açık", "gerçekçi/kapalı", "gerçekçi/açık"):
            L.append(f"| {k} | {f(np.median(V[k]),3)} | {f(V[k].min(),3)} | {f(V[k].max(),3)} |")
        L += ["", "| karşılaştırma | HL(Δ) | bootstrap %95 GA | Wilcoxon p | n |", "|---|---|---|---|---|"]

        kayit = {"hucre_medyan": {k: float(np.median(V[k])) for k in V}, "karsilastirma": {}}
        for ad2, dk in (("iyileştirme, ideal kolda", V["ideal/açık"] - V["ideal/kapalı"]),
                        ("iyileştirme, gerçekçi kolda", V["gerçekçi/açık"] - V["gerçekçi/kapalı"]),
                        ("sensör, iyileştirme kapalı", V["gerçekçi/kapalı"] - V["ideal/kapalı"]),
                        ("sensör, iyileştirme açık", V["gerçekçi/açık"] - V["ideal/açık"]),
                        ("ETKİLEŞİM (fark farkı)",
                         (V["gerçekçi/açık"] - V["gerçekçi/kapalı"]) - (V["ideal/açık"] - V["ideal/kapalı"]))):
            W, p, n = wilcoxon_tam(dk)
            hl = hodges_lehmann(dk)
            lo, hi = bootstrap_ga(dk)
            yildiz = "**" if np.isfinite(p) and p < 0.05 else ""
            L.append(f"| {ad2} | {yildiz}{f(hl,3)}{yildiz} | [{f(lo,3)}, {f(hi,3)}] | {f(p,4)} | {n} |")
            kayit["karsilastirma"][ad2] = {"HL": hl, "ga_alt": lo, "ga_ust": hi, "p": p, "n": n,
                                           "farklar": dk.tolist()}
        L.append("")
        sonuc["olcutler"][ad] = kayit

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "istatistik.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    json.dump(sonuc, open(out / "istatistik.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("\n".join(L))
    print(f"\nyazıldı: {out}/istatistik.md, {out}/istatistik.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
