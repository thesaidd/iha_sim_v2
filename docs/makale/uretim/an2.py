# dalış: ıskalama ayrıştırması tüm koşullar için, ham gz pozundan bağımsız hesap + istatistik
import pickle,numpy as np,pandas as pd,math,os,itertools
H=os.path.dirname(os.path.abspath(__file__)); V=pickle.load(open(H+'/veri.pkl','rb'))
a=6378137.0;f=1/298.257223563;e2=f*(2-f)
def enu(lat,lon,alt,o):
    def ecef(la,lo,h):
        la,lo=map(math.radians,(la,lo));N=a/math.sqrt(1-e2*math.sin(la)**2)
        return np.array([(N+h)*math.cos(la)*math.cos(lo),(N+h)*math.cos(la)*math.sin(lo),(N*(1-e2)+h)*math.sin(la)])
    la,lo=map(math.radians,(o['lat'],o['lon']));d=ecef(lat,lon,alt)-ecef(o['lat'],o['lon'],o['alt_m'])
    R=np.array([[-math.sin(lo),math.cos(lo),0],[-math.sin(la)*math.cos(lo),-math.sin(la)*math.sin(lo),math.cos(la)],[math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)]])
    return R@d
out=[]
for (m,i),o in V.items():
    if m=='ideal_haric':continue
    mk=np.array(o['S']['gercek']['enu_gz'])[:2]; O=o['S']['dunya']['orijin']; son=o['son']; g=o['g1']
    d=np.hypot(g[:,1]-mk[0],g[:,2]-mk[1]); k=int(np.argmin(np.where(g[:,3]>5,d,1e9))); isk=g[k,1:3]-mk
    r=o['rap0'].iloc[-1]; e=enu(r.lat,r.lon,0,O)[:2]-mk
    yon=math.radians(90-son['plan']['yon_deg']);dh=np.array([math.cos(yon),math.sin(yon)]);nh=np.array([dh[1],-dh[0]])
    ref=son['durma'].get('ref_latlon_alt'); b1=enu(ref[0],ref[1],0,O)[:2]-np.array([-950,200]) if ref else np.array([np.nan]*2)
    t=g[:,0]; ts=son['durma'].get('t_sim'); 
    durma3=None
    if ts: 
        P=[np.interp(ts,t,g[:,c]) for c in(1,2,3)]; durma3=math.dist(P,list(mk)+[0.05])
    pen=(np.abs(t-t[k])<25)&(d<300); en3=np.sqrt(d[pen]**2+g[pen,3]**2).min()
    out.append(dict(mod=m,toh=i,isk=np.hypot(*isk),yanal=isk@nh,boyuna=isk@dh,e=np.hypot(*e),e_yanal=e@nh,b1=np.hypot(*b1),dip=g[pen,3].min(),en3b=en3,durma_px4=son['durma'].get('3b_m'),durma_gercek=durma3,kayma=son['durma'].get('yanal_kayma_m'),neden=son['durma'].get('neden') or son.get('durma_nedeni'),td=o['td']['guvenlik_gercek_poz']['uav1_hedefe_gercek_en_yakin_yatay_m'],yon=son['plan']['yon_deg'],t=t[k]))
D=pd.DataFrame(out);D.to_pickle(H+'/dalis.pkl')
pd.set_option('display.width',250);pd.set_option('display.max_columns',40)
print(D.round(2).to_string())
print(D.groupby('mod')[['isk','yanal','boyuna','e','dip','en3b','durma_gercek']].agg(['median','min','max']).round(2).to_string())
def mwu(x,y):
    z=np.r_[x,y];n=len(x);T=np.median(y)-np.median(x)
    r=pd.Series(z).rank().values;U=r[:n].sum();L=[r[list(c)].sum() for c in itertools.combinations(range(len(z)),n)];L=np.array(L);mu=L.mean()
    return (np.abs(L-mu)>=abs(U-mu)-1e-9).mean()
kp=D[(D['mod']=='kapali')&(D.toh!=4)].isk.values;ac=D[D['mod']=='acik'].isk.values;g=D[D['mod']=='gercekci'].isk.values;idl=D[D['mod']=='ideal'].isk.values
kpall=D[(D['mod']=='kapali')].isk.values
print('kapali vs acik MWU',mwu(kp,ac),'tum kapali',mwu(kpall,ac),np.median(kpall)); print('kapali(6) vs acik+gercekci',mwu(kpall,np.r_[ac,g]),np.median(np.r_[ac,g]))
rng=np.random.default_rng(1)
for n,x in(('kapali5',kp),('kapali6',kpall),('acik',ac),('gercekci',g),('ideal',idl),('acik+gercekci',np.r_[ac,g])):
    b=np.median(rng.choice(x,(20000,len(x))),axis=1);print(n,len(x),round(np.median(x),2),np.percentile(b,[2.5,97.5]).round(2),'<=1:',(x<=1).sum())
for m in('ideal','kapali','gercekci','acik'):
    q=D[D['mod']==m];print(m,'corr |e_yanal|~|yanal|',round(np.corrcoef(q.e_yanal,q.yanal)[0,1],2))
