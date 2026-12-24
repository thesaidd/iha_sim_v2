# IEEE biçimli makale (Türkçe)

- `makale.docx` — iki sütunlu IEEE düzeni, Times New Roman, 15 sayfa, ~7450 kelime.
- `makale.pdf` — aynı belgenin Word ile üretilmiş PDF'i.
- `sekiller/` — 14 şekil, 450 dpi PNG (IEEE sütun genişlikleri: 3,45″ ve 7,08″).
- `uretim/` — üretim betikleri.

## İçerik
9 tablo, 14 şekil, 22 kaynak (tümü Crossref ile doğrulandı). Tüm sayılar
`docs/sonuclar/makale/kosular.csv` ve koşuların ham çıktılarından **yeniden
hesaplanmıştır**; tablolar betik içinde veriden üretilir, elle yazılmaz.

## Yeniden üretim
Betikler yalıtılmış bir venv ister (sistem Python'unda numpy1/numpy2 karışımı
pandas ve matplotlib'i kırıyor):

```
python3 -m venv v && v/bin/pip install python-docx matplotlib pandas numpy pymupdf pillow pyulog
PYTHONNOUSERSITE=1 v/bin/python yukle.py      # veri.pkl  (32 koşu)
PYTHONNOUSERSITE=1 v/bin/python an1.py        # kare.pkl  (hata bütçesi)
PYTHONNOUSERSITE=1 v/bin/python an2.py        # dalis.pkl (ENU'da ıskalama)
PYTHONNOUSERSITE=1 v/bin/python an3.py        # vek.pkl   (geometrik model)
PYTHONNOUSERSITE=1 v/bin/python an4.py        # yaw.pkl   (.ulg sapma)
PYTHONNOUSERSITE=1 v/bin/python sekil.py      # fig/f01..f14
PYTHONNOUSERSITE=1 v/bin/python yap.py <dizin># makale.docx
```

DOCX → PDF dönüşümü Word COM ile yapıldı (makinede pdflatex/pandoc/libreoffice yok):

```
powershell.exe -NoProfile -Command "$w=New-Object -ComObject Word.Application; $w.Visible=$false; $d=$w.Documents.Open('<yol>\makale.docx'); $d.SaveAs([ref]'<yol>\makale.pdf',[ref]17); $d.Close($false); $w.Quit()"
```

Word COM yalnız Windows yolunu görebildiğinden çalışma dizini
`/mnt/c/Users/<kullanıcı>/AppData/Local/Temp/mkpdf` seçilmiştir.

## Yazar alanı
`uretim/icerik.py` içindeki `YAZAR` ve `KURUM` yer tutucudur; doldurulup
`yap.py` yeniden koşulmalıdır.
