"""Uçuşta denenmemiş değişikliklerin koşu başına doğrulaması (iyileştirme 2026-12-16)."""
import sys, os, re, json, math, numpy as np
from pyulog import ULog
W_NED = (0.0, -4.0)   # baslatma.log: rüzgâr ENU (-4, 0) → NED kuzey 0, doğu −4 (batıya eser)
satirlar = []
for K in sys.argv[1:]:
    r = {"kosu": os.path.basename(K), "durum": open(K + "/DURUM").read().strip()}
    k0 = open(K + "/kalkis0.log", encoding="utf-8").read()
    m = re.search(r"Hold merkezi → \(([-\d.]+), ([-\d.]+)\).*?: (\w+); engel açıklığı ([\d.]+) m \((\w+)\)", k0)
    r["hold"] = m.groups() if m else None
    ki = open(K + "/kesif_inis.log", encoding="utf-8").read()
    m = re.search(r"PX4 rüzgâr kestirimi: kuzey ([-\d.]+), doğu ([-\d.]+) m/s \(([\d.]+) m/s\)", ki)
    r["px4_ruzgar"] = tuple(map(float, m.groups())) if m else None
    j = json.load(open(K + "/kesif_inis.json"))
    yon = j["plan"]["inis_yonu_deg"]; r["yon"] = yon; r["kuyruk_px4"] = j["plan"].get("kuyruk_m_s")
    r["kuyruk_ayar"] = W_NED[0] * math.cos(math.radians(yon)) + W_NED[1] * math.sin(math.radians(yon))
    r["boyuna"] = j["inis"]["boyuna_m"]; r["yanal"] = j["inis"]["yanal_m"]; r["kalkisa"] = j["inis"]["kalkis_noktasina_m"]
    td = json.load(open(K + "/tam_degerlendirme.json"))
    g = td["guvenlik_gercek_poz"]
    r["engel_min"] = g["uav0_engel"]["en_kucuk_m"]; r["engel_ad"] = g["uav0_engel"]["engel"]
    r["direk_D"] = g["uav0_engel"].get("tum", {}).get("direk_D")
    r["ihlaller"] = g["ihlaller"]; r["ihlal_yok"] = td["carpma_ve_ihlal_yok"]
    r["inis_yatay_gercek"] = g["uav0_inis_yatay_m"]
    kr = td["kesif_rapor"]; r.update({"rap_n": kr["n"], "son_hata": kr["son_hata_m"], "son_s95": kr["son_s95_m"],
                                      "s95_oran": kr["s95_icinde_oran"]})
    hr = json.load(open(K + "/aruco_log/home_ref.json"))
    r["home_bias_kest"] = hr["bias_ne_m"]
    S = json.load(open(K + "/senaryo.json"))["dunya"]["orijin"]
    gp = ULog(K + "/uav0.ulg", ["sensor_gps"]).get_dataset("sensor_gps").data
    t = gp["timestamp"] * 1e-6; sel = t < t[0] + 10
    lat = gp["latitude_deg"]; lon = gp["longitude_deg"]
    r["home_bias_gercek"] = [(lat[sel].mean() - S["lat"]) * 111195.0,
                             (lon[sel].mean() - S["lon"]) * 111195.0 * math.cos(math.radians(S["lat"]))]
    gl = open(K + "/aruco_geolocator.log", encoding="utf-8").read()
    m = re.search(r"dedektör ön ayarı: (\S+)", gl); r["preset"] = m.group(1) if m else None
    m = re.search(r"kalkış noktası düzeltmesi: (.*)", gl); r["home_not"] = m.group(1)[:120] if m else None
    satirlar.append(r)
    print(json.dumps(r, ensure_ascii=False, default=float))
json.dump(satirlar, open(os.environ.get("OUT", "/dev/null"), "w"), ensure_ascii=False, indent=1, default=float)
