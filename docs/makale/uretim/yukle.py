import os,json,glob,pickle,sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
R='/home/yusuf24/iha_sim_v2/test/'
D={}
for m in('ideal','gercekci'):
    for i in range(1,11):
        p=f'{R}makale_2026-12-23/{m}/t{i}'
        if os.path.isdir(p): D[(m,i)]=p
D[('ideal_haric',6)]=R+'makale_2026-12-23/ideal/t6_rtf_abort_haric'
for i in range(1,7):
    for a in('kapali','acik'): D[(a,i)]=f'{R}yanal_olcum_2026-12-23/t{i}_{a}'
def j(p):
    try: return json.load(open(p,encoding='utf-8'))
    except Exception: return None
def yuk(kv):
    k,p=kv; o={'k':k,'p':p}
    o['td']=j(p+'/tam_degerlendirme.json'); o['S']=j(p+'/senaryo.json')
    try:o['son']=json.loads(open(p+'/sonuc.jsonl',encoding='utf-8').readlines()[-1])
    except Exception:o['son']=None
    for ad,f in(('kare0','aruco_log/degerlendirme.csv'),('kare1','aruco_log_uav1/degerlendirme.csv'),('rap0','aruco_log/rapor.csv'),('rap1','aruco_log_uav1/rapor.csv'),('raw0','aruco_log/kareler.csv'),('raw1','aruco_log_uav1/kareler.csv')):
        try:o[ad]=pd.read_csv(f'{p}/{f}')
        except Exception as e:o[ad]=None
    try:
        g=pd.read_csv(p+'/aruco_log/gercek_poz.csv')
        for n,a in(('g0','tulpar_0'),('g1','advanced_plane_1')):
            q=g[g.ad==a]; o[n]=q[['t_sim','x_e','y_n','z_u','qw','qx','qy','qz']].to_numpy(float)
    except Exception as e:o['g0']=o['g1']=None
    return o
if __name__=='__main__':
    with ProcessPoolExecutor(6) as ex: L=list(ex.map(yuk,D.items()))
    pickle.dump({o['k']:o for o in L},open(os.path.dirname(os.path.abspath(__file__))+'/veri.pkl','wb'))
    for o in L: print(o['k'],o['td'] and o['td']['durum'],None if o['kare0'] is None else len(o['kare0']),None if o['g0'] is None else len(o['g0']))
