#!/usr/bin/env python3
"""gorev_paneli_test.py — görev paneli kuru testi (sim gerekmez).

1. Çizim: sahte durum (sentetik kamera kareleri + araç verisi + LoRa raporu) → PNG; ArUco kutusu bulundu mu,
   kare boyutu sabit mi, boş durumda çöküyor mu.
2. ROS uçtan uca: sahte yayıncılar (Image, px4_msgs, /gorev/durum, /hedef_konum, LoRa paketleri) + panel
   `--headless --tek-kare` alt süreci → PNG yazıldı mı.
Çıktılar: /tmp/gorev_paneli_test/{cizim,bos,ros}.png
Ortam: ROS Jazzy + ~/ros2_ws kaynaklanmış, Python = bapp .venv-ros.
Kullanım: ~/bapp/.venv-ros/bin/python gorev_paneli_test.py [--ros-yok]
"""
import argparse
import json
import math
import os
import subprocess
import sys
import time

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gorev_paneli as gp  # noqa: E402

OUT = "/tmp/gorev_paneli_test"
n_ok = 0


def ok(kosul, mesaj):
    global n_ok
    if not kosul:
        raise AssertionError(mesaj)
    n_ok += 1
    print(f"  ✔ {mesaj}")


def sentetik_kare(kenar_px, egik=False, seed=0):
    """Çimen benzeri 1456×1088 BGR kare, ortada DICT_4X4_50 id 0 (+1 modül beyaz)."""
    rng = np.random.default_rng(seed)
    img = np.empty((1088, 1456, 3), np.uint8)
    img[:] = (60, 120, 70)
    img = cv2.add(img, rng.integers(0, 40, img.shape, dtype=np.uint8))
    d = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    m = cv2.aruco.generateImageMarker(d, 0, 6 * 20)
    m = cv2.copyMakeBorder(m, 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=255)
    s = m.shape[0]
    tam = kenar_px * s / (6 * 20)
    cx, cy = 728, 600
    if egik:
        dst = np.float32([[cx - tam / 2, cy - tam / 4], [cx + tam / 2, cy - tam / 4],
                          [cx + tam * 0.6, cy + tam / 4], [cx - tam * 0.6, cy + tam / 4]])
    else:
        dst = np.float32([[cx - tam / 2, cy - tam / 2], [cx + tam / 2, cy - tam / 2],
                          [cx + tam / 2, cy + tam / 2], [cx - tam / 2, cy + tam / 2]])
    Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [s, 0], [s, s], [0, s]]), dst)
    w = cv2.warpPerspective(cv2.cvtColor(m, cv2.COLOR_GRAY2BGR), Hm, (1456, 1088))
    mask = cv2.warpPerspective(np.full((s, s), 255, np.uint8), Hm, (1456, 1088))
    img[mask > 0] = w[mask > 0]
    return img


def sahte_durum(panel):
    D = panel.D
    D.kare_yaz(0, sentetik_kare(36), 412.3)
    D.kare_yaz(1, sentetik_kare(70, egik=True, seed=1), 655.0)
    mn, me = panel.marker_ne
    # uav0: daire taraması izi, havada; uav1: batıdaki üsten hedefe dalış
    iz0 = [(100 * math.sin(t), 100 * math.cos(t)) for t in np.linspace(0, 5, 300)]
    iz1 = [(200 + (mn - 200) * k, -950 + (me + 950) * k) for k in np.linspace(0, 0.97, 300)]
    for i, iz, ev, z in ((0, iz0, (0.0, 0.0), -100.0), (1, iz1, (200.0, -950.0), -24.0)):
        lat, lon = panel.proj.reproject(*iz[-1])
        D.arac[i]["iz"].extend(iz)
        D.arac_yaz(i, nav=4 if i == 0 else 14, arm=2, landed=False, z=z, v=15.2, heading=math.radians(210),
                   lpos_t=650.0, lat=lat, lon=lon, alt=panel.el0 + 100, ev=ev)
    lat_t, lon_t = panel.proj.reproject(mn + 0.6, me - 0.4)
    D.hedef = {"lat": lat_t, "lon": lon_t, "s95": 4.7, "n_obs": 33, "icerik": "ARUCO-0", "kenar_px": 35.0}
    D.okuma, D.n_okuma = {"lat": lat_t, "lon": lon_t, "icerik": "ARUCO-0", "kenar_px": 70.0, "n_obs": 12}, 12
    D.n_rapor, D.n_role = 61, 9
    D.son_role = (gp.TargetReport(0, lat_t, lon_t, panel.el0 + 0.02, 1.9, 1.8, 0.1, 33, 412300), time.time() - 2.4)
    D.role_stat = {"alinan": 61, "gonderilen": 9, "kayip": 1, "ezilen_mesgul": 50}
    D.en_yakin = 0.9
    for t, faz, ac in ((30, "KESIF_KALKIS", "uav0 el fırlatma → 100 m"), (75, "TARAMA", "R 100 m daire, çim biçme"),
                       (410, "TESPIT", "ArUco id 0 bulundu, rapor LoRa'da"), (440, "KESIF_DONUS", "uav0 üsse iniş"),
                       (470, "KAMIKAZE_KALKIS", "uav1 yerden kalkış"), (640, "DALIS", "hedefe dalış, marker okuma")):
        D.gorev_yaz({"faz": faz, "t": t, "aciklama": ac})


def test_cizim():
    print("1. çizim (sahte durum)")
    a = gp.arguman_ayristir(["--headless"])
    panel = gp.Panel(a)
    ok(panel.marker_ne is not None and abs(panel.marker_ne[0] + 60) < 1e-6, f"marker dünya dosyasından: {panel.marker_ne}")
    bos = panel.ciz()
    ok(bos.shape == (gp.H, gp.W, 3), "boş durumda çizim çökmedi, boyut 1600×900")
    cv2.imwrite(f"{OUT}/bos.png", bos)
    sahte_durum(panel)
    k = panel.ciz()
    ok(k.shape == (gp.H, gp.W, 3), "dolu durumda boyut sabit")
    for i in (0, 1):
        c, ids, _ = panel.tespit[i]
        ok(ids is not None and 0 in ids.ravel(), f"kamera {i}: ArUco id 0 panelde tespit edildi")
    cv2.imwrite(f"{OUT}/cizim.png", k)
    # video yazıcı: sabit boyutlu kareler gerçekten yazılıyor mu
    yol = f"{OUT}/kisa.mp4"
    vw = cv2.VideoWriter(yol, cv2.VideoWriter_fourcc(*"mp4v"), 5, (gp.W, gp.H))
    for _ in range(5):
        vw.write(panel.ciz())
    vw.release()
    cap = cv2.VideoCapture(yol)
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    ok(n == 5, f"video 5/5 kare ({n})")
    t0 = time.perf_counter()
    for _ in range(10):
        panel.tespit = [None, None]
        panel.D.kare_yaz(0, panel.D.kare[0][0], time.time())     # yeni damga → tespit yeniden
        panel.ciz()
    ms = (time.perf_counter() - t0) * 100
    print(f"    çizim + tespit süresi ≈ {ms:.0f} ms/kare")
    ok(ms < 200, "çizim < 200 ms/kare (5 Hz'e yeter)")


def test_ros():
    print("2. ROS uçtan uca (sahte yayıncılar + panel alt süreci)")
    import rclpy
    from rclpy.qos import qos_profile_sensor_data as SQ
    from px4_msgs.msg import VehicleGlobalPosition, VehicleLocalPosition, VehicleStatus, VehicleLandDetected
    from sensor_msgs.msg import Image
    from std_msgs.msg import String, UInt8MultiArray

    a = gp.arguman_ayristir(["--headless"])
    panel = gp.Panel(a)
    mn, me = panel.marker_ne
    rclpy.init()
    n = rclpy.create_node("gorev_paneli_test_yayinci")
    p_img = [n.create_publisher(Image, f"/uav{i}/camera/image_gs", SQ) for i in (0, 1)]
    pre = ("/fmu", "/px4_1/fmu")
    p_st = [n.create_publisher(VehicleStatus, f"{p}/out/vehicle_status_v1", SQ) for p in pre]
    p_lp = [n.create_publisher(VehicleLocalPosition, f"{p}/out/vehicle_local_position_v1", SQ) for p in pre]
    p_gp = [n.create_publisher(VehicleGlobalPosition, f"{p}/out/vehicle_global_position", SQ) for p in pre]
    p_ld = [n.create_publisher(VehicleLandDetected, f"{p}/out/vehicle_land_detected", SQ) for p in pre]
    p_gorev = n.create_publisher(String, "/gorev/durum", 10)
    p_hedef = n.create_publisher(String, "/hedef_konum", 10)
    p_okuma = n.create_publisher(String, "/bap/uav1/okuma", 10)
    p_rap = n.create_publisher(UInt8MultiArray, "/bap/hedef_rapor", 10)
    p_role = n.create_publisher(UInt8MultiArray, "/bap/hedef_rapor_role", 10)
    p_stat = n.create_publisher(String, "/bap/hedef_rapor_role_stat", 10)
    kareler = [sentetik_kare(36), sentetik_kare(70, egik=True, seed=1)]

    def img_msg(img, t):
        m = Image(height=img.shape[0], width=img.shape[1], encoding="bgr8", step=3 * img.shape[1])
        m.header.stamp.sec, m.header.stamp.nanosec = int(t), int((t % 1) * 1e9)
        m.data = img.tobytes()
        return m

    ortam = dict(os.environ)
    out = f"{OUT}/ros.png"
    if os.path.exists(out):
        os.remove(out)
    proc = subprocess.Popen([sys.executable, os.path.join(HERE, "gorev_paneli.py"), "--headless", "--tek-kare", out,
                             "--bekle-s", "6"], env=ortam)
    lat_t, lon_t = panel.proj.reproject(mn + 0.5, me + 0.3)
    rep = gp.TargetReport(0, lat_t, lon_t, panel.el0, 1.5, 1.5, 0.0, 20, 300000).pack()
    t0 = time.time()
    k = 0
    fazlar = [("KESIF_KALKIS", "uav0 kalkıyor"), ("TARAMA", "R 100 m daire"), ("TESPIT", "ArUco bulundu")]
    while proc.poll() is None and time.time() - t0 < 30:
        t = 100.0 + 0.2 * k
        for i in (0, 1):
            p_img[i].publish(img_msg(kareler[i], t))
            p_st[i].publish(VehicleStatus(nav_state=4, arming_state=2))
            p_lp[i].publish(VehicleLocalPosition(z=-100.0 + 70 * i, vx=15.0, vy=1.0, heading=0.5,
                                                 timestamp=int(t * 1e6)))
            lat, lon = panel.proj.reproject(-10.0 * k * (1 - i) + 200 * i, 5.0 * k - 950 * i)
            p_gp[i].publish(VehicleGlobalPosition(lat=lat, lon=lon, alt=float(panel.el0 + 100)))
            p_ld[i].publish(VehicleLandDetected(landed=False))
        faz = fazlar[min(k // 8, 2)]
        p_gorev.publish(String(data=json.dumps({"faz": faz[0], "t": t, "aciklama": faz[1]}, ensure_ascii=False)))
        p_hedef.publish(String(data=json.dumps({"lat": lat_t, "lon": lon_t, "s95": 3.1, "n_obs": k})))
        p_okuma.publish(String(data=json.dumps({"lat": lat_t, "lon": lon_t, "icerik": "ARUCO-0", "kenar_px": 50.0})))
        p_rap.publish(UInt8MultiArray(data=list(rep)))
        if k % 5 == 0:
            p_role.publish(UInt8MultiArray(data=list(rep)))
        p_stat.publish(String(data=json.dumps({"alinan": k, "gonderilen": k // 5, "kayip": 0})))
        rclpy.spin_once(n, timeout_sec=0.0)
        time.sleep(0.2)
        k += 1
    if proc.poll() is None:
        proc.kill()
    ok(proc.returncode == 0, f"panel alt süreci çıkış 0 ({proc.returncode})")
    ok(os.path.exists(out), f"ROS PNG yazıldı: {out}")
    n.destroy_node()
    rclpy.shutdown()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ros-yok", action="store_true")
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    test_cizim()
    if not a.ros_yok:
        test_ros()
    print(f"TAMAM: {n_ok} doğrulama geçti; çıktılar {OUT}/")


if __name__ == "__main__":
    main()
