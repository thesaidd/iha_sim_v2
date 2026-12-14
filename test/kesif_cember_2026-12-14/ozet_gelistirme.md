| koşu | tohum | marker–merkez m | sonuç | kare iletimi | geçerli | tespit hattı (uçuş sırası) | tespit/beklenen kare (≥ 15 px) | tümü | sahte | kenar px |
|---|---|---|---|---|---|---|---|---|---|---|
| k1 | 1 | 34.8 | TAMAM | %83 | evet | 2 | 8/8 | 8/8 | 0/2411 | 29.6 |
| k2 | 2 | 92.9 | TAMAM | %90 | evet | 2 | 25/25 | 25/34 | 0/3133 | 34.7 |
| k3 | 3 | 46.3 | TAMAM | %64 | **hayır** | 2 | 15/15 | 15/15 | 0/1799 | 33.7 |
| k4 | 4 | 46.2 | TAMAM | %42 | **hayır** | 2 | 10/10 | 10/12 | 0/1355 | 34.0 |
| k5 | 5 | 75.0 | TAMAM | %22 | **hayır** | 2 | 1/1 | 1/1 | 0/529 | 21.4 |

| koşu | ray-cast medyan m (PX4 poz) | ray-cast gerçek pozla m | PnP medyan m | PX4 \|roll\|/\|pitch\|/\|yaw\| ° | son rapor hata m | σ95 m | n_obs | hata ≤ σ95 |
|---|---|---|---|---|---|---|---|---|
| k1 | 0.96 | 0.03 | 0.23 | 0.41/0.11/0.07 | **0.96** | 2.31 | 8 | %100 |
| k2 | 0.73 | 0.08 | 0.83 | 0.21/0.30/0.13 | **0.73** | 1.69 | 25 | %100 |
| k3 | 0.25 | 0.05 | 0.52 | 0.03/0.05/0.45 | **0.25** | 1.82 | 15 | %100 |
| k4 | 0.42 | 0.04 | 0.29 | 0.18/0.07/0.53 | **0.38** | 1.91 | 10 | %100 |
| k5 | 2.32 | 0.06 | 2.02 | 0.33/0.06/1.06 | **2.32** | 6.04 | 1 | %100 |

| koşu | transit+tarama başı s | tespit s | 250 m ayrılma (tespitten) s | iniş yönü ° | iniş–kalkış noktası m | disarm | toplam s | RTF |
|---|---|---|---|---|---|---|---|---|
| k1 | 57 | 185 | 17.8 | 270 | 4.4 | normal | 381 | 1.00 |
| k2 | 56 | 180 | 18.6 | 270 | 4.0 | normal | 410 | 0.99 |
| k3 | 56 | 186 | 22.2 | 270 | 19.9 | normal | 386 | 0.99 |
| k4 | 57 | 276 | 18.0 | 270 | 2.1 | normal | 502 | 0.99 |
| k5 | 57 | 174 | 21.2 | 270 | 5.4 | normal | 410 | 0.99 |

Özet yalnız geçerli koşular (kare iletimi ≥ %75): k1, k2 (n=2)

- Görev başarısı: 2/2
- Tespit (beklenen, marker ≥ 15 px): 33/33; tüm beklenen kareler 33/42; sahte tespit 0/5544 kare
- Son rapor hatası: medyan 0.84 m, en çok 0.96 m (n=2); σ95 medyan 2.00 m; tüm raporlarda hata ≤ σ95 oranı en az %100
- Ray-cast kare medyanı (koşu medyanlarının medyanı): PX4 pozla 0.84 m, gerçek pozla 0.05 m
- Çemberden 250 m ayrılma: medyan 18.2 s, en çok 18.6 s
- İniş: kalkış noktasına medyan 4.2 m, en çok 4.4 m; devrilme 0; zorla disarm 0
- Toplam görev süresi: medyan 396 s, RTF ort 0.99
