import pickle,numpy as np,pandas as pd,os,math,json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Circle,FancyBboxPatch,Rectangle
from matplotlib.lines import Line2D
H=os.path.dirname(os.path.abspath(__file__));F=H+'/fig/'
for f in('times','timesbd','timesi','timesbi'):fm.fontManager.addfont(f'/mnt/c/Windows/Fonts/{f}.ttf')
import locale
INK='#191919';SEC='#555555';GR='#d9d9d9';B='#257de0';O='#f47230';A='#00b894';VI='#6a4ce2';GN='#008a17'
plt.rcParams.update({'font.family':'Times New Roman','mathtext.fontset':'stix','font.size':8,'axes.labelsize':8,'xtick.labelsize':7.5,'ytick.labelsize':7.5,'legend.fontsize':7.2,'axes.edgecolor':'#888888','axes.linewidth':.6,'xtick.color':SEC,'ytick.color':SEC,'axes.labelcolor':INK,'text.color':INK,'axes.spines.top':False,'axes.spines.right':False,'grid.color':GR,'grid.linewidth':.5,'axes.axisbelow':True,'legend.frameon':False,'savefig.dpi':450,'xtick.major.size':2.5,'ytick.major.size':2.5})
W1,W2=3.45,7.08
from matplotlib.ticker import FuncFormatter
tr=FuncFormatter(lambda v,p:(f'{v:g}').replace('.',',').replace('-','−'))
def ax_(ax,g='y'):
    ax.xaxis.set_major_formatter(tr);ax.yaxis.set_major_formatter(tr);ax.grid(True,axis=g)
def s(v,d=2):return f'{v:.{d}f}'.replace('.',',').replace('-','−')
def kay(fig,ad):fig.savefig(F+ad+'.png',bbox_inches='tight',pad_inches=.02);plt.close(fig)
V=pickle.load(open(H+'/veri.pkl','rb'));D=pd.read_pickle(H+'/dalis.pkl');Y=pickle.load(open(H+'/yaw.pkl','rb'))
ID={i:V[('ideal',i)] if i!=6 else V[('ideal_haric',6)] for i in range(1,11)};GE={i:V[('gercekci',i)] for i in range(1,11)}
kw=dict(mec='white',mew=.7,ls='none')
OUT={}
def dot(ax,x,y,c,m='o',ms=5.6,**k):ax.plot(x,y,m,color=c,ms=ms,**{**kw,**k})

# 1 mimari
def f1():
    fig,ax=plt.subplots(figsize=(W2,2.75));ax.set_xlim(0,100);ax.set_ylim(0,39);ax.axis('off')
    def kutu(x,y,w,h,t,alt='',fc='white',ec='#777777',b=True):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=.8',fc=fc,ec=ec,lw=.8))
        ax.text(x+w/2,y+h/2+(1.25 if alt else 0),t,ha='center',va='center',fontsize=7.8,weight='bold' if b else 'normal')
        if alt:ax.text(x+w/2,y+h/2-1.45,alt,ha='center',va='center',fontsize=6.7,color=SEC,linespacing=1.05)
    def ok(p,q,t='',dx=0,dy=0,ls='-',st='-|>'):
        ax.annotate('',q,p,arrowprops=dict(arrowstyle=st,lw=.9,color='#444444',ls=ls,shrinkA=0,shrinkB=0,mutation_scale=8))
        if t:ax.text((p[0]+q[0])/2+dx,(p[1]+q[1])/2+dy,t,fontsize=6.6,ha='center',va='center',color=INK,linespacing=1.05)
    for y,t in((22.2,'Keşif İHA’sı (uav0, Tulpar)'),(8.2,'Dalış İHA’sı (uav1)')):
        ax.add_patch(Rectangle((18.5,y),81,14.8,fc='#f5f7fa',ec='#c4ccd6',lw=.7));ax.text(19.5,y+13.1,t,fontsize=7.8,weight='bold',va='center',color=INK)
    kutu(.5,15.8,13.5,13,'Gazebo','fizik, kamera,\nIMU, GNSS, pusula\n+ hata modeli',fc='#eef4fd',ec=B)
    kutu(20.5,24,14,7.5,'PX4 SITL','EKF2, TECS, NPFG');kutu(40.5,24,16,7.5,'ArUco tespiti','köşe + alt piksel');kutu(62,24,15,7.5,'Ray-cast + füzyon','konum, σ95');kutu(83,24,15,7.5,'Tarama düğümü','şerit planı, çıkış')
    kutu(20.5,10,14,7.5,'PX4 SITL','EKF2, TECS, NPFG');kutu(40.5,10,16,7.5,'ArUco + PnP','burun kamerası');kutu(62,10,15,7.5,'Yanal düzeltme','kalite kapısı, ±5 m');kutu(83,10,15,7.5,'Yaklaşma düğümü','hat, durma, iniş')
    ok((14,27.5),(20.5,27.5));ok((14,17),(20.5,14.5))
    for y in(27.75,13.75):ok((34.5,y),(40.5,y),'poz',0,1.2);ok((56.5,y),(62,y));ok((77,y),(83,y))
    ok((69.5,24),(88,17.5));ax.text(86.8,20.4,'LoRa 868 MHz, 24 B',fontsize=6.8,ha='left',va='center',weight='bold',bbox=dict(fc='white',ec='none',pad=.6))
    ax.text(50,3.6,'ROS 2 Jazzy + Micro XRCE-DDS  |  Değerlendirme: Gazebo gerçek pozu (yalnız uçuş sonrası, uçuş yazılımına kapalı)',ha='center',fontsize=7,color=SEC)
    kay(fig,'f01_mimari')
# 2 harita
def f2():
    o=GE[8];g0=o['g0'];g1=o['g1'];fig,ax=plt.subplots(figsize=(W2,2.95))
    c=o['S']['dunya']['cember_enu_gz'];mk=o['S']['gercek']['enu_gz']
    ax.add_patch(Circle(c,100,fc='#257de015',ec=B,lw=1));ax.plot(g0[:,1],g0[:,2],color=VI,lw=1.1);ax.plot(g1[:,1],g1[:,2],color=GN,lw=1.3,ls=(0,(5,1.6)))
    ax.plot(*mk[:2],marker='X',color='#dc3c3d',ms=7,mec='white',mew=.8,ls='none',zorder=6)
    for x,y in((0,140),(0,-140),(-140,0),(121,70)):ax.plot(x,y,marker='^',color='#888888',ms=4.5,ls='none')
    ax.plot(0,0,'s',color=VI,ms=5,mec='white');ax.plot(-950,200,'s',color=GN,ms=5,mec='white')
    def n(t,p,q,ha='center'):ax.annotate(t,p,q,fontsize=7.3,ha=ha,va='center',arrowprops=dict(arrowstyle='-',lw=.5,color='#777777'))
    n('Arama çemberi (R = 100 m)',(c[0]-71,c[1]+71),(-800,575));n('ArUco işareti (2 × 2 m)',mk[:2],(-110,520));n('Keşif kalkışı',(0,0),(165,-90));n('Dalış İHA’sı üssü ve pisti',(-950,200),(-910,45));n('Direkler (140 m)',(121,70),(250,185))
    ax.set_aspect('equal');ax_(ax,'both');ax.set_xlabel('Doğu [m]');ax.set_ylabel('Kuzey [m]')
    ax.legend([Line2D([],[],color=VI,lw=1.2),Line2D([],[],color=GN,lw=1.3,ls=(0,(5,1.6)))],['Keşif İHA’sı','Dalış İHA’sı'],loc='lower left',bbox_to_anchor=(.33,0.0));kay(fig,'f02_harita')
# 3 zaman
def f3():
    L=[o['td']['gorev_cizelgesi']['faz_zamanlari_sn'] for i,o in GE.items() if o['td']['durum']=='TAMAM'];m={k:np.median([d[k] for d in L]) for k in L[0]};OUT['faz']=m
    fig,ax=plt.subplots(figsize=(W2,1.75))
    K=[('Kalkış',0,'tarama'),('Tarama','tarama','tespit'),('Çıkış','tespit','kesif_donus'),('Dönüş','kesif_donus','kesif_inis'),('İniş','kesif_inis','kesif_disarm')]
    Q=[('Yerde bekleme',0,'kamikaze_kalkis'),('','kamikaze_kalkis','yaklasma'),('Yaklaşma','yaklasma','dalis'),('Dalış','dalis','tirmanis'),('Tırmanış','tirmanis','kamikaze_donus'),('Dönüş','kamikaze_donus','kamikaze_inis'),('İniş','kamikaze_inis','kamikaze_disarm')]
    for y,S_,cc in((1,K,VI),(0,Q,GN)):
        for j,(t,a,b) in enumerate(S_):
            a=0 if a==0 else m[a];b=m[b];gri=t=='Yerde bekleme'
            ax.barh(y,b-a,left=a,height=.5,color='#e6e6e6' if gri else cc,alpha=1 if gri else [.42,.62,.82][j%3],ec='white',lw=1.4)
            if t and b-a>17:ax.text((a+b)/2,y,t,ha='center',va='center',fontsize=7)
            elif t:ax.text((a+b)/2,y-.42,t,ha='center',va='center',fontsize=7)
    ax.axvline(m['tespit'],color=SEC,lw=1,ls=(0,(5,3)));ax.text(m['tespit']+3,1.52,f"ilk tespit ve LoRa raporu ({s(m['tespit'],0)} s)",fontsize=7.2,va='center')
    ax.set_yticks([1,0],['Keşif İHA’sı','Dalış İHA’sı'],color=INK);ax.set_ylim(-.62,1.72);ax_(ax,'x');ax.set_yticks([1,0],['Keşif İHA’sı','Dalış İHA’sı']);ax.set_xlabel('Görev başlangıcından itibaren süre [s] (duvar saati, medyan)');kay(fig,'f03_zaman')
# 4 dalış profili
def prof(o):
    g=o['g1'];mk=o['S']['gercek']['enu_gz'];y=math.radians(90-o['son']['plan']['yon_deg']);dx=g[:,1]-mk[0];dy=g[:,2]-mk[1]
    return dx*math.cos(y)+dy*math.sin(y),dx*math.sin(y)-dy*math.cos(y),g[:,3]-mk[2],g[:,0]
def f4():
    fig,ax=plt.subplots(2,1,figsize=(W1,3.7),sharex=True,gridspec_kw=dict(height_ratios=[1.5,1],hspace=.12))
    for L,c,ls in((ID,B,'-'),(GE,O,'-')):
        for i,o in L.items():
            if L is ID and i==6:continue
            S_,x,z,t=prof(o);k=int(np.argmin(np.hypot(S_,x)+1e4*(z<5)));m=(np.abs(t-t[k])<22)&(S_>-190)&(S_<110)
            ax[0].plot(S_[m],z[m],color=c,lw=.9,alpha=.75);ax[1].plot(S_[m],x[m],color=c,lw=.9,alpha=.75)
    th=np.linspace(0,np.pi,100);ax[0].plot(20*np.cos(th),20*np.sin(th),color=SEC,lw=1.1,ls=(0,(5,3)));ax[0].text(24,2.6,'3B 20 m\nyarıçapı',fontsize=7,color=INK)
    ax[0].axhline(8,color=SEC,lw=.8,ls=(0,(1.5,2)));ax[0].text(-186,9.2,'irtifa tabanı 8 m',fontsize=7)
    ax[0].plot(0,0,'X',color='#dc3c3d',ms=6,mec='white',clip_on=False,zorder=9);ax[0].set_ylim(0,58);ax[0].set_ylabel('İrtifa [m]');ax[1].set_ylabel('Yanal sapma [m]');ax[1].set_xlabel('Dalış hattı boyunca konum, s [m] (0 = işaret)')
    ax[1].plot(0,0,'X',color='#dc3c3d',ms=6,mec='white',zorder=9);[ax_(a) for a in ax];ax[1].set_ylim(-5,5);ax[0].set_xlim(-190,110)
    ax[0].legend([Line2D([],[],color=B),Line2D([],[],color=O)],['İdeal (n = 9)','Gerçekçi (n = 10)'],loc='upper center',ncol=2,bbox_to_anchor=(.45,1.13));kay(fig,'f04_dalis')
# 5 doğruluk zinciri
def f5():
    def al(L,dal):
        return [[math.hypot(*0*[1]) if 0 else o['td']['hedef_dinamik_guncelleme']['ilk_rapor_hata_m'] for o in L.values()],[D_e(o) for o in L.values()],[fz(o) for i,o in L.items() if not(dal and i==6)],[o['td']['guvenlik_gercek_poz']['uav1_hedefe_gercek_en_yakin_yatay_m'] for i,o in L.items() if not(dal and i==6)]]
    def D_e(o):return o['td']['kesif_rapor']['son_hata_m']
    K=pd.read_csv('/home/yusuf24/iha_sim_v2/docs/sonuclar/makale/kosular.csv')
    def fz(o):
        m,i=o['k'];return float(K[(K['mod']==m)&(K.tohum==i)].dalis_fuzyon_hata_m.iloc[0])
    P=[al(ID,True),al(GE,False)];fig,ax=plt.subplots(figsize=(W1,2.5));rng=np.random.default_rng(3)
    for c,off,v,mk in((B,-.19,P[0],'o'),(O,.19,P[1],'D')):
        for j,x in enumerate(v):
            dot(ax,j+off+rng.uniform(-.07,.07,len(x)),x,c,mk,4.6 if mk=='o' else 4.1);md=np.median(x);ax.plot([j+off-.15,j+off+.15],[md]*2,color=INK,lw=1.5,zorder=5);ax.text(j+off,max(x)+.17,s(md),ha='center',fontsize=7)
    OUT['zincir']=[[float(np.median(x)) for x in v] for v in P]
    ax_(ax);ax.set_xticks(range(4),['İlk LoRa\nraporu','Son LoRa\nraporu','Dalış İHA’sı\nkendi füzyonu','Gerçek\nyatay geçiş'],color=INK);ax.set_ylabel('Yatay hata [m]');ax.set_ylim(0,6.5)
    ax.legend([Line2D([],[],color=B,marker='o',ls='none',ms=5),Line2D([],[],color=O,marker='D',ls='none',ms=4.5),Line2D([],[],color=INK,lw=1.5)],['İdeal','Gerçekçi','Medyan'],ncol=3,loc='upper center',bbox_to_anchor=(.5,1.14),handletextpad=.4);kay(fig,'f05_dogruluk')
# 6 sigma95 kalibrasyonu
def f6():
    fig,ax=plt.subplots(figsize=(W1,2.55));ax.plot([0,6],[0,6],color=SEC,lw=1.2,ls=(0,(5,3)));ax.text(5.25,5.42,'hata = σ95',rotation=41,fontsize=7,ha='center',va='bottom')
    for L,c,m in((ID,B,'o'),(GE,O,'D')):
        for i,o in L.items():
            k=o['td']['kesif_rapor'];dot(ax,k['son_s95_m'],k['son_hata_m'],c,m,6 if m=='o' else 5.2)
            if k['son_hata_m']>k['son_s95_m'] :ax.annotate(f'tohum {i}',(k['son_s95_m'],k['son_hata_m']),(-7,0),textcoords='offset points',fontsize=7,ha='right',va='center')
    ax_(ax,'both');ax.set_xlim(0,6);ax.set_ylim(0,6);ax.set_xlabel('Raporlanan σ95 [m]');ax.set_ylabel('Son rapor hatası [m]')
    ax.legend([Line2D([],[],color=B,marker='o',ls='none',ms=5),Line2D([],[],color=O,marker='D',ls='none',ms=4.5)],['İdeal','Gerçekçi'],loc='upper left',handletextpad=.3);kay(fig,'f06_sigma95')
# 7-9 hata bütçesi
def vek():
    R=[];r_=math.pi/180
    for m,L in(('ideal',ID),('gercekci',GE)):
        for i,o in L.items():
            q=o['kare0'];q=q[(q.n_det>0)&q.rc_hata.notna()];d=q.assign(t=q.t.round(2)).merge(o['raw0'].assign(t_cam_s=o['raw0'].t_cam_s.round(2)),left_on='t',right_on='t_cam_s',suffixes=('','_r'));g=o['g0'];mk=o['S']['gercek']['enu_gz']
            oe=mk[0]-np.interp(d.t,g[:,0],g[:,1]);on=mk[1]-np.interp(d.t,g[:,0],g[:,2]);ee=d.rc_e-(d.pose_e+oe);en=d.rc_n-(d.pose_n+on);p=d.g_yaw*r_
            R.append(pd.DataFrame(dict(mod=m,toh=i,ileri=en*np.cos(p)+ee*np.sin(p),sag=-en*np.sin(p)+ee*np.cos(p),of=on*np.cos(p)+oe*np.sin(p),os=-on*np.sin(p)+oe*np.cos(p),h=d.irtifa,dr=d.px4_roll_hata*r_,dp=d.px4_pitch_hata*r_,dy=d.px4_yaw_hata*r_,dz=d.px4_poz_hata_d,cam=d.rc_gercekpoz_hata,xy=d.px4_poz_hata_yatay,rc=d.rc_hata)))
    return pd.concat(R)
E_=vek()
def f7():
    T=['Kamera + tespit','Yaw','Pitch','Roll','Düşey konum','Yatay konum'];val={}
    for m,g in E_.groupby('mod'):
        f=lambda x:float(np.sqrt((x**2).mean()))
        rad=np.hypot(g.of,g.os);val[m]=[f(g.cam),f(rad*g.dy),f(g.h*g.dp*(1+(g.of/g.h)**2)),f(g.h*g.dr*(1+(g.os/g.h)**2)),f(rad/g.h*g.dz),f(g.xy)];OUT['butce_'+m]=dict(zip(T,val[m]),toplam=f(g.rc),n=len(g))
    fig,ax=plt.subplots(figsize=(W1,2.35));y=np.arange(6)[::-1]
    for m,c,o_ in(('ideal',B,.18),('gercekci',O,-.18)):
        ax.barh(y+o_,val[m],height=.32,color=c)
        for a,b in zip(y+o_,val[m]):ax.text(b+.03,a,s(b),va='center',fontsize=7)
    ax_(ax,'x');ax.set_yticks(y,T,color=INK);ax.set_xlabel('Yatay konum hatasına katkı, RMS [m]');ax.set_xlim(0,1.85);ax.legend(ax.containers and [Rectangle((0,0),1,1,color=B),Rectangle((0,0),1,1,color=O)],['İdeal','Gerçekçi'],loc='lower right');kay(fig,'f07_butce')
def f8():
    fig,ax=plt.subplots(1,2,figsize=(W2,2.35),sharey=True,gridspec_kw=dict(wspace=.06))
    for a,m,c,t in((ax[0],'ideal',B,'(a) İdeal'),(ax[1],'gercekci',O,'(b) Gerçekçi')):
        for i in range(1,11):
            y=Y.get((m,i))
            if y is None:continue
            q=(y['t']>15)&(y['t']<250);tt=y['t'][q];e=pd.Series(y['er'][q,2]).rolling(25,center=True,min_periods=1).median().values;a.plot(tt,e,color=c,lw=.8,alpha=.5)
            k=V[(m,i)]['kare0'];k=k[(k.n_det>0)&k.rc_hata.notna()];dot(a,k.t.median()-y['t0'],k.px4_yaw_hata.median(),INK,'o',5.2,zorder=6)
            if m=='gercekci' and i in(4,7,1,9):a.annotate(str(i),(k.t.median()-y['t0'],k.px4_yaw_hata.median()),{1:(7,1),4:(-7,0),7:(0,-9),9:(-7,2)}[i],textcoords='offset points',fontsize=7.2,ha='center',va='center',weight='bold')
        a.axhspan(-1.5,1.5,color='#999999',alpha=.16,lw=0);a.text(247,1.72,'±1,5° (füzyondaki σ)',ha='right',va='bottom',fontsize=6.9);ax_(a);a.set_ylim(-12,7);a.set_xlim(15,250);a.set_xlabel('Kalkıştan itibaren süre [s]');a.text(.02,.96,t,transform=a.transAxes,fontsize=8,va='top',weight='bold')
    ax[0].set_ylabel('Yaw kestirim hatası [°]');ax[1].legend([Line2D([],[],color=O),Line2D([],[],marker='o',color=INK,ls='none',ms=5)],['Koşu (10 adet)','Tespit karelerinin medyanı'],loc='lower right');kay(fig,'f08_yaw')
def f9():
    g=E_.copy();g['tah']=g.h*g.dp*(1+(g.of/g.h)**2)-g.os*g.dy;g['tsag']=-g.h*g.dr*(1+(g.os/g.h)**2)+g.of*g.dy
    for m,q in g.groupby('mod'):
        OUT['r2_'+m]={k:[round(float(1-((q[a]-q[b])**2).sum()/((q[a]-q[a].mean())**2).sum()),3),round(float(np.corrcoef(q[a],q[b])[0,1]),3),round(float((q[a]-q[b]).mean()),2),round(float((q[a]-q[b]).std()),2)] for k,a,b in(('ileri','ileri','tah'),('sag','sag','tsag'))}
    fig,ax=plt.subplots(figsize=(W1,2.6));ax.plot([-5,6],[-5,6],color=SEC,lw=1.1,ls=(0,(5,3)));ax.text(-2.9,-2.5,'eşitlik',rotation=43,fontsize=7,ha='center')
    for m,c,k in(('ideal',B,'o'),('gercekci',O,'D')):
        q=g[g['mod']==m];ax.plot(q.tah,q.ileri,k,color=c,ms=3.2,mec='white',mew=.3,ls='none',alpha=.9)
    for t,p in((4,(2.9,5.55)),(7,(4.6,4.6))):
        q=g[(g['mod']=='gercekci')&(g.toh==t)];ax.annotate(f'tohum {t}',(q.tah.median(),q.ileri.median()),p,fontsize=7.2,ha='center',arrowprops=dict(arrowstyle='-',lw=.5,color='#777777'))
    ax_(ax,'both');ax.set_xlim(-4,6);ax.set_ylim(-4,6.2);ax.set_xlabel('Tutum hatalarından hesaplanan uzunlamasına kayma [m]');ax.set_ylabel('Ölçülen uzunlamasına hata [m]');ax.legend([Line2D([],[],color=B,marker='o',ls='none',ms=4),Line2D([],[],color=O,marker='D',ls='none',ms=4)],['İdeal kareler','Gerçekçi kareler'],loc='lower right',handletextpad=.3);kay(fig,'f09_model')
# 10 tespit
def f10():
    fig,ax=plt.subplots(figsize=(W1,2.2));x=np.arange(1,11)
    for L,c,o_ in((ID,B,-.19),(GE,O,.19)):
        v=[]
        for i in x:
            q=L[i]['kare0'];b=q.beklenen.astype(str)=='True';v.append(100*(b&(q.n_det>0)).sum()/b.sum())
        ax.bar(x+o_,v,width=.34,color=c)
        for a,b,i in zip(x+o_,v,x):
            if b<80:ax.text(a,b+1.5,s(b,0),ha='center',fontsize=7)
    ax_(ax);ax.set_xticks(x);ax.set_ylim(0,112);ax.set_yticks([0,25,50,75,100]);ax.set_xlabel('Tohum');ax.set_ylabel('Tespit edilen kare [%]');ax.legend([Rectangle((0,0),1,1,color=B),Rectangle((0,0),1,1,color=O)],['İdeal','Gerçekçi'],ncol=2,loc='upper center',bbox_to_anchor=(.5,1.15));kay(fig,'f10_tespit')
# 11 kapalı/açık
def f11():
    fig,ax=plt.subplots(figsize=(W1,2.35));G=[('kapali',A,'s'),('acik',O,'D'),('gercekci',O,'D')]
    for j,(m,c,k) in enumerate(G):
        q=D[D['mod']==m];n=len(q);dot(ax,j+np.linspace(-.2,.2,n),q.sort_values('toh').td,c,k,5.6);md=q.td.median();ax.plot([j-.3,j+.3],[md]*2,color=INK,lw=1.6);ax.text(j+.34,md,s(md),va='center',fontsize=7.8,weight='bold')
        for u,(t,v) in enumerate(zip(q.sort_values('toh').toh,q.sort_values('toh').td)):
            if v>1.6:ax.annotate(f'{t}',(j+np.linspace(-.2,.2,n)[u],v),(0,6),textcoords='offset points',ha='center',fontsize=6.8)
    ax.axhline(1,color=SEC,lw=1.2,ls=(0,(5,3)));ax.text(-.46,1.06,'hedef 1,0 m',fontsize=7,va='bottom');ax_(ax);ax.set_xlim(-.5,2.6);ax.set_ylim(0,4.1);ax.set_xticks([0,1,2],['Düzeltme kapalı\n(eşli küme, n = 6)','Düzeltme açık\n(eşli küme, n = 6)','Düzeltme açık\n(ana küme, n = 10)'],color=INK);ax.set_ylabel('Gerçek yatay geçiş [m]');kay(fig,'f11_kapali_acik')
def f12():
    fig,ax=plt.subplots(figsize=(W1,2.55));ax.plot([-4,4],[-4,4],color=SEC,lw=1.1,ls=(0,(5,3)));ax.text(2.55,2.85,'ıskalama = rapor hatası',rotation=43,fontsize=6.9,ha='center',va='center')
    q=D[D['mod']=='kapali'];r=D[D['mod'].isin(['acik','gercekci'])];dot(ax,q.e_yanal,q.yanal,A,'s',5.8);dot(ax,r.e_yanal,r.yanal,O,'D',5.2)
    OUT['kor']=dict(kapali=float(np.corrcoef(q.e_yanal,q.yanal)[0,1]),acik=float(np.corrcoef(r.e_yanal,r.yanal)[0,1]),egim_kapali=float(np.polyfit(q.e_yanal,q.yanal,1)[0]),egim_acik=float(np.polyfit(r.e_yanal,r.yanal,1)[0]))
    for t in(4,7):
        z=D[(D['mod']=='gercekci')&(D.toh==t)].iloc[0];ax.annotate(f'tohum {t}',(z.e_yanal,z.yanal),(7,-1),textcoords='offset points',fontsize=7,va='center')
    ax_(ax,'both');ax.set_xlim(-4,3.5);ax.set_ylim(-4,3.5);ax.set_xlabel('Keşif raporunun yanal hatası [m]');ax.set_ylabel('Dalışın yanal ıskalaması [m]');ax.legend([Line2D([],[],color=A,marker='s',ls='none',ms=5),Line2D([],[],color=O,marker='D',ls='none',ms=5)],['Düzeltme kapalı (n = 6)','Düzeltme açık (n = 16)'],loc='upper left',handletextpad=.3);kay(fig,'f12_kopma')
def f13():
    fig,ax=plt.subplots(figsize=(W1,2.35))
    for m,k,ms in(('gercekci','D',5.4),('acik','o',5.8)):
        for i in range(1,11):
            o=V.get((m,i))
            if not o:continue
            g=(o['son'].get('yanal_duzeltme')or{}).get('guncellemeler',[]);z=D[(D['mod']==m)&(D.toh==i)].iloc[0]
            if g:dot(ax,g[0]['3b_m'],z.isk,O if m=='gercekci' else A,k,ms)
            else:ax.plot(25,z.isk,k,mfc='white',mec=O,mew=1.3,ms=ms,ls='none')
            if z.isk>1.2:ax.annotate(f'tohum {i}'+('\n(düzeltme hiç\nuygulanmadı)' if not g else ''),(g[0]['3b_m'] if g else 25,z.isk),(8,-3 if not g else 0),textcoords='offset points',fontsize=7,va='center',linespacing=1.05)
    ax.axhline(1,color=SEC,lw=1.2,ls=(0,(5,3)));ax.text(55.6,1.05,'hedef 1,0 m',ha='right',fontsize=7,va='bottom');ax.axvspan(20,25,color='#999999',alpha=.18,lw=0);ax.text(22.5,1.55,'dondurma bölgesi',rotation=90,ha='center',va='center',fontsize=6.8)
    ax_(ax);ax.set_xlim(20,56);ax.set_ylim(0,3.25);ax.set_xlabel('İlk kabul edilen kamera okumasında işarete 3B uzaklık [m]');ax.set_ylabel('Gerçek yatay geçiş [m]');ax.legend([Line2D([],[],color=O,marker='D',ls='none',ms=5),Line2D([],[],color=A,marker='o',ls='none',ms=5)],['Ana küme (n = 10)','Eşli küme, açık (n = 6)'],loc='upper center',ncol=2,bbox_to_anchor=(.5,1.17),handletextpad=.3);kay(fig,'f13_ilk_kabul')
def f14():
    fig,ax=plt.subplots(1,2,figsize=(W2,2.1),gridspec_kw=dict(wspace=.24));x=np.arange(1,11)
    for L,c,m in((ID,B,'o'),(GE,O,'D')):
        a=[L[i]['td']['guvenlik_gercek_poz'] for i in x];dot(ax[0],x+(-.12 if m=='o' else .12),[q['iki_iha_es_zamanli_ayrim']['en_kucuk_3b_m'] for q in a],c,m,5.4);dot(ax[1],x+(-.12 if m=='o' else .12),[q['uav0_engel']['en_kucuk_m'] for q in a],c,m,5.4);OUT['ayr'+m]=[q['iki_iha_es_zamanli_ayrim']['en_kucuk_3b_m'] for q in a];OUT['eng'+m]=[q['uav0_engel']['en_kucuk_m'] for q in a]
    for a,l,t,y in((ax[0],'En küçük 3B ayrım [m]','(a) İki İHA arası',300),(ax[1],'En küçük engel uzaklığı [m]','(b) Keşif İHA’sı – engel',85)):
        a.axhline(40,color=SEC,lw=1.2,ls=(0,(5,3)));a.text(10.45,40-y*.02,'kural: 40 m',ha='right',va='top',fontsize=7);ax_(a);a.set_ylim(0,y);a.set_xticks(x);a.set_xlabel('Tohum');a.set_ylabel(l);a.set_title(t,fontsize=8,weight='bold',loc='left',pad=4)
    ax[1].legend([Line2D([],[],color=B,marker='o',ls='none',ms=5),Line2D([],[],color=O,marker='D',ls='none',ms=5)],['İdeal','Gerçekçi'],ncol=2,loc='lower left',handletextpad=.3);kay(fig,'f14_guvenlik')
def f15():
    o=GE[8];g0=o['g0'];g1=o['g1'];pass
for f in(f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14):f()
json.dump(OUT,open(H+'/out.json','w'),ensure_ascii=False,indent=1);print(json.dumps(OUT,ensure_ascii=False)[:3500])
