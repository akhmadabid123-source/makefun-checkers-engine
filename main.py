import json,os,sys,urllib.request as Q
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("!")
F="abcdefgh"
S=[];J=[];P=[];K=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;s=[];j=[]
 for a,b in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   s.append(x*4+y//2);x+=a;y+=b
   if 0<=x<8 and 0<=y<8:j.append((x*4+y//2,(r+a)*4+(f+b)//2))
 S.append(s);J.append(j);P.append(r*6+(3-abs(f-3) if f<4 else 3-abs(f-4)));K.append(14-(abs(r-3)+abs(r-4)+abs(f-3)+abs(f-4)))
V=(0,100,175,-100,-175)
def A(i):
 r=i//4;return F[(i%4)*2+r%2]+str(r+1)
def I(n):return (int(n[1])-1)*4+(ord(n[0])-97)//2
def C(b,s,p,a,c,o):
 for d,m in J[s]:
  q=b[m]
  if q and (q-1)//2!=(p-1)//2 and not b[d]:
   if p&1 and (p==1)==((d//4)<(s//4)):continue
   b[m]=0;b[d]=b[s];b[s]=0
   if (p==1 and d>27)or(p==3 and d<4):
    b[d]=p+1;o.append((a+(d,),c+(m,)))
   else:
    n=len(o);C(b,d,p,a+(d,),c+(m,),o)
    if len(o)==n:o.append((a+(d,),c+(m,)))
   b[s]=p;b[d]=0;b[m]=q
def G(b,e):
 m=(1,2)if e>0 else(3,4);o=[]
 for s in range(32):
  if b[s] in m:C(b,s,b[s],(s,),(),o)
 if o:return o
 for s in range(32):
  if b[s] in m:
   p=b[s]
   for d in S[s]:
    if b[d]:continue
    if p&1 and (p==1)==((d//4)<(s//4)):continue
    o.append(((s,d),()))
 return o
def Y(b,v):
 a,c=v;p=b[a[0]];b[a[0]]=0
 for x in c:b[x]=0
 if p==1 and a[-1]>27:p=2
 if p==3 and a[-1]<4:p=4
 b[a[-1]]=p
def E(b):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+P[i]
  elif p==3:t-=100+P[31-i]
  elif p==2:t+=175+K[i]
  elif p==4:t-=175+K[i]
 return t
T={};D=[0];B=30000
class X(Exception):pass
def H(b,e,d,a,l,q=0):
 D[0]+=1
 if D[0]&1023==0 and D[0]>B:raise X
 k=(bytes(b),e,d);z=T.get(k)
 if z and z[0]>=d:
  v,f,_=z[1],z[2],z[3]
  if f==0:return v
  if f==1 and v>=l:return v
  if f==2 and v<=a:return v
 if d<=0:return W(b,e,a,l,q)
 v=G(b,e)
 if not v:return-10000-d
 a0=a
 v.sort(key=lambda m:-sum(abs(V[b[c]])for c in m[1])-50*((b[m[0][0]]==1 and m[0][-1]>27)or(b[m[0][0]]==3 and m[0][-1]<4)))
 if z and z[3] in v:v.remove(z[3]);v.insert(0,z[3])
 w=-10**9;bm=v[0]
 for m in v:
  n=b[:];Y(n,m);x=-H(n,-e,d-1,-l,-a)
  if x>w:w,bm=x,m
  if w>a:a=w
  if a>=l:break
 if len(T)<200000:T[k]=(d,w,1 if w>=l else 2 if w<=a0 else 0,bm)
 return w
def W(b,e,a,l,q):
 D[0]+=1
 if D[0]&1023==0 and D[0]>B:raise X
 s=e*E(b)
 if s>=l:return l
 if s>a:a=s
 if q>11:return a
 v=G(b,e)
 if not v:return-10000
 if not v[0][1]:return a
 for m in v:
  n=b[:];Y(n,m);x=-W(n,-e,-l,-a,q+1)
  if x>a:a=x
  if a>=l:break
 return a
def M(b,e,L):
 if len(L)==1:return L[0]
 R=[]
 for m in L:
  a=tuple(I(m[i:i+2])for i in range(0,len(m),2));c=[]
  for x,y in zip(a,a[1:]):
   rx,fx=x//4,(x%4)*2+(x//4)%2;ry,fy=y//4,(y%4)*2+(y//4)%2
   if abs(rx-ry)==2:c.append((rx+ry)//2*4+(fx+fy)//4)
  R.append(((a,tuple(c)),m))
 D[0]=0;t=R[0][1]
 try:
  for d in range(1,11):
   u=t;w=-10**9;a=-10**9
   for v,m in R:
    n=b[:];Y(n,v);x=-H(n,-e,d-1,-10**9,-a)
    if x>w:w,u=x,m
    if x>a:a=x
   t=u
 except X:pass
 except Exception:pass
 return t
def O(p,y):
 r=Q.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with Q.urlopen(r) as s:return json.load(s)
 except Exception:sys.exit(p)
while True:
 g=O("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"];b=[".bBwW".index(c)for c in z.split()[0]]
  g=O("/move",{"game":g["game"],"move":M(b,1 if z.split()[1]=="b" else-1,g["legal_moves"])})
 print("game",g["game"],g["outcome"],g["reason"],file=sys.stderr)
