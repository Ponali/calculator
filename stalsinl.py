# Statistics list input library
from gl import *
from chooselb import *
from txtil import gnum,gint

def title(s):
  draw_string(0,0,s,(0,0,0),"small")
  rect(0,10,384,1,(100,100,100))
  #show_screen()

class Stat:
  def getbrg(s):
    b=[]
    return s
  #class StatLst(Stat):
  def getbsc(s):
    ty=s.ty
    ttl="Basic list input" if s.ty==0 else "Basic table input"
    def cl():
      clear_screen()
      title(ttl)
      if ty==1:
        draw_string(  0,13,"Idx",(0,0,0),"small")
        draw_string( 30,13,"Values",(0,0,0),"small")
        draw_string(186,13,"Effectives",(0,0,0),"small")
    cl()
    l=gint(None,9,"Length?" if s.ty==0 else "# Values?",wbg=True)
    while getkey()==95:
      continue
    v=[0 for i in range(l)]
    e=[1 for i in range(l)]
    ip=11 if ty==0 else 10
    c=0
    def gy(i):
      return (i%ip)*16+12+(12 if s.ty==1 else 0)
    def ri(i,s):
      #print("ri "+str(i))
      y=gy(i)
      mc=(0,0,0) if s else (102,102,102)
      draw_string(  0,y+4,str(i+1)+".",(120,120,120),"small")
      draw_string( 30,y  ,str(v[i]),mc)
      if ty==1:
        draw_string(180,y+5,"x",mc,"small")
        draw_string(186,y  ,str(e[i]),mc)
      #show_screen()
    def rp(i):
      cl()
      #print("rp "+str(i))
      i=(i//ip)*ip
      for j in range(i,min(i+ip,len(v))):
        ri(j,c==j)
      show_screen()
    rp(c)
    def kdwn(k):
      def mv(d):
        cb=c
        c=max(min(c+d,len(v)-1),0)
        #if d==ip: print(c//ip,cb//ip)
        if c//ip!=cb//ip:
          rp(c)
        else:
          ri(cb,False)
          ri(c,True)
          show_screen()
      if k==34: mv(1)
      if k==14: mv(-1)
      if k==26: mv(ip)
      if k==16: mv(-ip)
      if k==24 or k==23:
        n=gnum(v[c],wbg=True)
        rp(c)
        y=gy(c)
        draw_string(30,y,str(v[c]),(255,255,255))
        v[c]=n
        draw_string(30,y,str(n),(0,0,0))
        show_screen()
      if k==25 and ty==1:
        def sivf(v): return (int(v) if len(v.replace("-",""))>0 else 0)>=1
        n=gint(e[c],avf=sivf,wbg=True)
        rp(c)
        y=gy(c)
        draw_string(186,y,str(e[c]),(255,255,255))
        e[c]=n
        draw_string(186,y,str(n),(0,0,0))
        show_screen()
    kb=None
    while True:
      k=getkey()
      if kb!=k:
        if k==95: break
        kdwn(k)
        kb=k
    s.v=v
    if ty==1: s.e=e
    clear_screen()
    return s

class StatLst(Stat):
  v=[]
  ty=0
  def len(s):
    return len(s.v)
  def git(s,i):
    return s.v[i]

class StatTbl(Stat):
  v=[]
  e=[]
  ty=1
  def len(s):
    return sum(s.e)
  def git(s,i):
    if i<0: [][1]
    p=0
    j=0
    while p+s.e[j]<=i:
      p+=s.e[j]
      j+=1
    return s.v[j]

def gstat():
  title("Choose statistic input method")
  r=choose(["List: basic numeric input","List: bar graph input","Table: basic table input","Table: bar graph input"],0,(0,11,250,192),1)[0]
  if r>=0 and r<=1:
    e=StatLst()
    if r==0: e.getbsc()
    if r==1: e.getbrg()
  elif r>=2 and r<=3:
    e=StatTbl()
    if r-2==0: e.getbsc()
    if r-2==1: e.getbrg()
  return e

demo=False
if demo:
  st=gstat()
  print(st,st.v,st.e if st.ty==1 else None)

#StatLst().getbrg()