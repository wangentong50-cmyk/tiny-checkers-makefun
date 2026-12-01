import json,os,urllib.request as r
U=os.getenv("MAKEFUN_ENV_URL","")
S=[-1]*128;J=[-1]*128;M=[-1]*128
A=[-1,8,4,8,1,1,1,0,2,6,6,3,6,9,9,5,9,13,13,10,15,18,18,14,20,21,21,21,0,0,0,-1]
C=[0]*32;P=[A,C];DR=((0,1),(2,3),(0,1,2,3))
for q in range(32):
 a=q//4;b=(q%4)*2+a%2;C[q]=2*min(b,7-b)+2*min(a,7-a)-6
 for d,(x,y) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  u,v=a+x,b+y
  if 0<=u<8 and 0<=v<8:
   i=q*4+d;S[i]=u*4+v//2
   if 0<=a+2*x<8 and 0<=b+2*y<8:J[i]=(a+2*x)*4+(b+2*y)//2;M[i]=u*4+v//2
def H(sd,pa,oc,fo,tk,ou,kg):
 q=pa[-1];an=0
 for d in DR[2 if kg else sd]:
  l=J[q*4+d]
  if l<0 or oc>>l&1:continue
  md=M[q*4+d]
  if not fo>>md&1:continue
  an=1;t=tk|1<<md
  if not kg and (l>27 if sd==0 else l<4):ou.append((pa+(l,),t,1))
  else:H(sd,pa+(l,),oc&~(1<<md),fo&~(1<<md),t,ou,kg)
 if not an and tk:ou.append((pa,tk,0))
def G(b,w,k,sd):
 us=b if sd==0 else w;fo=w if sd==0 else b;oc=b|w;cp=[];m=us
 while m:
  s=m&-m;q=s.bit_length()-1;m^=s;H(sd,(q,),oc&~s,fo,0,cp,k>>q&1)
 if cp:
  o=[];sn=set()
  for mv in cp:
   ky=(mv[0][0],mv[0][-1],mv[1])
   if ky not in sn:sn.add(ky);o.append(mv)
  return o
 mv=[];m=us
 while m:
  s=m&-m;q=s.bit_length()-1;m^=s;kg=k>>q&1
  for d in DR[2 if kg else sd]:
   t=S[q*4+d]
   if t>=0 and not oc>>t&1:mv.append(((q,t),0,1 if not kg and (t>27 if sd==0 else t<4) else 0))
 return mv
def Y(b,w,k,sd,mv):
 pa,tk,cr=mv;a,z=pa[0],pa[-1]
 if sd==0:b^=1<<a|1<<z;w&=~tk
 else:w^=1<<a|1<<z;b&=~tk
 k&=~tk
 if k>>a&1:k^=1<<a|1<<z
 elif cr:k|=1<<z
 return b,w,k
def V(b,w,k,sd):
 s=0;mt=0;n=0
 for m,sg in((b,1),(w,-1)):
  while m:
   t=m&-m;q=t.bit_length()-1;m^=t;v=(100,140)[k>>q&1];s+=sg*(v+P[v>100][q if sg>0 else 31-q]);mt+=sg*v;n+=1
 s+=mt*(24-n)//96
 return s if sd==0 else -s
T={};K=[0]*256;D=0;B=32000;Z=100000
AB=Exception
def O(ms,k,pl,tm=None):
 return sorted(ms,key=lambda mv:-(100*mv[1].bit_count()+40*(mv[1]&k).bit_count()+mv[2]*30+(mv==tm)*10000+(mv==K[pl] or mv==K[pl+128])*500))
def Q(b,w,k,sd,al,be,pl,qt):
 global D;D+=1
 if D>B and not D&1023:raise AB
 if qt>=40:return 0
 st=V(b,w,k,sd)
 if st>=be:return be
 if st>al:al=st
 ms=G(b,w,k,sd)
 if not ms:return -Z+pl
 ms=[mv for mv in ms if mv[1] or mv[2]]
 if not ms:return al
 for mv in O(ms,k,pl):
  nb,nw,nk=Y(b,w,k,sd,mv)
  sc=-Q(nb,nw,nk,1-sd,-be,-al,pl+1,0)
  if sc>=be:return be
  if sc>al:al=sc
 return al
def N(b,w,k,sd,d,al,be,pl,qt):
 global D;D+=1
 if D>B and not D&1023:raise AB
 if qt>=40:return 0
 if d<=0:return Q(b,w,k,sd,al,be,pl,qt)
 ky=(b,w,k,sd);en=T.get(ky);tm=None
 if en and en[0]>=d:
  sc=en[2]
  if en[1]==1 or en[1]==2 and sc>=be or en[1]==3 and sc<=al:return sc
  tm=en[3]
 ms=G(b,w,k,sd)
 if not ms:return -Z+pl
 ms=O(ms,k,pl,tm);bs=-Z-1;bm=None;fl=3
 for j,mv in enumerate(ms):
  nb,nw,nk=Y(b,w,k,sd,mv);q2=0 if mv[1] else qt+1
  if j>2 and d>2 and mv[1]+mv[2]==0:
   sc=-N(nb,nw,nk,1-sd,d-2,-al-1,-al,pl+1,q2)
   if sc>al:sc=-N(nb,nw,nk,1-sd,d-1,-be,-al,pl+1,q2)
  else:sc=-N(nb,nw,nk,1-sd,d-1,-be,-al,pl+1,q2)
  if sc>bs:bs=sc;bm=mv
  if bs>al:al=bs;fl=1
  if al>=be:
   fl=2
   if not mv[1] and K[pl]!=mv:K[pl+128]=K[pl];K[pl]=mv
   break
 T[ky]=(d,fl,bs,bm)
 return bs
def W(b,w,k,sd,qt):
 global D
 ms=G(b,w,k,sd)
 if len(ms)==1:return ms[0]
 D=0;best=ms[0];ms=O(ms,k,0)
 for d in range(1,13):
  try:
   al=-Z-1;bb=None;bs=-Z-1
   for mv in ms:
    nb,nw,nk=Y(b,w,k,sd,mv)
    sc=-N(nb,nw,nk,1-sd,d-1,-Z-1,-al,1,0 if mv[1] else qt+1)
    if sc>bs:bs=sc;bb=mv
    if sc>al:al=sc
   best=bb;ms=O(ms,k,0,bb)
  except AB:break
 return best
def X(p,bo):
 try:return json.load(r.urlopen(U+p,json.dumps(bo).encode()))
 except Exception:raise SystemExit(1)
if __name__=="__main__":
 if not U:raise SystemExit
 while (g:=X("/game",{}))["status"]!="done":
  while g["status"]=="your_move":
   a=g["position"].split();b=w=k=0
   for i,ch in enumerate(a[0]):
    if ch in'bB':b|=1<<i
    if ch in'BW':k|=1<<i
    if ch in'wW':w|=1<<i
   sd=0 if a[1]=='b' else 1;qt=int(a[2])
   mv=W(b,w,k,sd,qt)
   tx="".join(chr(97+(s%4)*2+(s//4)%2)+str(s//4+1) for s in mv[0])
   if tx not in g["legal_moves"]:tx=g["legal_moves"][0]
   g=X("/move",{"game":g["game"],"move":tx})
