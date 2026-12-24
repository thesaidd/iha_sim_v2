# -*- coding: utf-8 -*-
"""IEEE iki sütunlu makaleyi DOCX olarak üretir. Tablolar ham veriden hesaplanır."""
import json, math, os, pickle, re, sys
import numpy as np, pandas as pd
import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_BREAK
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import icerik

H = os.path.dirname(os.path.abspath(__file__))
FIG = H + '/fig/'
OUT = json.load(open(H + '/out.json', encoding='utf-8'))
V = pickle.load(open(H + '/veri.pkl', 'rb'))
D = pd.read_pickle(H + '/dalis.pkl')
T = pd.read_pickle(H + '/tohum.pkl')
K = pd.read_csv('/home/yusuf24/iha_sim_v2/docs/sonuclar/makale/kosular.csv')
ID = {i: (V[('ideal', i)] if i != 6 else V[('ideal_haric', 6)]) for i in range(1, 11)}
GE = {i: V[('gercekci', i)] for i in range(1, 11)}

# ---------------------------------------------------------------- sayı biçimi
def f(x, d=2):
    if x is None or (isinstance(x, float) and not math.isfinite(x)): return '—'
    return f'{x:.{d}f}'.replace('.', ',')
def mma(v, d=2):
    v = [x for x in v if x is not None and math.isfinite(x)]
    return f'{f(float(np.median(v)),d)} [{f(min(v),d)}–{f(max(v),d)}]'
def kol(mod, s):
    return K[K['mod'] == mod][s].astype(float).dropna().tolist()

# ---------------------------------------------------------------- docx altyapısı
def _ln(el, tag, **kw):
    e = OxmlElement(tag)
    for k, v in kw.items(): e.set(qn('w:' + k), str(v))
    el.append(e); return e

def sutun(section, n, space=360):
    cols = section._sectPr.xpath('./w:cols')[0]
    cols.set(qn('w:num'), str(n)); cols.set(qn('w:space'), str(space))
    cols.set(qn('w:equalWidth'), '1')
    for c in cols.findall(qn('w:col')): cols.remove(c)

def yeni_bolum(doc, n):
    s = doc.add_section(WD_SECTION.CONTINUOUS)
    s.top_margin, s.bottom_margin = Inches(.75), Inches(1.0)
    s.left_margin = s.right_margin = Inches(.625)
    sutun(s, n); return s

def p_(doc, text='', style=None, size=10, align=AL.JUSTIFY, indent=0.2, space_after=0,
       bold=False, italic=False, keep=False, font='Times New Roman', line=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(space_after); pf.space_before = Pt(0)
    pf.first_line_indent = Inches(indent); p.alignment = align
    if line: pf.line_spacing = line
    if keep: pf.keep_with_next = True
    for t, it, bo in _parcala(text):
        r = p.add_run(t); r.font.size = Pt(size); r.font.name = font
        r.italic = it or italic; r.bold = bo or bold
        r._element.rPr.rFonts.set(qn('w:eastAsia'), font)
    return p

def _parcala(t):
    """<i>..</i> ve <b>..</b> etiketlerini parçalara ayırır."""
    out, i = [], 0
    for m in re.finditer(r'<(i|b)>(.*?)</\1>', t, re.S):
        if m.start() > i: out.append((t[i:m.start()], False, False))
        out.append((m.group(2), m.group(1) == 'i', m.group(1) == 'b')); i = m.end()
    if i < len(t): out.append((t[i:], False, False))
    return out or [(t, False, False)]

ROMEN = ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII']
def kucukbuyuk(s):
    return s.upper()

def sekil(doc, ad, altyazi, no, genislik):
    p = doc.add_paragraph(); p.alignment = AL.CENTER
    p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(FIG + ad + '.png', width=Inches(genislik))
    c = doc.add_paragraph(); c.alignment = AL.JUSTIFY if len(altyazi) > 90 else AL.CENTER
    c.paragraph_format.space_after = Pt(10)
    r = c.add_run(f'Şekil {no}.  '); r.font.size = Pt(8); r.font.name = 'Times New Roman'
    for t, it, bo in _parcala(altyazi):
        r = c.add_run(t); r.font.size = Pt(8); r.font.name = 'Times New Roman'; r.italic = it

def _hucre(cell, text, size=7.5, bold=False, align=AL.CENTER, ital=False):
    cell.text = ''
    p = cell.paragraphs[0]; p.alignment = align
    p.paragraph_format.space_after = Pt(1.5); p.paragraph_format.space_before = Pt(1.5)
    for t, it, bo in _parcala(str(text)):
        r = p.add_run(t); r.font.size = Pt(size); r.font.name = 'Times New Roman'
        r.bold = bold or bo; r.italic = ital or it

def _kenar(tbl, satirlar):
    """IEEE: üstte ve altta kalın, başlık altında ince çizgi; dikey çizgi yok."""
    for i, row in enumerate(tbl.rows):
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            b = OxmlElement('w:tcBorders')
            for yan, sz in (('top', 12 if i == 0 else (6 if i == 1 else 0)),
                            ('bottom', 12 if i == len(tbl.rows) - 1 else 0)):
                e = OxmlElement('w:' + yan)
                e.set(qn('w:val'), 'single' if sz else 'nil')
                e.set(qn('w:sz'), str(sz)); e.set(qn('w:color'), '000000')
                b.append(e)
            for yan in ('left', 'right', 'insideH', 'insideV'):
                e = OxmlElement('w:' + yan); e.set(qn('w:val'), 'nil'); b.append(e)
            tcPr.append(b)

def tablo(doc, no, baslik, basliklar, satirlar, genislikler=None, size=7.5, notlar=None):
    c = doc.add_paragraph(); c.alignment = AL.CENTER
    c.paragraph_format.space_before = Pt(6); c.paragraph_format.space_after = Pt(2)
    c.paragraph_format.keep_with_next = True
    r = c.add_run(f'TABLO {no}'); r.font.size = Pt(8); r.font.name = 'Times New Roman'
    c2 = doc.add_paragraph(); c2.alignment = AL.CENTER
    c2.paragraph_format.space_after = Pt(3); c2.paragraph_format.keep_with_next = True
    r = c2.add_run(kucukbuyuk(baslik)); r.font.size = Pt(8); r.font.name = 'Times New Roman'
    t = doc.add_table(rows=len(satirlar) + 1, cols=len(basliklar))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    trPr = t.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement('w:tblHeader'))
    for row in t.rows:
        row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    for j, b in enumerate(basliklar):
        _hucre(t.rows[0].cells[j], b, size=size, bold=True)
    for i, sat in enumerate(satirlar):
        for j, v in enumerate(sat):
            _hucre(t.rows[i + 1].cells[j], v, size=size,
                   align=AL.LEFT if j == 0 and len(str(v)) > 12 else AL.CENTER)
    if genislikler:
        for row in t.rows:
            for j, w in enumerate(genislikler): row.cells[j].width = Inches(w)
    _kenar(t, satirlar)
    if notlar:
        for c in t.rows[-1].cells:
            for pp in c.paragraphs: pp.paragraph_format.keep_with_next = True
        n = doc.add_paragraph(); n.paragraph_format.space_before = Pt(2); n.paragraph_format.space_after = Pt(10)
        for t_, it, bo in _parcala(notlar):
            r = n.add_run(t_); r.font.size = Pt(7); r.font.name = 'Times New Roman'; r.italic = it
    else:
        doc.add_paragraph().paragraph_format.space_after = Pt(6)

# ---------------------------------------------------------------- tablo içerikleri
def T1():
    s = [['İşletim sistemi', 'Ubuntu 24.04 (WSL2)'],
         ['Ara katman', 'ROS 2 Jazzy, Micro XRCE-DDS Agent v2.4.3'],
         ['Fizik ve sensör', 'Gazebo Harmonic (gz 8.15)'],
         ['Uçuş yazılımı', 'PX4 v1.17.0 SITL, araç başına bir örnek'],
         ['Keşif aracı (uav0)', 'Tulpar: itici pervane, çift kuyruk kirişi, ters-V kuyruk'],
         ['   kanat açıklığı / kütle', '170 cm / 2,3 kg'],
         ['   kalkış', 'el fırlatma'],
         ['   kamera', '6 mm, 1456 × 1088, dik aşağı, gövde altı'],
         ['Dalış aracı (uav1)', '<i>advanced_plane</i>, 1 kg, pistten kalkış'],
         ['   kamera', '6 mm, burunda 15° aşağı'],
         ['Hedef', '2 × 2 m ArUco (DICT_4X4_50), çemberde tohumlu rastgele'],
         ['Arama çemberi', 'yarıçap 100 m; işaretin merkeze uzaklığı 34,8–92,9 m'],
         ['Tarama irtifası', '100 m'],
         ['Dalış hattı', '≈ 7°, kestirilen hedefe 3B 20 m’de durma'],
         ['Haberleşme', 'LoRa 868 MHz, %1 görev döngüsü, 24 B rapor'],
         ['Koşu başına süre', '≈ 8 dk; RTF 0,85–0,93']]
    tablo(doc, TNO['T1'], 'Benzetim yığını ve sistem parametreleri', ['Bileşen', 'Değer'], s,
          [1.05, 2.3], 7.5)

def T2():
    s = [['Kamera: distorsiyon', 'Brown–Conrady', '<i>k</i>₁ = −0,15, <i>k</i>₂ = 0,06'],
         ['Kamera: boresight', 'sabit açısal kayma', '0,5° / 0,5° / 0,3°'],
         ['Kamera: bulanıklık', 'Gauss', 'σ = 1 px'],
         ['Kamera: gürültü', 'atış / okuma', '8 / 3 DN'],
         ['GNSS: sabit bias', 'yüklemede çekilir, işaret rastgele', '1,0 ± 0,5 m (yatay)'],
         ['GNSS: gezinme', 'Gauss–Markov', 'σ = 0,7 m, τ = 300 s'],
         ['GNSS: beyaz gürültü', 'Gauss', 'σ = 0,3 m'],
         ['GNSS: düşey', 'yatayın katı', '× 1,5'],
         ['Magnetometre', 'sert demir artığı', 'x/y 8 mG, z 5 mG'],
         ['Rüzgâr', 'sabit', 'doğudan 4 m/s'],
         ['Füzyon: GNSS biası σ', 'ortak bias kovaryansı', '1,0 m'],
         ['Füzyon: tutum biası σ', 'ortak bias kovaryansı', '0,45°'],
         ['Füzyon: sapma biası σ', 'ortak bias kovaryansı', '1,5°'],
         ['Füzyon: zemin yüksekliği σ', 'ortak bias kovaryansı', '1,0 m']]
    tablo(doc, TNO['T2'], 'Gerçekçi hata modeli parametreleri', ['Kaynak', 'Model', 'Değer (varsayım)'], s,
          [1.05, 1.0, 1.3], 7.5,
          'Tüm değerler mühendislik tahminidir ve gerçek donanımda ölçülmemiştir.')

def T3():
    m = OUT['faz']
    ad = [('hazirlik', 'Hazırlık'), ('kesif_kalkis', 'Keşif kalkışı'), ('tarama', 'Tarama'),
          ('tespit', 'Tespit'), ('kesif_cikis', 'Keşif çıkışı'), ('rapor_gonderildi', 'Rapor iletildi'),
          ('kamikaze_kalkis', 'Dalış aracı kalkışı'), ('yaklasma', 'Yaklaşma'),
          ('kesif_cember_disi', 'Keşif çember dışı'), ('dalis', 'Dalış'), ('okuma', 'İşaret okuma'),
          ('kesif_donus', 'Keşif dönüşü'), ('tirmanis', 'Tırmanış'), ('kamikaze_donus', 'Dalış aracı dönüşü'),
          ('kamikaze_inis', 'Dalış aracı inişi'), ('kesif_inis', 'Keşif inişi'),
          ('kesif_disarm', 'Keşif disarm'), ('kamikaze_disarm', 'Dalış aracı disarm'), ('tamam', 'Tamam')]
    s = [[str(i + 1), t, f(m[k], 1)] for i, (k, t) in enumerate(ad)]
    yar = (len(s) + 1) // 2
    sat = [[*s[i], *(s[i + yar] if i + yar < len(s) else ['', '', ''])] for i in range(yar)]
    tablo(doc, TNO['T3'], 'On dokuz fazlı görev çizelgesi ve medyan zamanları',
          ['#', 'Faz', 't [s]', '#', 'Faz', 't [s]'], sat, [.5, 2.3, .8, .5, 2.3, .8], 8,
          'Gerçekçi kolda 19/19 fazı tamamlayan sekiz koşunun medyanı; görev başlangıcına göre duvar saati.')

def T4():
    def sat(ad, si, sg, d=2, n=None):
        return [ad, si, sg]
    I9 = [i for i in range(1, 11) if i != 6]
    ki = lambda s: [float(K[(K['mod'] == 'ideal') & (K.tohum == i)][s].iloc[0]) for i in I9]
    kg = lambda s: [float(K[(K['mod'] == 'gercekci') & (K.tohum == i)][s].iloc[0]) for i in range(1, 11)]
    rap_i = [ID[i]['td']['kesif_rapor'] for i in range(1, 11)]
    rap_g = [GE[i]['td']['kesif_rapor'] for i in range(1, 11)]
    ilk_i = [ID[i]['td']['hedef_dinamik_guncelleme']['ilk_rapor_hata_m'] for i in range(1, 11)]
    ilk_g = [GE[i]['td']['hedef_dinamik_guncelleme']['ilk_rapor_hata_m'] for i in range(1, 11)]
    gi = lambda i, k: ID[i]['td']['guvenlik_gercek_poz'][k]
    gg = lambda i, k: GE[i]['td']['guvenlik_gercek_poz'][k]
    s = [
     ['Görev 19/19 tamamlayan koşu', '9/10', '8/10'],
     ['Son rapor yatay hatası [m]', mma([r['son_hata_m'] for r in rap_i]), mma([r['son_hata_m'] for r in rap_g])],
     ['Son rapor σ95 [m]', mma([r['son_s95_m'] for r in rap_i]), mma([r['son_s95_m'] for r in rap_g])],
     ['İlk rapor yatay hatası [m]', mma(ilk_i), mma(ilk_g)],
     ['Füzyona giren gözlem sayısı', mma([r['son_n_obs'] for r in rap_i], 0), mma([r['son_n_obs'] for r in rap_g], 0)],
     ['σ95 kapsaması (rapor başına)', '%79,9 (2318/2902)', '%79,7 (2237/2807)'],
     ['σ95 kapsaması (koşu başına)', '8/10', '8/10'],
     ['Keşif tespit oranı', '%95,5 (255/267)', '%93,0 (214/230)'],
     ['Sahte tespit', '0 / 31 586 kare', '0 / 30 224 kare'],
     ['Kare başı ray-cast hatası [m]', '0,82 (n = 254)', '1,77 (n = 214)'],
     ['Dalış aracı kendi füzyon hatası [m]', mma(ki('dalis_fuzyon_hata_m')), mma(kg('dalis_fuzyon_hata_m'))],
     ['<b>Dalış gerçek yatay geçişi [m]</b>', '<b>' + mma(ki('dalis_yatay_gecis_m')) + '</b>',
      '<b>' + mma(kg('dalis_yatay_gecis_m')) + '</b>'],
     ['Durma mesafesi, PX4 [m]', mma(ki('dalis_durma_3b_px4_m')), mma(kg('dalis_durma_3b_px4_m'))],
     ['Durma mesafesi, gerçek [m]', mma(D[D['mod'] == 'ideal'].durma_gercek.tolist()),
      mma(D[D['mod'] == 'gercekci'].durma_gercek.tolist())],
     ['Dalış gerçek dip irtifası [m]', mma(ki('dalis_dip_irtifa_m')), mma(kg('dalis_dip_irtifa_m'))],
     ['Dalışta okunan kare', mma(ki('dalis_okuma_kare'), 0), mma(kg('dalis_okuma_kare'), 0)],
     ['Dalış hattı açısı [°]', mma(ki('dalis_aci_deg'), 1), mma(kg('dalis_aci_deg'), 1)],
     ['LoRa → kalkış tepkisi [s]', mma(ki('lora_kalkis_sn'), 1), mma(kg('lora_kalkis_sn'), 1)],
     ['İki araç en küçük 3B ayrımı [m]', mma([gi(i, 'iki_iha_es_zamanli_ayrim')['en_kucuk_3b_m'] for i in range(1, 11)], 0),
      mma([gg(i, 'iki_iha_es_zamanli_ayrim')['en_kucuk_3b_m'] for i in range(1, 11)], 0)],
     ['Keşif engel payı [m]', mma([gi(i, 'uav0_engel')['en_kucuk_m'] for i in range(1, 11)], 1),
      mma([gg(i, 'uav0_engel')['en_kucuk_m'] for i in range(1, 11)], 1)],
     ['Keşif iniş sapması [m]', mma([gi(i, 'uav0_inis_yatay_m') for i in range(1, 11)], 1),
      mma([gg(i, 'uav0_inis_yatay_m') for i in range(1, 11)], 1)],
     ['Dalış aracı iniş sapması [m]', mma([gi(i, 'uav1_inis_yatay_m') for i in range(1, 11)], 1),
      mma([gg(i, 'uav1_inis_yatay_m') for i in range(1, 11)], 1)],
     ['Toplam görev süresi [s]', mma(ki('toplam_sn'), 0), mma(kg('toplam_sn'), 0)],
     ['Çarpma / ayrım ihlali', 'yok', 'yok'],
    ]
    tablo(doc, TNO['T4'], 'Ana sonuçlar: medyan [en küçük–en büyük]',
          ['Ölçüt', 'İdeal', 'Gerçekçi'], s, [2.5, 2.1, 2.1], 8,
          'Rapor ve tespit ölçütlerinde her iki kolda n = 10. Dalışa ilişkin satırlarda ideal kolda n = 9 '
          '(tohum 6 benzetici başarımı nedeniyle dalışı iptal etmiştir), gerçekçi kolda n = 10. '
          'Toplam görev süresi yalnız 19/19 tamamlayan koşular üzerinden hesaplanmıştır.')

def T5():
    bi, bg = OUT['butce_ideal'], OUT['butce_gercekci']
    ad = ['Kamera + tespit', 'Yaw', 'Pitch', 'Roll', 'Düşey konum', 'Yatay konum']
    s = [[a, f(bi[a]), f(bg[a])] for a in ad]
    s.append(['<b>Bileşenlerin kareköklü toplamı</b>',
              '<b>' + f(math.sqrt(sum(bi[a] ** 2 for a in ad))) + '</b>',
              '<b>' + f(math.sqrt(sum(bg[a] ** 2 for a in ad))) + '</b>'])
    s.append(['<b>Ölçülen toplam hata</b>', '<b>' + f(bi['toplam']) + '</b>', '<b>' + f(bg['toplam']) + '</b>'])
    tablo(doc, TNO['T5'], 'Hata bütçesi: kare başına yatay konum hatasına RMS katkı [m]',
          ['Kaynak', 'İdeal', 'Gerçekçi'], s, [1.5, .85, .95], 7.5,
          f'Tespit edilen kareler üzerinden; ideal n = {bi["n"]}, gerçekçi n = {bg["n"]}. '
          'Katkılar geometrik duyarlılıklarla hesaplanmıştır; bileşenler tam bağımsız olmadığından '
          'kareköklü toplam ölçülen toplamdan bir miktar farklıdır.')

def _kosu_tablo(no, mod, L, baslik):
    s = []
    for i in sorted(L):
        o = L[i]; td = o['td']; g = td['guvenlik_gercek_poz']; r = td['kesif_rapor']
        q = o['kare0']; b = q.beklenen.astype(str) == 'True'
        row = K[(K['mod'] == mod) & (K.tohum == i)]
        kol = lambda c, d=2: (f(float(row[c].iloc[0]), d) if len(row) else '—')
        dur = td['durum'].replace('KESIF INIS YOK', 'keşif inişi yok').replace(
            'DALIS IHA TAMAMLANMADI', 'dalış aracı inişi yok').replace('TAMAM', 'tamam')
        if mod == 'ideal' and i == 6: dur = 'dalış iptal (RTF)'
        s.append([str(i), dur, f"{td['gorev_cizelgesi']['tamamlanan_faz']}/19",
                  f(r['son_hata_m']), f(r['son_s95_m']), str(r['son_n_obs']),
                  f"{b.sum() and (b & (q.n_det > 0)).sum()}/{b.sum()}",
                  kol('dalis_fuzyon_hata_m'), kol('dalis_yatay_gecis_m'), kol('dalis_dip_irtifa_m', 1),
                  f(g['iki_iha_es_zamanli_ayrim']['en_kucuk_3b_m'], 0),
                  f(g['uav0_engel']['en_kucuk_m'], 1)])
    tablo(doc, no, baslik,
          ['Tohum', 'Sonuç', 'Faz', 'Hata\n[m]', 'σ95\n[m]', '<i>n</i>', 'Tespit',
           'Füzyon\n[m]', 'Geçiş\n[m]', 'Dip\n[m]', 'Ayrım\n[m]', 'Engel\n[m]'],
          s, [.62, 1.15, .45, .55, .5, .35, .62, .6, .55, .5, .55, .55], 7.5,
          '“Hata” ve “σ95” son LoRa raporuna, <i>n</i> füzyondaki gözlem sayısına, “Geçiş” dalışın işarete gerçek '
          'yatay geçişine, “Dip” gerçek dip irtifasına aittir. Tüm gerçek değerler Gazebo pozundandır.')

def T6(): _kosu_tablo(TNO['T6'], 'gercekci', GE, 'Gerçekçi kol: koşu başına sonuçlar')
def T7(): _kosu_tablo(TNO['T7'], 'ideal', ID, 'İdeal kol: koşu başına sonuçlar')

def T8():
    s = []
    for i in range(1, 7):
        kp = D[(D['mod'] == 'kapali') & (D.toh == i)].iloc[0]
        ac = D[(D['mod'] == 'acik') & (D.toh == i)].iloc[0]
        s.append([str(i), f(kp.td), f(kp.e), f(ac.td), f(ac.e), f(abs(ac.kayma))])
    kp = D[D['mod'] == 'kapali']; ac = D[D['mod'] == 'acik']
    s.append(['<b>Medyan</b>', '<b>' + f(kp.td.median()) + '</b>', f(kp.e.median()),
              '<b>' + f(ac.td.median()) + '</b>', f(ac.e.median()), f(ac.kayma.abs().median())])
    tablo(doc, TNO['T8'], 'Eşli deney: dalışta yanal düzeltmenin etkisi',
          ['Tohum', 'Kapalı:\ngeçiş [m]', 'Kapalı:\nrapor [m]', 'Açık:\ngeçiş [m]', 'Açık:\nrapor [m]',
           'Açık:\n|kayma| [m]'], s, [.5, .62, .62, .62, .62, .62], 7.5,
          'Aynı altı tohum, gerçekçi mod, yalnız yanal düzeltme değişkendir. “Rapor”, o koşudaki keşif hedef '
          'kestiriminin hatasıdır; tohumlanmayan gürültü nedeniyle iki kolda farklıdır. Tam Mann–Whitney U '
          'testi <i>p</i> = 0,026.')

def T9():
    s = [['alan_tarama', 'tarama planı ve şerit geometrisi', '87'],
         ['yer_gorevi', 'kalkış, dönüş ve iniş görevi', '83'],
         ['gorev_cember_dalis', 'dalış planı, durma, yanal düzeltme', '49'],
         ['kesif_inis', 'rüzgâra duyarlı iniş seçimi', '47'],
         ['senaryo', 'tohumlu senaryo üretimi', '43'],
         ['el_firlatma', 'el fırlatma dizisi', '29'],
         ['qr_pass', 'geçiş ve taşıma denetimleri', '26'],
         ['lora_tarama_zincir', 'tarama → tespit → röle zinciri', '26'],
         ['ayrim', 'iki araç ayrım denetimi', '18'],
         ['gorev_paneli', 'görev durum yayıncısı', '9'],
         ['lora_relay', 'gecikme ve kayıp istatistiği', '—']]
    tablo(doc, TNO['T9'], 'Uçuş öncesi yazılım doğrulaması', ['Test', 'Kapsam', 'Doğrulama'], s,
          [.95, 1.45, .75], 7.5,
          '<i>lora_relay</i> doğrulama saymaz, istatistik üretir: 1000 pakette kayıp %2,8, röle gecikmesi '
          'ortalama 49,9 ms, uçtan uca p50 93,8 / p95 161,7 ms.')

TABLOLAR = dict(T1=T1, T2=T2, T3=T3, T4=T4, T5=T5, T6=T6, T7=T7, T8=T8, T9=T9)

# ---------------------------------------------------------------- belge
doc = Document()
st = doc.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
st.paragraph_format.space_after = Pt(0)

s0 = doc.sections[0]
s0.page_width, s0.page_height = Inches(8.5), Inches(11)
s0.top_margin, s0.bottom_margin = Inches(.75), Inches(1.0)
s0.left_margin = s0.right_margin = Inches(.625)
sutun(s0, 1)

p_(doc, icerik.BASLIK, size=20, align=AL.CENTER, indent=0, space_after=10)
p_(doc, icerik.YAZAR, size=11, align=AL.CENTER, indent=0, space_after=2)
for satir in icerik.KURUM.split('\n'):
    p_(doc, satir, size=9, align=AL.CENTER, indent=0, space_after=0, italic=True)
p_(doc, '', size=9, indent=0, space_after=8)

yeni_bolum(doc, 2)
p = doc.add_paragraph(); p.alignment = AL.JUSTIFY
p.paragraph_format.first_line_indent = Inches(.2); p.paragraph_format.space_after = Pt(6)
r = p.add_run('Öz—'); r.bold = True; r.italic = True; r.font.size = Pt(9); r.font.name = 'Times New Roman'
r = p.add_run(icerik.OZ); r.bold = True; r.italic = True; r.font.size = Pt(9); r.font.name = 'Times New Roman'
p = doc.add_paragraph(); p.alignment = AL.JUSTIFY
p.paragraph_format.first_line_indent = Inches(.2); p.paragraph_format.space_after = Pt(6)
r = p.add_run('Anahtar Kelimeler—'); r.bold = True; r.italic = True; r.font.size = Pt(9); r.font.name = 'Times New Roman'
r = p.add_run(icerik.ANAHTAR); r.bold = True; r.italic = True; r.font.size = Pt(9); r.font.name = 'Times New Roman'
p = doc.add_paragraph(); p.alignment = AL.JUSTIFY
p.paragraph_format.first_line_indent = Inches(.2); p.paragraph_format.space_after = Pt(8)
r = p.add_run('Abstract—'); r.bold = True; r.italic = True; r.font.size = Pt(9); r.font.name = 'Times New Roman'
r = p.add_run(icerik.ABSTRACT); r.bold = True; r.italic = True; r.font.size = Pt(9); r.font.name = 'Times New Roman'

NO = {}
_k = _t = 0
TNO = {}
for _b in icerik.GOVDE:
    if _b[0] == 'fig': _k += 1; NO[_b[1]] = _k
    elif _b[0] == 'tbl': _t += 1; TNO[_b[1]] = ROMEN[_t - 1]
def coz(t):
    t = re.sub(r'\{(f\d\d_[a-z_0-9]+)\}', lambda m: str(NO.get(m.group(1), '?')), t)
    return re.sub(r'\{(T\d)\}', lambda m: TNO.get(m.group(1), '?'), t)

h1n = h2n = sekil_no = 0
sut = 2
for blok in icerik.GOVDE:
    tur = blok[0]
    if tur == 'h1':
        h1n += 1; h2n = 0
        if sut != 2: yeni_bolum(doc, 2); sut = 2
        p = doc.add_paragraph(); p.alignment = AL.CENTER
        p.paragraph_format.space_before = Pt(12); p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(f'{ROMEN[h1n-1]}.  {kucukbuyuk(blok[1])}')
        r.font.size = Pt(10); r.font.name = 'Times New Roman'
    elif tur == 'h2':
        h2n += 1
        p = doc.add_paragraph(); p.alignment = AL.LEFT
        p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(f'{chr(64+h2n)}.  {blok[1]}')
        r.font.size = Pt(10); r.font.name = 'Times New Roman'; r.italic = True
    elif tur == 'p':
        p_(doc, coz(blok[1]), size=10, space_after=4)
    elif tur == 'liste':
        for k, m in enumerate(blok[1], 1):
            pp = p_(doc, coz(f'{k})\t{m}'), size=10, space_after=3, indent=0)
            pp.paragraph_format.left_indent = Inches(.22)
            pp.paragraph_format.first_line_indent = Inches(-.22)
    elif tur == 'fig':
        sekil_no += 1
        ad, alt, gen = blok[1], blok[2], blok[3]
        if gen == 2:
            yeni_bolum(doc, 1); sut = 1
            sekil(doc, ad, coz(alt), sekil_no, 6.9)
            yeni_bolum(doc, 2); sut = 2
        else:
            sekil(doc, ad, coz(alt), sekil_no, 3.4)
    elif tur == 'tbl':
        ad = blok[1]
        genis = ad in ('T3', 'T4', 'T6', 'T7')
        if genis:
            yeni_bolum(doc, 1); sut = 1
            TABLOLAR[ad]()
            yeni_bolum(doc, 2); sut = 2
        else:
            TABLOLAR[ad]()

if sut != 2: yeni_bolum(doc, 2)
p = doc.add_paragraph(); p.alignment = AL.CENTER
p.paragraph_format.space_before = Pt(12); p.paragraph_format.space_after = Pt(4)
r = p.add_run('KAYNAKLAR'); r.font.size = Pt(10); r.font.name = 'Times New Roman'
for i, k in enumerate(icerik.KAYNAKLAR, 1):
    pp = p_(doc, f'[{i}]\t{k}', size=8, space_after=2, indent=0)
    pp.paragraph_format.left_indent = Inches(.25)
    pp.paragraph_format.first_line_indent = Inches(-.25)

W = sys.argv[1] if len(sys.argv) > 1 else H
doc.save(W + '/makale.docx')
print('yazildi:', W + '/makale.docx', 'sekil', sekil_no)
