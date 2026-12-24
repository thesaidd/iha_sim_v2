import pickle,numpy as np,pandas as pd,math,os
H=os.path.dirname(os.path.abspath(__file__))
V=pickle.load(open(H+'/veri.pkl','rb'))
pd.set_option('display.width',220); pd.set_option('display.max_columns',40)
rows=[]
for (m,i),o in V.items():
    if m not in('ideal','gercekci'):continue
    q=o['kare0']; q=q[q.n_det>0].copy(); q=q[q.rc_hata.notna()]
    r=o['raw0']; 
    d=q.merge(r[['t_cam_s','u0','v0','u1','v1','u2','v2','u3','v3']],left_on='t',right_on='t_cam_s',how='left')
    u=d[['u0','u1','u2','u3']].mean(axis=1)-728; v=d[['v0','v1','v2','v3']].mean(axis=1)-544
    d['off']=np.hypot(u,v)/1739*d.irtifa
    d['mod']=m;d['toh']=i
    rows.append(d)
A=pd.concat(rows)
A.to_pickle(H+'/kare.pkl')
cols=['rc_hata','rc_gercekpoz_hata','px4_poz_hata_yatay','px4_poz_hata_d','px4_roll_hata','px4_pitch_hata','px4_yaw_hata','g_roll','g_pitch','irtifa','off','kose_hata_px']
print(A.groupby(['mod','toh'])[cols].median().round(2).assign(n=A.groupby(['mod','toh']).size()))
print(A.groupby('mod')[cols].agg(lambda x:x.abs().median()).round(2))
# hata bütçesi: kare başına kareler toplamı
for m,g in A.groupby('mod'):
    h=g.irtifa; rad=np.pi/180
    # poz terimleri; sabit irtifada
    c={'kamera+tespit':g.rc_gercekpoz_hata,'yatay konum':g.px4_poz_hata_yatay,'dusey konum':g.px4_poz_hata_d.abs()*g.off/h,
       'roll':h*np.abs(g.px4_roll_hata)*rad*1/np.cos(g.g_roll*rad)**2,'pitch':h*np.abs(g.px4_pitch_hata)*rad,'yaw':g.off*np.abs(g.px4_yaw_hata)*rad}
    print(m,'n',len(g),{k:(round(float(np.sqrt((x**2).mean())),2),round(float(x.median()),2)) for k,x in c.items()},'toplam rms',round(float(np.sqrt((g.rc_hata**2).mean())),2),'rss',round(float(np.sqrt(sum((x**2).mean() for x in c.values()))),2))
# vektör farkı yok; tohum medyanlarının medyanı
print(A.groupby(['mod','toh'])[['rc_hata','rc_gercekpoz_hata']].median().groupby('mod').median())
# sigma95
for m in('ideal','gercekci'):
    k=[(i,o['td']['kesif_rapor']['son_hata_m']/o['td']['kesif_rapor']['son_s95_m'],o['td']['kesif_rapor']['son_n_obs']) for (mm,i),o in V.items() if mm==m]
    print(m,[(i,round(a,2),n) for i,a,n in k], 'kosu bazinda icinde',sum(a<=1 for _,a,_ in k),len(k))
