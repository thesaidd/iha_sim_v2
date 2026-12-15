#!/bin/bash
# Boresight kalibrasyon uçuşları (GERCEKCI=1): bilinen konumlu ArUco (−60, −60) üstünden karşıt yön çiftli düz geçişler
# (aruco_tulpar_2026-11-24/h2.sh düzeni). Çıktılar bapp scripts/boresight_kalibre.py'ye girer.
cd ~/sim/iha_sim_v2
K=test/iyilestirme_2026-12-16/kalibrasyon
GERCEKCI=1 GPU=1 GECISLER="0 180 90 270" bash test/aruco_tulpar_2026-11-24/h2.sh $K/k1 > $K/k1.out 2>&1; echo "k1 $(cat $K/k1/DURUM)"
GERCEKCI=1 GPU=1 GECISLER="45 225 135 315" bash test/aruco_tulpar_2026-11-24/h2.sh $K/k2 > $K/k2.out 2>&1; echo "k2 $(cat $K/k2/DURUM)"
