# kare başı hata vektörünün tutum/konum hatalarıyla açıklanması
import pickle,numpy as np,pandas as pd,math,os
H=os.path.dirname(os.path.abspath(__file__)); V=pickle.load(open(H+'/veri.pkl','rb'))
r_=math.pi/180; R=[]
for (m,i),o in V.items():
    if m not in('ideal','gercekci'):continue
    q=o['kare0'];q=q[(q.n_det>0)&q.rc_hata.notna()]; d=q.merge(o['raw0'],left_on='t',right_on='t_cam_s',suffixes=('','_r'))
    g=o['g0']; mk=np.array(o['S']['gercek']['enu_gz'])[:2]
    x=np.interp(d.t,g[:,0],g[:,1]);y=np.interp(d.t,g[:,0],g[:,2])
    off_e=mk[0]-x;off_n=mk[1]-y
    # hata vektörü: rc yerel NED − (uçak yerel + gerçek ofset); yerel konum hatası zaten küçük
    ee=d.rc_e-(d.pose_e+off_e);en=d.rc_n-(d.pose_n+off_n)
    ps=d.g_yaw*r_; h=d.irtifa
    ileri=en*np.cos(ps)+ee*np.sin(ps); sag=-en*np.sin(ps)+ee*np.cos(ps)
    of=off_n*np.cos(ps)+off_e*np.sin(ps); os_=-off_n*np.sin(ps)+off_e*np.cos(ps)
    ftot=d.fused_nobs
    for k in range(len(d)):
        R.append(dict(mod=m,toh=i,t=d.t[k],ileri=ileri[k],sag=sag[k],of=of[k],os=os_[k],h=h[k],dr=d.px4_roll_hata[k]*r_,dp=d.px4_pitch_hata[k]*r_,dy=d.px4_yaw_hata[k]*r_,dz=d.px4_poz_hata_d[k],yaw=d.g_yaw[k],rc=d.rc_hata[k]))
D=pd.DataFrame(R);D.to_pickle(H+'/vek.pkl')
print(D.groupby(['mod','toh'])[['ileri','sag','of','os','yaw','t']].median().round(2))
for m,g in D.groupby('mod'):
    # model: ileri = a*h*dp + b*(-os)*dy + c*of/h*dz ; sag = a2*h*dr + b2*of*dy + c*os/h*dz
    for ad,Y,X in(('ileri',g.ileri,np.c_[g.h*g.dp*(1+(g.of/g.h)**2),-g.os*g.dy,g.of/g.h*g.dz,np.ones(len(g))]),('sag',g.sag,np.c_[g.h*g.dr*(1+(g.os/g.h)**2),g.of*g.dy,g.os/g.h*g.dz,np.ones(len(g))])):
        c,res,_,_=np.linalg.lstsq(X,Y,rcond=None); p=X@c; print(m,ad,'katsayı',c.round(2),'R2',round(1-((Y-p)**2).sum()/((Y-Y.mean())**2).sum(),2),'rms',round(np.sqrt((Y**2).mean()),2),'kalan',round(np.sqrt(((Y-p)**2).mean()),2))
