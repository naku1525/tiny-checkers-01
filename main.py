import json,os,urllib.request as U
SQ=[f"{'abcdefgh'[(i%4)*2+(i//4&1)]}{i//4+1}"for i in range(32)]
_rc=[(i//4,(i%4)*2+(i//4&1))for i in range(32)]
_idx={_rc[i]:i for i in range(32)}
ST=[[None]*4 for _ in range(32)]
JP=[[None]*4 for _ in range(32)]
for i,(r,c)in enumerate(_rc):
 for d,(dr,dc)in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  nr,nc=r+dr,c+dc
  if 0<=nr<8 and 0<=nc<8:
   ST[i][d]=_idx[(nr,nc)]
   jr,jc=nr+dr,nc+dc
   if 0<=jr<8 and 0<=jc<8:JP[i][d]=(_idx[(nr,nc)],_idx[(jr,jc)])
def parse_pos(s):
 p=s.split()
 return list(p[0]),p[1],int(p[2])if len(p)>2 else 0
def gen_moves(b,s):
 opp,own=("wW","bB")if s=="b"else("bB","wW")
 caps,q=[],[]
 def dfs(bd,sq,pc,path):
  f=0
  for d in((0,1,2,3)if pc in"BW"else((0,1)if s=="b"else(2,3))):
   j=JP[sq][d]
   if j and bd[j[0]]in opp and bd[j[1]]==".":
    f=1;nb=bd[:];nb[sq]=nb[j[0]]="."
    cr=(pc=="b"and j[1]>=28)or(pc=="w"and j[1]<=3)
    np=pc.upper()if cr else pc
    nb[j[1]]=np;npth=path+SQ[j[1]]
    if cr:caps.append((npth,nb,1))
    else:dfs(nb,j[1],np,npth)
  if not f and len(path)>2:caps.append((path,bd,1))
 for i,p in enumerate(b):
  if p in own:dfs(b,i,p,SQ[i])
 if caps:return caps
 for i,p in enumerate(b):
  if p in own:
   for d in((0,1,2,3)if p in"BW"else((0,1)if s=="b"else(2,3))):
    dst=ST[i][d]
    if dst is not None and b[dst]==".":
     nb=b[:];nb[i]="."
     nb[dst]=p.upper()if(p=="b"and dst>=28)or(p=="w"and dst<=3)else p
     q.append((SQ[i]+SQ[dst],nb,0))
 return q
def evaluate(b,s):
 sc=0
 for i,p in enumerate(b):
  if p==".":continue
  r=i//4;c=3 if 1<=i%4<=2 else 0
  if p=="b":sc+=100+r*4+c
  elif p=="B":sc+=180+int((3.5-abs(r-3.5))*4)
  elif p=="w":sc-=100+(7-r)*4+c
  else:sc-=180+int((3.5-abs(r-3.5))*4)
 return sc if s=="b"else -sc
INF=10**6
class _Cut(Exception):pass
def search(pos_str,legal_moves=None,node_budget=5000):
 b,s,pl=parse_pos(pos_str)
 mvs=gen_moves(b,s)
 if legal_moves is not None:
  ls=set(legal_moves);mvs=[m for m in mvs if m[0]in ls]
 if not mvs:return None,-INF
 if len(mvs)==1:return mvs[0][0],0
 tt={};nd=0
 def ab(bd,sd,nc,dp,al,bt):
  nonlocal nd;nd+=1
  if nd>=node_budget:raise _Cut()
  if nc>=40:return 0,None
  k=("".join(bd),sd);e=tt.get(k);bm=None
  if e:
   ed,ef,ev,em=e
   if ed>=dp:
    if ef==0:return ev,em
    if ef==1 and ev>al:al=ev
    elif ef==2 and ev<bt:bt=ev
    if al>=bt:return ev,em
   bm=em
  ms=gen_moves(bd,sd)
  if not ms:return-INF+(100-dp),None
  if dp<=0:return evaluate(bd,sd),None
  if bm:ms.sort(key=lambda m:0 if m[0]==bm else 1)
  oa=al;ns="w"if sd=="b"else"b";bs=-INF;ch=ms[0][0]
  for mv,nb,ic in ms:
   v=-ab(nb,ns,0 if ic else nc+1,dp-1,-bt,-al)[0]
   if v>bs:bs=v;ch=mv
   if v>al:al=v
   if al>=bt:break
  tt[k]=(dp,2 if bs<=oa else(1 if bs>=bt else 0),bs,ch)
  return bs,ch
 bm,bv=mvs[0][0],0
 for d in range(1,20):
  try:
   al,bt=-INF,INF;ns="w"if s=="b"else"b";cb,cv=mvs[0][0],-INF
   ord_m=sorted(mvs,key=lambda m:0 if m[0]==bm else 1)if bm else mvs
   for mv,nb,ic in ord_m:
    v=-ab(nb,ns,0 if ic else pl+1,d-1,-bt,-al)[0]
    if v>cv:cv=v;cb=mv
    if v>al:al=v
   bm,bv=cb,cv
   if abs(bv)>INF-1000:break
  except _Cut:break
 return bm,bv
def post(u,d):
 r=U.Request(u,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"},method="POST")
 with U.urlopen(r)as f:return json.loads(f.read().decode())
def main():
 eu=os.environ.get("MAKEFUN_ENV_URL","").rstrip("/")
 if not eu:return
 while 1:
  try:st=post(f"{eu}/game",{})
  except Exception:break
  g=st.get("game")
  while not st.get("done")and not st.get("terminal"):
   pos=st.get("position")or st.get("state")
   if not pos:break
   mv,val=search(pos,st.get("legal_moves"))
   if mv is None or val<=-INF+500:post(f"{eu}/resign",{"game":g});break
   st=post(f"{eu}/move",{"game":g,"move":mv})
if __name__=="__main__":main()
