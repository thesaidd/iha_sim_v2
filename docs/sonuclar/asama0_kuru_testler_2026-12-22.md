# Aşama 0 — ROS'lu kuru testler (2026-12-22)

Commit `390198e` (etiket `pre-dalis-2026-12-21`), Ubuntu 24.04 (WSL2), ROS 2 Jazzy. Uçuş/SITL yok.

| Test | Sonuç | Ölçüm |
|---|---|---|
| alan_tarama | geçti | 87 doğrulama |
| qr_pass | geçti | 26 doğrulama |
| lora_tarama_zincir | geçti | 26 doğrulama |
| gorev_cember_dalis | geçti | 26 doğrulama |
| lora_relay | tamamlandı (çıkış kodu 0) | 1000 → 972 paket, kayıp %2,8 (istenen %3); röle gecikmesi ort. 49,9 ms; uçtan uca p50 93,8 / p95 161,7 ms |
| kesif_inis | geçti | 47 doğrulama |
| senaryo | geçti | 43 doğrulama |
| gorev_paneli | geçti | 9 doğrulama |

- `lora_relay_test.py` doğrulama saymaz, istatistik basar. LoRa sayıları **model çıktısıdır**, radyo ölçümü değildir.
- qr_pass, lora_tarama_zincir, lora_relay ve kesif_inis `~/venv_iha` ile; öteki dördü bapp `.venv-ros` ile koştu.
  İlk denemede bu dördü `ModuleNotFoundError: bap_geo` ile düşmüştü (`~/bapp` kurulu değildi).
- bapp'in kendi testleri: 351 geçti, 2 atlandı, 1 düştü (sistem matplotlib'i numpy 2 ile uyumsuz). `.venv-ros`'a
  matplotlib 3.11.2 kurulduktan sonra düşen testin dosyası yeniden koşuldu: 21/21 geçti.
