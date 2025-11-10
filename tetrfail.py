from random import *
from gl import *

tdat=[[
  [0b0100,
   0b0100,
   0b0100,
   0b0100],
  [0b0000,
   0b1111,
   0b0000,
   0b0000],
  [0b0010,
   0b0010,
   0b0010,
   0b0010],
  [0b0000,
   0b0000,
   0b1111,
   0b0000]
],[
  [0b0000,
   0b0110,
   0b0110,
   0b0000],
  [0b0000,
   0b0110,
   0b0110,
   0b0000],
  [0b0000,
   0b0110,
   0b0110,
   0b0000],
  [0b0000,
   0b0110,
   0b0110,
   0b0000]
],[
  [0b0000,
   0b1110,
   0b0100,
   0b0000],
  [0b0100,
   0b0110,
   0b0100,
   0b0000],
  [0b0100,
   0b1110,
   0b0000,
   0b0000],
  [0b0100,
   0b1100,
   0b0100,
   0b0000]
],[
  [0b1000,
   0b1000,
   0b1100,
   0b0000],
  [0b1110,
   0b1000,
   0b0000,
   0b0000],
  [0b0110,
   0b0010,
   0b0010,
   0b0000],
  [0b0000,
   0b0010,
   0b1110,
   0b0000]
],[
  [0b0010,
   0b0010,
   0b0110,
   0b0000],
  [0b0000,
   0b1000,
   0b1110,
   0b0000],
  [0b1100,
   0b1000,
   0b1000,
   0b0000],
  [0b1110,
   0b0010,
   0b0000,
   0b0000]
],[
  [0b0110,
   0b1100,
   0b0000,
   0b0000],
  [0b1000,
   0b1100,
   0b0100,
   0b0000],
  [0b0000,
   0b0110,
   0b1100,
   0b0000],
  [0b1000,
   0b1100,
   0b0100,
   0b0000]
],[
  [0b1100,
   0b0110,
   0b0000,
   0b0000],
  [0b0100,
   0b1100,
   0b1000,
   0b0000],
  [0b0000,
   0b1100,
   0b0110,
   0b0000],
  [0b0100,
   0b1100,
   0b1000,
   0b0000]
]]

class Grid:
  def __init__(s):
    s.a=[[0 for j in range(10)] for i in range(20)]
    s.ra=[[0 for j in range(10)] for i in range(20)]
    s.sptt()
  def sptt(s):
    s.tt=randint(0,6)
    s.tr=0 # rotation
    s.tx=0 # TODO: make it go to the center of the screen
    s.ty=0
  def tmov(s,vx,vy):
    s.tx=max(min(s.tx+vx,10),0)
    s.ty=max(min(s.ty+vy,20),0)
  def trot(s):
    s.tr=(s.tr+1)%4
  def gtil(s,x,y):
    dx=x-s.tx
    dy=y-s.ty
    if dx>=0 and dx<4 and dy>=0 and dy<4:
      if tdat[s.tt][s.tr][dy]>>(3-dx)&1==1:
        return s.tt+2
    return s.a[y][x]
  def stil(s,x,y,v):
    s.a[y][x]=v
  def rtil(s,x,y):
    t=s.gtil(x,y)
    sx=x*8
    sy=y*8
    if t>=2:
      c=(0,0,0) # TODO: add color
      rect(sx,sy,7,7,c)
    elif t==1:
      rect(sx,sy,7,7,(128,128,128))
    elif t==0:
      rect(sx,sy,8,8,(255,255,255))
  def rend(s):
    for i in range(20):
      for j in range(10):
        t=s.gtil(j,i)
        if s.ra[i][j]!=t:
          s.ra[i][j]=t
          s.rtil(j,i)
      show_screen()

g=Grid()

def hk(k):
  if k==23: g.tmov(-1, 0)
  if k==25: g.tmov( 1, 0)
  if k==14: g.tmov( 0,-1)
  if k==34: g.tmov( 0, 1)

def kdwn(k):
  if k==24: g.trot()

kb=None
while True:
  g.rend()
  k=None
  for i in range(200):
    show_screen()
    pk=getkey()
    if pk!=None:
      k=pk
  hk(k)
  if kb!=k:
    kdwn(k)
  kb=k
