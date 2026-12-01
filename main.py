import json,os,urllib.request
SB=[];SW=[];SK=[];JB=[];JW=[];JK=[]
for r in range(8):
 for c in range(4):
  f=2*c+(r&1);b=[];w=[];k=[];x=[];y=[];z=[]
  for df,dr in ((-1,1),(1,1),(-1,-1),(1,-1)):
   f2=f+df;r2=r+dr
   if 0<=f2<8 and 0<=r2<8:
    t=r2*4+(f2>>1)
    (b if dr>0 else w).append(t);k.append(t)
    f3=f+2*df;r3=r+2*dr
    if 0<=f3<8 and 0<=r3<8:
     m=(r2*4+(f2>>1),r3*4+(f3>>1))
     (x if dr>0 else y).append(m);z.append(m)
  SB.append(b);SW.append(w);SK.append(k);JB.append(x);JW.append(y);JK.append(z)
PM=[0,4,9,15,22,30,40,0]
PK=[]
for r in range(8):
 for c in range(4):
  f=2*c+(r&1);PK.append(int(6-abs(f-3.5)-abs(r-3.5)))
def ev(B):
 s=0;n=0
 for i,p in enumerate(B):
  if p==1:s+=100+PM[i>>2];n+=1
  elif p==2:s+=150+2*PK[i];n+=1
  elif p==-1:s-=100+PM[7-(i>>2)];n+=1
  elif p==-2:s-=150+2*PK[31-i];n+=1
 return s*(124-n)//100
def jmp(B,s,sd,path,cap,out):
 p=B[s];k=p*p==4
 J=JK[s] if k else JB[s] if sd>0 else JW[s]
 f=1
 for m,l in J:
  if B[l]==0 and B[m]*sd<0:
   f=0;q=B[m];B[s]=0;B[m]=0;B[l]=p
   if not k and (l>27 if sd>0 else l<4):out.append((path+(l,),cap+(m,)))
   else:jmp(B,l,sd,path+(l,),cap+(m,),out)
   B[s]=p;B[m]=q;B[l]=0
 if f and cap:out.append((path,cap))
def gen(B,sd):
 out=[];st=[];cp=0
 for s,p in enumerate(B):
  if p*sd<=0:continue
  k=p*p==4
  J=JK[s] if k else JB[s] if sd>0 else JW[s]
  f=0
  for m,l in J:
   if B[l]==0 and B[m]*sd<0:
    cp=1;f=1;q=B[m];B[s]=0;B[m]=0;B[l]=p
    if not k and (l>27 if sd>0 else l<4):out.append(((s,l),(m,)))
    else:jmp(B,l,sd,(s,l),(m,),out)
    B[s]=p;B[m]=q;B[l]=0
  if not f:
   S=SK[s] if k else SB[s] if sd>0 else SW[s]
   for l in S:
    if B[l]==0:st.append(((s,l),()))
 return out if cp else st
TT={};N=0;NB=15000;K=[0]*128;H=[[0]*32 for _ in range(32)]
class A(Exception):pass
def do(B,m):
 a,c=m;q=B[a[0]];B[a[0]]=0;v=[B[x] for x in c]
 for x in c:B[x]=0
 e=a[-1];p=q
 if q*q==1 and(e>27 or e<4):p=q*2
 B[e]=p
 return q,v
def undo(B,m,u):
 a,c=m;q,v=u;B[a[-1]]=0;B[a[0]]=q
 for x,y in zip(c,v):B[x]=y
def sr(B,sd,d,al,be,pl):
 global N;N+=1
 if N>NB:raise A
 e=0
 if d>0:
  k=(tuple(B),sd);e=TT.get(k)
  if e and e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1 and e[1]>=be:return e[1]
   if e[2]==2 and e[1]<=al:return e[1]
 ms=gen(B,sd)
 if not ms:return -9999+pl
 cp=1 if ms[0][1] else 0
 if d<=0 and not cp:return ev(B)*sd
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 ms.sort(key=lambda m:(len(m[1]),150 if m[1] and B[m[1][0]]*B[m[1][0]]==4 else 100 if m[1] else 0,m==K[pl],H[m[0][0]][m[0][-1]]),reverse=True)
 ao=al;bs=None;bv=-10**9
 for i,m in enumerate(ms):
  u=do(B,m)
  if i:v=-sr(B,-sd,d-1,-al-1,-al,pl+1)
  else:v=-sr(B,-sd,d-1,-be,-al,pl+1)
  if i and al<v<be:v=-sr(B,-sd,d-1,-be,-al,pl+1)
  undo(B,m,u)
  if v>bv:bv=v;bs=m
  if bv>al:al=bv
  if al>=be:
   if not m[1]:K[pl]=m;H[m[0][0]][m[0][-1]]+=d*d
   break
 if d>0:TT[k]=(d,bv,0 if ao<bv<be else 1 if bv>=be else 2,bs)
 return bv
def root(B,sd):
 ms=gen(B,sd)
 if len(ms)<2:return ms[0]
 global N;N=0;bm=ms[0]
 try:
  for d in range(1,14):
   al=-10**9;cur=bm
   for i,m in enumerate(ms):
    u=do(B,m)
    if i:v=-sr(B,-sd,d-1,-al-1,-al,1)
    else:v=-sr(B,-sd,d-1,-10**9,-al,1)
    if i and al<v:v=-sr(B,-sd,d-1,-10**9,-al,1)
    undo(B,m,u)
    if v>al:al=v;cur=m
   bm=cur;ms.remove(bm);ms.insert(0,bm)
 except A:pass
 return bm
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
U=os.environ['MAKEFUN_ENV_URL']
def post(p,d):
 q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q) as r:return json.load(r)
def nm(s):
 return chr(97+2*(s&3)+((s>>2)&1))+str((s>>2)+1)
g=post('/game',{})
while g.get('status')!='done':
 if g.get('status')=='your_move':
  B=[M[c] for c in g['position'][:32]]
  sd=1 if g['colour']=='black' else -1
  mv=''.join(nm(s) for s in root(B,sd)[0])
  if mv not in g.get('legal_moves',[]):mv=g['legal_moves'][0]
  try:g=post('/move',{'game':g['game'],'move':mv})
  except Exception:g=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
 else:g=post('/game',{})
