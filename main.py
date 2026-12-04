import json,os,sys,urllib.request as q
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
SQ=[F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in range(32)]
N=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for i in range(32):
 r,k=divmod(i,4);f=2*k+(r&1)
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   N[i][d]=r1*4+(f1-(r1&1))//2
   r2,f2=r+2*dr,f+2*df
   if 0<=r2<8 and 0<=f2<8:J[i][d]=r2*4+(f2-(r2&1))//2
M={}
for i in range(32):
 for d in range(4):
  if J[i][d]>=0:M[(i,J[i][d])]=N[i][d]
MN=((1,2),(3,4))
DR=((0,1),(0,1,2,3),(2,3),(0,1,2,3))
V=(0,100,300,100,300)
def G(b,s):
 m=MN[s];c=[]
 for i in range(32):
  p=b[i]
  if p in m:C(b,i,p,s,[i],c)
 if c:return c
 o=[]
 for i in range(32):
  p=b[i]
  if p in m:
   for d in DR[p-1]:
    j=N[i][d]
    if j>=0 and b[j]==0:o.append([i,j])
 return o
def C(b,i,p,s,pa,c):
 m=MN[s];g=False
 for d in DR[p-1]:
  mm=N[i][d];l=J[i][d]
  if mm>=0 and l>=0 and b[l]==0 and b[mm]!=0 and b[mm] not in m:
   t=b[mm];b[mm]=0;b[i]=0;b[l]=p;g=True;r=l//4
   if (p==1 and r==7) or (p==3 and r==0):c.append(pa+[l])
   else:C(b,l,p,s,pa+[l],c)
   b[mm]=t;b[i]=p;b[l]=0
 if not g and len(pa)>1:c.append(pa)
def D(b,pa):
 p0=b[pa[0]];t=[];b[pa[0]]=0;cu=pa[0]
 for nx in pa[1:]:
  if abs(nx//4-cu//4)==2:
   md=M[(cu,nx)];t.append((md,b[md]));b[md]=0
  cu=nx
 p=p0;r=pa[-1]//4
 if p==1 and r==7:p=2
 elif p==3 and r==0:p=4
 b[pa[-1]]=p
 return (p0,t)
def Z(b,pa,u):
 p0,t=u;b[pa[-1]]=0;b[pa[0]]=p0
 for sq,v in t:b[sq]=v
def E(b):
 s=0
 for i in range(32):
  p=b[i]
  if p==1:s+=100+(i//4)*2
  elif p==2:s+=300+(i//4)*2
  elif p==3:s-=100+(7-i//4)*2
  elif p==4:s-=300+(7-i//4)*2
 return s
MA=1000000
IN=10**7
nd=0
B=22000
T={}
K={}
class A(Exception):pass
def CV(b,pa):
 v=0;cu=pa[0]
 for nx in pa[1:]:
  if abs(nx//4-cu//4)==2:v+=V[b[M[(cu,nx)]]]
  cu=nx
 return v
def S(b,s,dp,a,be,pl,nc):
 global nd
 nd+=1
 if nd>B:raise A
 if nc>=40:return 0
 ky=bytes(b)+bytes((s,))
 e=T.get(ky);tm=None
 if e is not None:
  ed,evv,ef,ep=e
  if ed>=dp and dp>0:
   if ef==0:return evv
   if ef==1 and evv>a:a=evv
   elif ef==2 and evv<be:be=evv
   if a>=be:return evv
  tm=ep
 ms=G(b,s)
 if not ms:return -MA+pl
 ic=len(ms[0])>2 or abs(ms[0][-1]//4-ms[0][0]//4)==2
 if dp<=0 and not ic:
  v=E(b)
  return v if s==0 else -v
 if dp<=0:dp=1
 def ok(pa):
  if tm is not None and pa==tm:return 10**9
  if ic:return CV(b,pa)
  k=K.get(pl)
  if k is not None and pa in k:return 500000
  return 0
 ms.sort(key=ok,reverse=True)
 a0=a;bs=-IN;bp=ms[0];fi=True
 for pa in ms:
  u=D(b,pa);nn=0 if u[1] else nc+1
  if fi:
   v=-S(b,1-s,dp-1,-be,-a,pl+1,nn);fi=False
  else:
   v=-S(b,1-s,dp-1,-a-1,-a,pl+1,nn)
   if a<v<be:v=-S(b,1-s,dp-1,-be,-a,pl+1,nn)
  Z(b,pa,u)
  if v>bs:bs=v;bp=pa
  if v>a:a=v
  if a>=be:
   if not ic:
    k=K.setdefault(pl,[])
    if pa not in k:
     k.append(pa);del k[:-2]
   break
 if len(T)>120000:T.clear()
 T[ky]=(dp,bs,0 if a0<bs<be else (2 if bs<=a0 else 1),bp)
 return bs
def H(b,s,nc=0):
 global nd
 ms=G(b,s)
 if len(ms)==1:return ms[0]
 bp=ms[0];dp=1
 while dp<=10:
  nd=0
  try:
   a=-IN;cu=bp
   for pa in ms:
    u=D(b,pa);nn=0 if u[1] else nc+1
    v=-S(b,1-s,dp-1,-IN,-a if a>-IN else IN,1,nn)
    Z(b,pa,u)
    if v>a:a=v;cu=pa
   bp=cu;ms.remove(cu);ms.insert(0,cu)
  except A:break
  dp+=1
 return bp
def P(pa,bo):
 r=q.Request(U+pa,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 with q.urlopen(r) as rs:return json.load(rs)
def R(pos):
 pt=pos.split();bd=[0]*32
 mp={"b":1,"B":2,"w":3,"W":4,".":0}
 for i,ch in enumerate(pt[0]):bd[i]=mp[ch]
 return bd,0 if pt[1]=="b" else 1,int(pt[2])
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  bd,s,nc=R(g["position"])
  mv="".join(SQ[i] for i in H(bd,s,nc))
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":mv})
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
