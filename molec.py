from fractl import *
from gl import *
import keyboard as kb
at=[a for a in "HKYVWBCNPOSFIU"]
at.extend(["Li","Be","Na","Mg","Ca","Rb","Sr","Cs","Ba","Fr","Ra","Sc","Ti","Zr","Hf","Rf","Nb","Ta","Db","Cr","Mo","Sg","Mn","Tc","Re","Bh","Fe","Ru","Os","Hs","Co","Rh","Ir","Mt","Ni","Pd","Pt","Ds","Cu","Ag","Au","Rg","Zn","Cd","Hg","Cn","Al","Ga","In"
,"Tl","Nh","Si","Ge","Sn","Pb","Fl","As","Sb","Bi","Mc","Se","Te","Po","Lv","Cl","Br","At","Ts","He","Ne","Ar","Kr","Xe","Rn","Og","La","Ce","Pr","Nd","Pm","Sm","Eu","Gd","Tb","Dy","Ho","Er","Tm","Yb","Lu","Ac","Th","Pa","Np","Pu","Am","Cm","Bk","Cf","Es"
,"Fm","Md","No","Lr"])
kb.words=at
kb.dgae=True
kb.alst=[0,2,1]

def qstr(n):
  n=int(n)
  return str(n) if n!=1 else ""
class Mlcl:
  cnts=""
  at=[]
  def init(s):
    s.at=[]
    return s
  def add(s,c):
    if c.isdigit() and len(s.at)==0:
      if len(s.cnts)==0 and int(c)<1:
        return
      s.cnts+=c
      return
    if c in at:
      return s.at.append([c,1,""])
    if c.isdigit():
      l=len(s.at)-1
      a=s.at[l]
      if len(a[2])>0 or int(c)>0:
        a[2]+=c
        a[1]=int(a[2])
      s.at[l]=a
  def bs(s):
    if len(s.at)>0:
      l=len(s.at)-1
      a=s.at[l]
      if len(a[2])>0:
        a[2]=a[2][:-1]
        s.at[l]=a
        return
      return s.at.pop()
    s.cnts=s.cnts[:-1]
  def emp(s):
    return len(s.cnts)+len(s.at)==0
  def amnt(s):
    c=s.cnts
    if c=="": return 1
    return int(c)
  def render(s,x,y):
    l=0
    for a in s.cnts:
      draw_string(x+l,y,a)
      l+=10
    for a in s.at:
      draw_string(x+l,y,a[0])
      l+=len(a[0])*10
      draw_string(x+l,y+6,a[2],(0,0,0),"small")
      l+=len(a[2])*8
    return l
  def atidx(s,a):
    for i in range(0,len(s.at)):
      if s.at[i][0]==a:
        return i
  def insat(s,a,q):
    i=s.atidx(a)
    if i==None:
      i=len(s.at)
      s.at.append([a,0,""])
    e=s.at[i]
    e[1]+=q
    e[2]=qstr(e[1])
  def sam(s,a):
    s.cnts=qstr(a)
  def mult(s,f):
    s.sam(f*s.amnt())
  def sim(m):
    c=cfm([e[1] for e in m.at])
    m.mult(c)
    for i in range(0,len(m.at)):
      m.at[i][1]//=c
      m.at[i][2]=qstr(m.at[i][1])
  def sum(*ms,dsi=True):
    o=Mlcl()
    for m in ms:
      q=m.amnt()
      for a in m.at:
        o.insat(a[0],q*a[1])
    if dsi: o.sim()
    return o
class Mmh:
  m=[]
  act=0
  sel=0
  def crm(s,a):
    return [Mlcl().init() for i in range(0,a)]
  def init(s):
    a=s.act
    if a==0: s.m=s.crm(3)
  def rc(s,a,c):
    sb=[0,0]
    p=[0,0]
    op=[0,0]
    rs=[]
    mh=0
    i=-1
    for e in a:
      i+=1
      if e[5]==0:
        sb[0]=384-e[3]
        p[0]=e[1]
        op[0]=e[1]
      if e[6]==0:
        sb[1]=192-e[4]
        p[1]=e[2]
        op[1]=e[2]
      r=e[0]
      if i==c:
        rect(p[0],p[1],2,16,(100,100,100))
      h=18
      if type(r)==str:
        draw_string(p[0],p[1],r,e[7][0],e[7][1])
        l=len(r)*12
      else:
        l=r.render(p[0],p[1])
      mh=max(h,mh)
      rs.append([p[0],p[1],l,h])
      if l<2 or h<16:
        if l==0 or h==0:
          l=0
          h=0
        rs.append([p[0],p[1]+h,2,16-h])
      p[0]+=l
      if p[0]>sb[0]:
        p[0]=op[0]
        p[1]+=mh
    return rs
  def render(s):
    a=s.act
    t=("> "+["Sum"][a],
    3,2,0,0,0,0,((0,0,0),"small"))
    if a==0:
      return s.rc([
        (s.m[0],6,14,4,4,0,0),
        ("+",2,0,0,0,1,1,((0,0,0),"medium")),
        (s.m[1],2,0,0,0,1,1),
        ("=",2,0,0,0,1,1,((0,0,0),"medium")),
        (s.m[2],2,0,0,0,1,1)
      ,t],s.sel*2)
  def word(s,w):
    s.m[s.sel].add(w)
  def char(s,k):
    if k==64:
      s.m[s.sel].bs()
    if k==25:
      s.sel=min(s.sel+1,len(s.m)-1)
    if k==23:
      s.sel=max(s.sel-1,0)
    if k==95:
      if s.act==0:
        s.m[2]=Mlcl.sum(s.m[0],s.m[1])
    return rend()
m=Mmh()
m.init()
r=m.render()

def rend():
  #clear_screen()
  #m.render()
  #kb.render()
  global r
  for e in r:
    rect(e[0],e[1],e[2],e[3],(256,256,256))
  r=m.render()
  show_screen()
def onwd(w):
  if (not w.isdigit()) and (not w in at): return
  m.word(w)
  rend()
def onch(k):
  m.char(k)
kb.onwd=onwd
kb.onch=onch
kb.pwak=None

while True:
  kb.update()