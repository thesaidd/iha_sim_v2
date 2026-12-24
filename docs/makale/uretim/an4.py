# uav0 yaw kestirim hatası zaman serisi (ulg: vehicle_attitude vs groundtruth) 
import numpy as np,os,pickle,sys
from concurrent.futures import ProcessPoolExecutor
from pyulog import ULog
H=os.path.dirname(os.path.abspath(__file__)); R='/home/yusuf24/iha_sim_v2/test/makale_2026-12-23/'
def rpy(q):
    w,x,y,z=q.T; return np.degrees(np.c_[np.arctan2(2*(w*x+y*z),1-2*(x*x+y*y)),np.arcsin(np.clip(2*(w*y-z*x),-1,1)),np.arctan2(2*(w*z+x*y),1-2*(y*y+z*z))])
def f(k):
    m,i=k;p=f'{R}{m}/t{i}/uav0.ulg'
    if not os.path.exists(p):return k,None
    u=ULog(p,['vehicle_attitude','vehicle_attitude_groundtruth','vehicle_local_position_groundtruth'])
    d={x.name:x.data for x in u.data_list if x.multi_id==0}
    q=lambda n:np.c_[[d[n][f'q[{j}]'] for j in range(4)]].T
    te=d['vehicle_attitude']['timestamp']/1e6;tg=d['vehicle_attitude_groundtruth']['timestamp']/1e6
    e=rpy(q('vehicle_attitude'));g=rpy(q('vehicle_attitude_groundtruth')); 
    ix=np.clip(np.searchsorted(tg,te),0,len(tg)-1); er=(e-g[ix]+180)%360-180
    lp=d['vehicle_local_position_groundtruth']; tl=lp['timestamp']/1e6; hz=-lp['z']; hz=hz-np.median(hz[:50]); 
    t0=tl[np.argmax(hz>5)]
    s=slice(None,None,5); return k,dict(t=te[s]-t0,er=er[s],t0=t0,h=np.interp(te[s],tl,hz))
if __name__=='__main__':
    ks=[(m,i) for m in('gercekci','ideal') for i in range(1,11) if not(m=='ideal' and i==6)]
    with ProcessPoolExecutor(5) as ex: Y=dict(ex.map(f,ks))
    pickle.dump(Y,open(H+'/yaw.pkl','wb')); V=pickle.load(open(H+'/veri.pkl','rb'))
    for k,v in Y.items():
        q=V[k]['kare0'];q=q[(q.n_det>0)&q.rc_hata.notna()]
        td=q.t.median()-v['t0']; w=lambda a,b:np.median(v['er'][(v['t']>a)&(v['t']<b),2])
        print(k,'t0',round(v['t0'],1),'tespit(kalkıştan)',round(td,1),'yaw tespit penc.',round(w(td-3,td+3),2),'kare',round(q.px4_yaw_hata.median(),2),'yaw 30-60',round(w(30,60),2),'60-120',round(w(60,120),2),'120-180',round(w(120,180),2),'180+',round(w(180,260),2))
