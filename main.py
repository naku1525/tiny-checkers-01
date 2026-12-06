import json,os,urllib.request as U
SQ=[chr(97+((i&3)<<1|(i>>2&1)))+str((i>>2)+1)for i in range(32)]
N1=[[-1]*4 for _ in range(32)];N2=[[-1]*4 for _ in range(32)]
for i in range(32):
 r,c=i>>2,(i&3)<<1|(i>>2&1)
 for d,(a,b)in enumerate(((-1,-1),(-1,1),(1,-1),(1,1))):
  if 0<=r+a<8 and 0<=c+b<8:N1[i][d]=(r+a)<<2|(c+b)>>1
  if 0<=r+2*a<8 and 0<=c+2*b<8:N2[i][d]=(r+2*a)<<2|(c+2*b)>>1
PB=b'44442332122112212332344345540000';PW=PB[::-1];PK=b'01101331244235533553244213310110'
def gen(b,s):
 e='wW'if s=='b'else'bB';k='B'if s=='b'else'W';dr=(2,3)if s=='b'else(0,1);cr=7 if s=='b'else 0;C=[]
 def dfs(p,q,c,pt,v):
  f=0
  for d in((0,1,2,3)if c in'BW'else dr):
   x=N1[q][d];y=N2[q][d]
   if x>=0 and y>=0 and x not in v and p[x]in e and p[y]=='.':
    f=1;np=p[:];np[q]='.';np[x]='.';np[y]=c
    if c in'bw'and(y>>2)==cr:np[y]=k;C.append((pt+SQ[y],np,1))
    else:dfs(np,y,c,pt+SQ[y],v|{x})
  if not f and len(pt)>2:C.append((pt,p,1))
 for i,c in enumerate(b):
  if c in(s,k):dfs(b,i,c,SQ[i],set())
 if C:return C
 M=[]
 for i,c in enumerate(b):
  if c in(s,k):
   for d in((0,1,2,3)if c in'BW'else dr):
    x=N1[i][d]
    if x>=0 and b[x]=='.':np=b[:];np[i]='.';np[x]=k if c in'bw'and(x>>2)==cr else c;M.append((SQ[i]+SQ[x],np,0))
 return M
def ev(b,s,p5):
 if p5>=40:return 0
 sc=bc=wc=0
 for i,c in enumerate(b):
  if c=='b':sc+=52+PB[i];bc+=1
  elif c=='B':sc+=92+PK[i];bc+=1
  elif c=='w':sc-=52+PW[i];wc+=1
  elif c=='W':sc-=92+PK[i];wc+=1
 if not bc:return-9000
 if not wc:return 9000
 if bc+wc<=8:sc+=(bc-wc)*5
 return sc if s=='b'else-sc
class Eng:
 def __init__(self,bg=5000):self.bg=bg;self.tt={};self.hs={};self.kl={}
 def search(self,b,s,p5,lg=None):
  M=gen(b,s)
  if lg is not None:ls=set(lg);M=[m for m in M if m[0]in ls]
  if not M:return lg[0]if lg else''
  if len(M)==1:return M[0][0]
  nd=0;ab=0;bg=self.bg;tt=self.tt;hs=self.hs;kl=self.kl;best=M[0][0];ns='w'if s=='b'else'b'
  def ordm(ml,pl,tm):
   k1,k2=kl.get(pl,(0,0))
   return sorted(ml,key=lambda m:999 if m[0]==tm else(500+len(m[0])if m[2]else(400 if m[0][-1]in'18'else(300 if m[0]==k1 else(200 if m[0]==k2 else hs.get((s,m[0]),0))))),reverse=1)
  def qs(pb,ps,pp,al,be):
   nonlocal nd,ab;nd+=1
   if nd>=bg:ab=1;return 0
   st=ev(pb,ps,pp)
   if st>=be:return be
   if st>al:al=st
   nps='w'if ps=='b'else'b'
   for m in gen(pb,ps):
    if not m[2]:break
    v=-qs(m[1],nps,0,-be,-al)
    if ab:return 0
    if v>=be:return be
    if v>al:al=v
   return al
  def sf(pb,ps,pp,d,al,be,pl):
   nonlocal nd,ab;nd+=1
   if nd>=bg:ab=1;return 0
   if pp>=40:return 0
   k=(tuple(pb),ps);te=tt.get(k);tm=0
   if te and te[0]>=d:
    f,v,tm=te[1],te[2],te[3]
    if f==0 or(f==1 and v>=be)or(f==2 and v<=al):return v
   elif te:tm=te[3]
   if d<=0:return qs(pb,ps,pp,al,be)
   ml=gen(pb,ps)
   if not ml:return-9000+pl
   ml=ordm(ml,pl,tm);nps='w'if ps=='b'else'b';oa=al;bv=-99999;bm=ml[0][0]
   for m in ml:
    v=-sf(m[1],nps,0 if m[2]else pp+1,d-1,-be,-al,pl+1)
    if ab:return 0
    if v>bv:bv=v;bm=m[0]
    if v>al:al=v
    if al>=be:
     if not m[2]:
      k1,k2=kl.get(pl,(0,0))
      if bm!=k1:kl[pl]=(bm,k1)
      hs[(ps,bm)]=hs.get((ps,bm),0)+d*d
     break
   f=0 if oa<bv<be else 1 if bv>=be else 2
   if len(tt)>50000:tt.clear()
   tt[k]=(d,f,bv,bm);return bv
  for d in range(1,20):
   ab=0;al,be=-99999,99999;cb=best;bv=-99999
   for m in ordm(M,0,best):
    v=-sf(m[1],ns,0 if m[2]else p5+1,d-1,-be,-al,1)
    if ab:break
    if v>bv:bv=v;cb=m[0]
    if v>al:al=v
   if not ab:best=cb
   if nd>=bg or abs(bv)>8000:break
  return best
def post(u,d):
 r=U.Request(u,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 with U.urlopen(r,timeout=30)as f:return json.loads(f.read().decode())
def main():
 u=os.environ['MAKEFUN_ENV_URL'];e=Eng(5000)
 while 1:
  g=post(u+'/game',{})
  if g.get('done')or g.get('status')=='done':break
  gid=g['game'];st=g
  while 1:
   if st.get('status')in('over','done')or st.get('done'):break
   p=st['position'].split();mv=e.search(list(p[0]),p[1],int(p[2]),st.get('legal_moves'))
   st=post(u+'/move',{'game':gid,'move':mv})
if __name__=='__main__':main()
