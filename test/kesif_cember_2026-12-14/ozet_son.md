| koşu | tohum | marker–merkez m | sonuç | kare iletimi | geçerli | tespit hattı (uçuş sırası) | tespit/beklenen kare (≥ 15 px) | tümü | sahte | kenar px |
|---|---|---|---|---|---|---|---|---|---|---|
| k1b | 1 | 34.8 | TAMAM | %83 | evet | 3 | 31/31 | 31/31 | 0/3786 | 33.6 |
| k2b | 2 | 92.9 | TAMAM | %96 | evet | 2 | 36/36 | 36/45 | 0/3890 | 34.5 |
| k3b | 3 | 46.3 | TAMAM | %89 | evet | 2 | 32/33 | 32/33 | 0/3281 | 33.8 |
| k4b | 4 | 46.2 | TAMAM | %87 | evet | 1 | 28/29 | 28/29 | 0/3332 | 33.9 |
| k5b | 5 | 75.0 | TAMAM | %84 | evet | 2 | 21/21 | 21/25 | 0/3258 | 32.9 |

| koşu | ray-cast medyan m (PX4 poz) | ray-cast gerçek pozla m | PnP medyan m | PX4 \|roll\|/\|pitch\|/\|yaw\| ° | son rapor hata m | σ95 m | n_obs | hata ≤ σ95 |
|---|---|---|---|---|---|---|---|---|
| k1b | 0.39 | 0.05 | 0.40 | 0.21/0.01/0.20 | **0.40** | 1.65 | 31 | %100 |
| k2b | 0.54 | 0.05 | 0.71 | 0.26/0.05/0.44 | **0.54** | 1.65 | 36 | %100 |
| k3b | 0.64 | 0.07 | 0.90 | 0.24/0.10/0.44 | **0.61** | 1.70 | 32 | %100 |
| k4b | 0.96 | 0.05 | 1.03 | 0.08/0.44/0.56 | **0.97** | 1.68 | 28 | %100 |
| k5b | 1.02 | 0.05 | 1.12 | 0.11/0.42/0.58 | **1.04** | 1.74 | 21 | %100 |

| koşu | transit+tarama başı s | tespit s | 250 m ayrılma (tespitten) s | iniş yönü ° | iniş–kalkış noktası m | disarm | toplam s | RTF |
|---|---|---|---|---|---|---|---|---|
| k1b | 56 | 298 | 34.8 | 35 | 1.7 | normal | 556 | 1.00 |
| k2b | 56 | 227 | 18.5 | 270 | 3.6 | normal | 454 | 1.00 |
| k3b | 51 | 230 | 22.4 | 270 | 13.1 | normal | 428 | 1.00 |
| k4b | 56 | 176 | 34.8 | 35 | 7.2 | normal | 427 | 1.00 |
| k5b | 56 | 228 | 18.1 | 35 | 3.3 | normal | 458 | 1.00 |

Özet yalnız geçerli koşular (kare iletimi ≥ %75): k1b, k2b, k3b, k4b, k5b (n=5)

- Görev başarısı: 5/5
- Tespit (beklenen, marker ≥ 15 px): 148/150; tüm beklenen kareler 148/163; sahte tespit 0/17547 kare
- Son rapor hatası: medyan 0.61 m, en çok 1.04 m (n=5); σ95 medyan 1.68 m; tüm raporlarda hata ≤ σ95 oranı en az %100
- Ray-cast kare medyanı (koşu medyanlarının medyanı): PX4 pozla 0.64 m, gerçek pozla 0.05 m
- Çemberden 250 m ayrılma: medyan 22.4 s, en çok 34.8 s
- İniş: kalkış noktasına medyan 3.6 m, en çok 13.1 m; devrilme 0; zorla disarm 0
- Toplam görev süresi: medyan 454 s, RTF ort 1.00
