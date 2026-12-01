import os,json,http.client as C
def A(q,d,n):
 r=q>>2;f=(q&3)*2+(r&1);a=1 if d<2 else-1;b=-1 if d%2==0 else 1
 x=r+n*a;y=f+n*b
 return x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1
S=[[A(q,d,1)for d in range(4)]for q in range(32)]
J=[[A(q,d,2)for d in range(4)]for q in range(32)]
def Y(q,g):
 r=q>>2;f=(q&3)*2+(r&1)
 if g:return 300+3*(min(f,7-f)+min(r,7-r))-6
 return 100+(0,0,2,4,7,11,16,0)[r]+(3 if 2<=r<6 and 2<=f<6 else 0)-(f==0 or f==7)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
def E(u,t,k,s):
 p=m=0;U=u|t
 while u:
  b=u&-u;u^=b;q=b.bit_length()-1;g=k>>q&1;m+=300 if g else 100;p+=Y(q if s==0 else 31-q,g)
 while t:
  b=t&-t;t^=b;q=b.bit_length()-1;g=k>>q&1;m-=300 if g else 100;p-=Y(31-q if s==0 else q,g)
 n=U.bit_count()
 return p+m*(24-n)//96
def B(m):
 while m:
  b=m&-m;yield b.bit_length()-1;m^=b
def j(q,a,g,d,c,o,t,y,z,h):
 e=0
 for i in d:
  l=J[q][i]
  if l<0 or o>>l&1:continue
  n=S[q][i]
  if t>>n&1==0:continue
  e=1;w=y|1<<n;v=t&~(1<<n);x=o&~(1<<n);z.append(l)
  if not g and l in c:h.append((a,l,w,1,tuple(z)))
  else:j(l,a,g,d,c,x,v,w,z,h)
  z.pop()
 if not e and y:h.append((a,q,y,0,tuple(z)))
def G(u,t,k,s):
 o=u|t;c=(28,29,30,31)if s==0 else(0,1,2,3);h=[]
 for q in B(u):
  g=k>>q&1;d=(0,1,2,3)if g else((0,1)if s==0 else(2,3))
  j(q,q,g,d,c,o&~(1<<q),t,0,[q],h)
 if h:return h
 for q in B(u):
  g=k>>q&1;d=(0,1,2,3)if g else((0,1)if s==0 else(2,3))
  for i in d:
   y=S[q][i]
   if y>=0 and o>>y&1==0:h.append((q,y,0,1 if not g and y in c else 0,(q,y)))
 return h
def M(u,t,k,m):
 f,y,c,w,_=m;n=k&~c
 if k>>f&1 or w:n|=1<<y
 n&=~(1<<f)
 return t&~c,(u&~(1<<f))|1<<y,n
T={};K=[0]*256;H=[0]*1024;N=0;L=6000;A=0
def F(u,t,k,s,d,a,b,p,q,g):
 global N,A
 N+=1
 if N>L:A=1;return 0
 if q>=40:return 0
 m=G(u,t,k,s)
 if not m:return-100000+p
 if g>=400:return 0
 if p>=128 or d<=0 and not m[0][2]:return E(u,t,k,s)
 z=(u,t,k,s,q,g if g>380 else 0)
 e=T.get(z);y=None
 if e and e[1]>=d:
  v=e[0]
  if v>99800:v-=p
  elif v<-99800:v+=p
  if e[2]==1:return v
  if e[2]==2 and v>=b:return v
  if e[2]==3 and v<=a:return v
  y=e[3]
 def o(x):
  if y and x[:3]==y[:3]:return 1<<30
  if x[2]:
   v=0
   for z in B(x[2]):v+=300 if k>>z&1 else 100
   return(1<<29)+v+x[3]
  if x[3]:return 1<<28
  if K[2*p]==x[0]*32+x[1]:return(1<<27)+1
  if K[2*p+1]==x[0]*32+x[1]:return 1<<27
  return H[x[0]*32+x[1]]
 m.sort(key=o,reverse=True)
 a0=a;w=-100001;n=m[0]
 for x in m:
  U,V,W=M(u,t,k,x)
  v=-F(U,V,W,s^1,d-1,-b,-a,p+1,0 if x[2] else q+1,g+1)
  if A:return 0
  if v>w:w=v;n=x
  if v>a:a=v
  if a>=b:
   if not x[2] and not x[3]:
    if K[2*p]!=x[0]*32+x[1]:K[2*p+1]=K[2*p];K[2*p]=x[0]*32+x[1]
    H[x[0]*32+x[1]]+=d*d+1
   break
 v=w
 if v>99800:v+=p
 elif v<-99800:v-=p
 T[z]=(v,d,3 if w<=a0 else 2 if w>=b else 1,n)
 return w
def R(u,t,k,s,q,g,r):
 global N,A
 if len(r)==1:return r[0]
 o=list(r);b=o[0]
 for d in range(1,13):
  N=0;A=0;a=-100001;z=[]
  for x in o:
   U,V,W=M(u,t,k,x)
   v=-F(U,V,W,s^1,d-1,-100001,-a,1,0 if x[2] else q+1,g+1)
   if A:break
   z.append((v,x))
   if v>a:a=v
  else:
   z.sort(key=lambda i:-i[0]);o=[x for _,x in z];b=o[0]
   if z[0][0]>=99872:break
   continue
  break
 return b
h=C.HTTPConnection(os.environ['MAKEFUN_ENV_URL'].split('/')[2])
def Q(p,b):
 h.request('POST',p,json.dumps(b))
 return json.load(h.getresponse())
while 1:
 g=Q('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  z=g['position'].split();s=1 if z[1]=='w' else 0;q=int(z[2]);b=w=k=0
  for i,c in enumerate(z[0]):
   if c!='.':
    if c in 'bB':b|=1<<i
    else:w|=1<<i
    if c.isupper():k|=1<<i
  u,t=(w,b)if s else(b,w)
  r=[]
  for x in g['legal_moves']:
   y=[(int(x[i+1])-1)*4+((ord(x[i])-97)>>1)for i in range(0,len(x),2)]
   c=0
   for a,v in zip(y,y[1:]):
    if abs((v>>2)-(a>>2))==2:
     ra=a>>2;fa=(a&3)*2+(ra&1);rb=v>>2;fb=(v&3)*2+(rb&1)
     c|=1<<((ra+rb)//2*4+((fa+fb)//2>>1))
   r.append((y[0],y[-1],c,1 if y[-1]>=28 or y[-1]<4 else 0,tuple(y)))
  m=R(u,t,k,s,q,g['plies'],r)
  g=Q('/move',{'game':g['game'],'move':''.join(chr(97+((x&3)*2+((x>>2)&1)))+str((x>>2)+1)for x in m[4])})
