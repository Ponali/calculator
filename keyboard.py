from math import *
from gl import *
class State:
  sh=False
  al=0
  def shb(s):
    s.sh=not s.sh
    if s.al: s.sh=True
    s.al=0
  def alb(s):
    global alst
    s.al+=1
    if s.al==len(alst):
      s.al=0
      s.sh=False
  def otk(s):
    if not s.sh: s.al=0
def onwd(w):
  print("word: "+w)
def onch(c):
  print("char: "+str(c))
st=State()
words=[]
alst=[0,1,2]
dgae=True
pwak=25
dim=False
tick=0
rh=20
stps=[0,192-rh]
bg=(0,0,0)
fg=(255,255,255)
prfg=(120,120,120)
def init(ws):
    global words
    words=ws
def rstat():
  global alst
  x=stps[0]+1
  y=stps[1]
  rect(stps[0],y,12,rh,bg)
  sc=fg if st.al==0 else cmp(fg,bg,0.6)
  if st.sh: draw_string(x,y,"$",sc)
  draw_string(x,y," aA"[alst[st.al]],fg)
  show_screen()
def render():
  global tw
  y=192-rh
  if not dim:
    rect(12,y,384-12,rh,bg)
    draw_string(12,y,pred(tw),prfg)
    draw_string(12,y,tw,fg)
  rstat()
kbef=None
alk=[41,42,43,44,45,46,51,52,53,54,55,56,61,62,63,71,72,73,74,75,81,82,83,84,85,91,92,93]
als="".join([chr(a) for a in range(97,123)])+" \""
nss="x/ ^2e    ,sct()    789       456*/     123+-     0.*      "
tw=""
def update():
    global tick,kbef

    kc=getkey()
    if kc!=kbef and kc!=None and tick!=0:
        kdown(kc)
    kbef=kc
    if tick%0xffff==0: render()
    tick+=1
def filt(arr,f):
  o=[]
  for v in arr:
    if f(v): o.append(v)
  return o
def mapa(a,f):
  for i in range(0,len(a)): a[i]=f(a[i])
  return a
def pred(tw):
  if tw=="":
    return tw
  def ff(v):
    return v.startswith(tw) and len(v)>len(tw)
  def mf(v):
    return len(v)
  a=filt(words,ff)
  if len(a)==0:
    return tw
  m=mapa(a.copy(),mf)
  return a[m.index(min(m))]
def ch(c):
  if dim: return onwd(c)
  global tw
  draw_string(12,192-rh,pred(tw),bg)
  tw+=c
  draw_string(12,192-rh,pred(tw),prfg)
  draw_string(12,192-rh,tw,fg)
  show_screen()
def ct():
  global tw
  draw_string(12,192-rh,pred(tw),bg)
  tw=""
  show_screen()
def bs():
  global tw
  draw_string(12,192-rh,pred(tw),bg)
  tw=tw[:-1]
  draw_string(12,192-rh,pred(tw),prfg)
  draw_string(12,192-rh,tw,fg)
  show_screen()
def kdown(k):
    ack=[64,95,pwak]
    global alk,als,tw,alst
    al=alst[st.al]
    if k==31:
      st.shb()
      return rstat()
    if k==32:
      st.alb()
      return rstat()
    if al==0:
      if k>=41 and not k in ack:
        c=nss[k-41]
        if dim: return onwd(c)
        if c.isdigit() and dgae:
          return onwd(c)
        if c==" ": return
        return ch(c)
    elif k in alk:
      c=als[alk.index(k)]
      if al==2: c=c.upper()
      st.otk()
      rstat()
      return ch(c)
    if len(tw)>0:
      if k==64:
        return bs()
      if k==95:
        onwd(tw)
        return ct()
      if k==pwak:
        tw=pred(tw)
        return ch("")
      if k==24:
        onwd(pred(tw))
        return ct()
    onch(k)