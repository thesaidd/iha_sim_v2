import sys,glob
from PIL import Image
L=sorted(glob.glob(sys.argv[1]));n=int(sys.argv[3]);w=int(sys.argv[4]);I=[]
for p in L:
    i=Image.open(p).convert('RGB');i=i.resize((w,int(i.height*w/i.width)));I.append(i)
rows=[I[k:k+n] for k in range(0,len(I),n)];hh=[max(i.height for i in r)+12 for r in rows];M=Image.new('RGB',(n*(w+12),sum(hh)),'#ccc');y=0
for r,h in zip(rows,hh):
    for k,i in enumerate(r):M.paste(i,(k*(w+12),y))
    y+=h
M.save(sys.argv[2])
