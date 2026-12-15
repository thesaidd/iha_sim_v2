#!/usr/bin/env python3
"""
gorev_durum.py — görev demosunun (2026-11-24) faz/olay yayıncısı: `/gorev/durum` (std_msgs/String, JSON, 2 Hz).

Faz kaynakları (tek otorite bu düğüm; hepsi olay dosyasına da yazılır):
  - olay dosyası (JSONL; `gorev.sh` ve `kesif_inis.py` ekler): hazirlik, kesif_kalkis, tarama, kesif_donus, kesif_inis,
    kesif_disarm, tamam, hata
  - konular: /hedef_konum (uav0 geolocator JSON, ilk mesaj → tespit), /bap/hedef_rapor_role (LoRa röle çıkışı, ilk →
    rapor_gonderildi), /bap/uav1/okuma (kamikaze kamerası JSON)
  - /tmp/lora_yaklasma.log satırları (kamikaze): KALKIŞ KOMUTU → kamikaze_kalkis, KALKIŞ İRTİFASI → yaklasma,
    HAT GİRİŞİ → dalis, KAMİKAZE OKUDU → okuma, DURDU → tirmanis, DÖNÜŞ bacağı 1 → kamikaze_donus,
    GÖREV DEVRİ → kamikaze_inis, DISARM ✔ → kamikaze_disarm
Geçerli faz = zamanca en son olay (okuma dalış sırasında gelebilir; sıra değil zaman esas).

/gorev/durum JSON şeması:
  {"faz": str, "faz_no": int (FAZLAR dizini; bilinmeyen -1), "fazlar": [str], "aciklama": str,
   "t": duvar saati [s], "gorev_sn": hazirlik'tan beri [s] | null,
   "faz_zamanlari": {faz: gorev_sn},                    # her fazın İLK görüldüğü an
   "olaylar": [{"t", "gorev_sn", "faz", "aciklama", "kaynak"}]  (son 40),
   "tespit": {"ilk_gorev_sn", "kenar_px", "x_kuzey", "y_dogu"} | null,
   "tahmin": {"x_kuzey", "y_dogu", "lat", "lon", "s95", "n_obs", "kenar_px", "yas_sn"} | null,   # uav0 füzyonu (son)
   "lora": {"n": int, "son_yas_sn", "rapor": {"id", "lat", "lon", "alt", "sigma_n", "sigma_e", "n_obs", "t_px4_ms"}} | null,
   "okuma": {"n": int, "ilk_gorev_sn", "icerik", "kenar_px", "lat", "lon", "yas_sn"} | null}
"""
import argparse
import collections
import json
import os
import struct
import time

import rclpy
from rclpy.node import Node
from std_msgs.msg import String, UInt8MultiArray

FAZLAR = ["hazirlik", "kesif_kalkis", "tarama", "tespit", "rapor_gonderildi", "kesif_cikis", "kesif_cember_disi",
          "kesif_donus", "kesif_inis", "kesif_disarm", "kamikaze_kalkis", "yaklasma", "dalis", "okuma", "tirmanis", "kamikaze_donus",
          "kamikaze_inis", "kamikaze_disarm", "tamam"]
LOG_FAZ = [("KALKIŞ KOMUTU", "kamikaze_kalkis"), ("KALKIŞ İRTİFASI", "yaklasma"), ("HAT GİRİŞİ", "dalis"),
           ("KAMİKAZE OKUDU", "okuma"), ("DURDU:", "tirmanis"), ("DÖNÜŞ bacağı 1", "kamikaze_donus"),
           ("GÖREV DEVRİ", "kamikaze_inis"), ("DISARM ✔", "kamikaze_disarm")]
RAPOR_FORMAT = "<BiiiHHbHI"                                # bap_geo.pipeline.TargetReport (24 bayt)


def rapor_coz(b):
    mid, lat, lon, alt, sn, se, rho, n, t = struct.unpack(RAPOR_FORMAT, bytes(b[:struct.calcsize(RAPOR_FORMAT)]))
    return {"id": mid, "lat": lat * 1e-7, "lon": lon * 1e-7, "alt": alt / 100.0, "sigma_n": sn / 100.0,
            "sigma_e": se / 100.0, "rho": rho / 127.0, "n_obs": n, "t_px4_ms": t}


class GorevDurum(Node):
    def __init__(self, a):
        super().__init__("gorev_durum")
        self.a = a
        self.olaylar = collections.deque(maxlen=40)
        self.faz_zaman = {}
        self.faz, self.aciklama, self.son_t, self.t0 = "hazirlik", "", 0.0, None
        self.tespit = self.tahmin = self.lora = self.okuma = None
        self.ofs_olay = 0
        self.ofs_log, self.ino_log = 0, None
        self.create_subscription(String, a.geo_konu, self.on_geo, 10)
        self.create_subscription(UInt8MultiArray, a.rapor_konu, self.on_rapor, 10)
        self.create_subscription(String, a.okuma_konu, self.on_okuma, 10)
        self.pub = self.create_publisher(String, "/gorev/durum", 10)
        self.create_timer(1.0 / a.hz, self.tick)     # olay dosyası baştan okunur (geç başlasa da geçmiş görünür)

    # ---- olay kaydı ----
    def gsn(self, t):
        return None if self.t0 is None else round(t - self.t0, 1)

    def ekle(self, faz, aciklama, kaynak, t=None, yaz=True):
        if yaz:
            self.olay_dosyasi_oku()                  # başka süreçlerin eklediklerini atlamadan önce oku
        t = time.time() if t is None else t
        if faz == "hazirlik" and self.t0 is None:
            self.t0 = t
        if faz not in self.faz_zaman:
            self.faz_zaman[faz] = self.gsn(t)
        if t >= self.son_t:
            self.faz, self.aciklama, self.son_t = faz, aciklama, t
        self.olaylar.append({"t": round(t, 3), "gorev_sn": self.gsn(t), "faz": faz, "aciklama": aciklama, "kaynak": kaynak})
        self.get_logger().info(f"[{faz}] {aciklama}")
        if yaz and self.a.olay_dosya:
            with open(self.a.olay_dosya, "a") as f:
                f.write(json.dumps({"t": round(t, 3), "faz": faz, "aciklama": aciklama, "kaynak": kaynak},
                                   ensure_ascii=False) + "\n")
            self.ofs_olay = os.path.getsize(self.a.olay_dosya)   # kendi satırımızı yeniden okuma

    def olay_dosyasi_oku(self):
        p = self.a.olay_dosya
        if not p or not os.path.exists(p) or os.path.getsize(p) <= self.ofs_olay:
            return
        with open(p) as f:
            f.seek(self.ofs_olay)
            veri = f.read()
        tam, _, kalan = veri.rpartition("\n")
        self.ofs_olay += len((tam + "\n").encode()) if tam else 0
        for satir in tam.splitlines():
            try:
                o = json.loads(satir)
            except json.JSONDecodeError:
                continue
            self.ekle(o.get("faz", "?"), o.get("aciklama", ""), o.get("kaynak", "dosya"), o.get("t"), yaz=False)

    def yaklasma_logu_oku(self):
        p = self.a.yaklasma_log
        if not os.path.exists(p):
            return
        st = os.stat(p)
        if self.ino_log != st.st_ino or st.st_size < self.ofs_log:     # limit_log döndürdü / yeni dosya
            self.ino_log, self.ofs_log = st.st_ino, 0
        if st.st_size <= self.ofs_log:
            return
        with open(p, errors="replace") as f:
            f.seek(self.ofs_log)
            veri = f.read()
        tam, _, _ = veri.rpartition("\n")
        if not tam:
            return
        self.ofs_log += len((tam + "\n").encode())
        for satir in tam.splitlines():
            for anahtar, faz in LOG_FAZ:
                if anahtar in satir:
                    if faz == "okuma" and "okuma" in self.faz_zaman:
                        break
                    metin = satir.split("  ", 1)[-1].strip()
                    self.ekle(faz, metin[:200], "lora_yaklasma")
                    break

    # ---- konular ----
    def on_geo(self, m):
        try:
            d = json.loads(m.data)
        except json.JSONDecodeError:
            return
        if self.tespit is None:
            self.tespit = {"ilk_gorev_sn": self.gsn(time.time()), "kenar_px": d.get("kenar_px"),
                           "x_kuzey": d.get("x_kuzey"), "y_dogu": d.get("y_dogu")}
            self.ekle("tespit", f"keşif kamerası {d.get('icerik')} buldu: kenar {d.get('kenar_px', 0):.1f} px, "
                      f"ilk kestirim N {d.get('x_kuzey', 0):.1f} E {d.get('y_dogu', 0):.1f} m", "aruco_geolocator")
        self.tahmin = {"x_kuzey": d.get("x_kuzey"), "y_dogu": d.get("y_dogu"), "lat": d.get("lat"), "lon": d.get("lon"),
                       "s95": d.get("s95"), "n_obs": d.get("n_obs"), "kenar_px": d.get("kenar_px"), "_t": time.time()}

    def on_rapor(self, m):
        try:
            r = rapor_coz(m.data)
        except struct.error:
            return
        n = 1 if self.lora is None else self.lora["n"] + 1
        if self.lora is None:
            self.ekle("rapor_gonderildi", f"LoRa raporu kamikazeye ulaştı: id {r['id']}, ({r['lat']:.7f}, {r['lon']:.7f}), "
                      f"σ {r['sigma_n']:.2f}/{r['sigma_e']:.2f} m, n={r['n_obs']}", "lora_relay")
        self.lora = {"n": n, "rapor": r, "_t": time.time()}

    def on_okuma(self, m):
        try:
            d = json.loads(m.data)
        except json.JSONDecodeError:
            return
        n = 1 if self.okuma is None else self.okuma["n"] + 1
        ilk = self.gsn(time.time()) if self.okuma is None else self.okuma["ilk_gorev_sn"]
        if self.okuma is None and "okuma" not in self.faz_zaman:
            self.ekle("okuma", f"kamikaze kamerası {d.get('icerik')} okudu: kenar {d.get('kenar_px', 0):.1f} px",
                      "aruco_geolocator_uav1")
        self.okuma = {"n": n, "ilk_gorev_sn": ilk, "icerik": d.get("icerik"), "kenar_px": d.get("kenar_px"),
                      "lat": d.get("lat"), "lon": d.get("lon"), "_t": time.time()}

    # ---- yayın ----
    @staticmethod
    def _yas(d):
        if d is None:
            return None
        out = {k: v for k, v in d.items() if k != "_t"}
        out["yas_sn"] = round(time.time() - d["_t"], 1)
        return out

    def tick(self):
        self.olay_dosyasi_oku()
        self.yaklasma_logu_oku()
        lora = None
        if self.lora is not None:
            lora = {"n": self.lora["n"], "son_yas_sn": round(time.time() - self.lora["_t"], 1), "rapor": self.lora["rapor"]}
        msg = {"faz": self.faz, "faz_no": FAZLAR.index(self.faz) if self.faz in FAZLAR else -1, "fazlar": FAZLAR,
               "aciklama": self.aciklama, "t": round(time.time(), 3), "gorev_sn": self.gsn(time.time()),
               "faz_zamanlari": self.faz_zaman, "olaylar": list(self.olaylar), "tespit": self.tespit,
               "tahmin": self._yas(self.tahmin), "lora": lora, "okuma": self._yas(self.okuma)}
        self.pub.publish(String(data=json.dumps(msg, ensure_ascii=False)))
        if self.a.durum_dosya:                       # son durum (panel ROS'suz da okuyabilsin)
            tmp = self.a.durum_dosya + ".tmp"
            with open(tmp, "w") as f:
                json.dump(msg, f, ensure_ascii=False)
            os.replace(tmp, self.a.durum_dosya)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--olay-dosya", required=True, help="görev olayları JSONL (gorev.sh / kesif_inis.py ekler)")
    ap.add_argument("--durum-dosya", default=None, help="son /gorev/durum JSON'unun dosya kopyası")
    ap.add_argument("--yaklasma-log", default="/tmp/lora_yaklasma.log")
    ap.add_argument("--geo-konu", default="/hedef_konum")
    ap.add_argument("--rapor-konu", default="/bap/hedef_rapor_role")
    ap.add_argument("--okuma-konu", default="/bap/uav1/okuma")
    ap.add_argument("--hz", type=float, default=2.0)
    a = ap.parse_args()
    rclpy.init()
    node = GorevDurum(a)
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
