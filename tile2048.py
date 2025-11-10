from gl import *
from random import *

def sort(a,r):
  l=len(a)
  while None in a:
    a.remove(None)
  while len(a)<l:
    a.insert(len(a)*r,None)
  return a

def txl(t,ft):
  l=len(t)
  if ft=="large":
    return l*7
  if ft=="medium":
    return l*5
  if ft=="small":
    return int(l*3.5)

def upkc(c):
  return (c>>16,(c>>8)&255,c&255)

def tlcl(i):
  ls=[
    0xCDC1B3,
    0xEEE4DA,
    0xEEE0CA,
    0xF2B279,
    0xF69663,
    0xF67C5E,
    0xF7603B,
    0xEBD071,
    0xEECC61,
    0xEEC94F,
    0xECC53E,
    0xECC12D,
    0x3D3A31
  ]
  return upkc(ls[i])

class Grid:
  rt=0
  t=[]
  w=0
  h=0
  def init(s,w,h,e):
    s.t=[[e for i in range(w)] for j in range(h)]
    s.w=w
    s.h=h
    return s
  def gt(s,x,y):
    return s.t[y][x]
  def st(s,x,y,c):
    s.t[y][x]=c
  def gl(s,i):
    return s.t[i]
  def sl(s,i,c):
    s.t[i]=c
  def gc(s,i):
    return [e[i] for e in s.t]
  def sc(s,i,c):
    for j in range(0,len(s.t)):
      s.t[j][i]=c[j]
  def free(s):
    for e in s.t:
      for f in e:
        if f==None:
          return True
    return False
  def sr(s,c):
    if not s.free(): return
    while True:
      p=[randint(0,s.w-1),randint(0,s.h-1)]
      if s.gt(p[0],p[1])==None:
        s.st(p[0],p[1],c)
        break
  def stp(s,d,r):
    if d==0:
      gf=s.gc
      sf=s.sc
      ln=s.w
    else:
      gf=s.gl
      sf=s.sl
      ln=s.h
    for i in range(0,ln):
      e=gf(i)
      e=sort(e,r)
      for k in range(0,len(e)-1):
        if r==0:
          j=(len(e)-1)-k-1
        else:
          j=k
        #print(j)
        if e[j]!=None:
          if e[j]==e[j+1]:
            e[j]=e[j]+1
            e[j+1]=None
            p=1
      e=sort(e,r)
      sf(i,e)
  def render(s,f):
    ox=(384-42*4)//2
    oy=(192-42*4)//2
    for y in range(0,len(s.t)):
      for x in range(0,len(s.t[y])):
        if type(s.rt)==list and s.rt[y][x]==s.t[y][x]: continue
        e=s.t[y][x]
        t=f(e)
        ce=e or 0
        c=tlcl(ce)
        ft="large"
        if len(t)>=2: ft="medium"
        if len(t)>=4: ft="small"
        w=txl(t,ft)
        rect(x*42+ox,y*42+oy,36,36,c)
        fy=9
        if ft=="medium": fy=12
        if ft=="small": fy=15
        tc=(255,255,255)
        if ce<3: tc=upkc(0x776E64)
        draw_string(x*42+ox+16-w,y*42+fy+oy-2,t,tc,ft)
        #show_screen()
    s.rt=s.t.copy()
    for i in range(0,len(s.rt)):
      s.rt[i]=s.rt[i].copy()
g=Grid().init(4,4,None)
def pr():
  g.sr(randint(1,2))
def cstr(n):
  if n==None: return ""
  return str(2**n)
def rend():
  #clear_screen()
  g.render(cstr)
  show_screen()
rend()
kb=None
def kdwn(k):
  if k==34: g.stp(0,0)
  if k==14: g.stp(0,1)
  if k==25: g.stp(1,0)
  if k==23: g.stp(1,1)
  if k in [34,14,25,23]:
    for i in range(randint(0,2)):
      pr()
    rend()
while True:
  k=getkey()
  if k!=kb:
    kdwn(k)
  kb=k
