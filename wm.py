from gl import *
from random import *

cur=[
  0b1111000000000000,
  0b1101110000000000,
  0b1101011100000000,
  0b0011010111000000,
  0b0011010101110000,
  0b0000110101011100,
  0b0000110101010111,
  0b0000001111111111,
  8
]
curx=0
cury=0

def shsb(d,x,y): # Show system bitmap
  w=d[-1]
  h=len(d)-1
  for i in range(h):
    l=d[i]
    for j in range(w):
      c=l>>((w-j-1)*2)&3
      if c==1:
        set_pixel(x+j,y+i,(255,255,255))
      if c==3:
        set_pixel(x+j,y+i,(0,0,0))

class SolidBG:
  def __init__(s,c):
    assert([list,tuple] in type(c),"color must be a tuple")
    s.c=c
  def rend(s,x1,y1,x2,y2):
    rect(x1,y1,x2-x1,y2-y1,s.c)
  def gbbx(s):
    return [0,0,384,192]

class Test():
  def gbbx(s):
    return [100,100,50,50]
  def rend(s,x1,y1,x2,y2):
    rect(x1,y1,x2-x1,y2-y1,[randint(0,255) for i in range(3)])
    

els=[SolidBG((0,255,255)),Test()]

def rrct(x1,y1,x2,y2): # render rect
  for i in range(0,len(els)):
    el=els[i]
    bx=el.gbbx()
    bx[0]=max(min(bx[0],x2),x1)
    bx[2]=max(min(bx[2],x2),x1)
    bx[1]=max(min(bx[1],y2),y1)
    bx[3]=max(min(bx[3],y2),y1)
    if bx[0]==bx[2] or bx[1]==bx[3]: continue
    el.rend(*bx)

for i in range(0,len(els)):
  el=els[i]
  el.rend(*el.gbbx())
show_screen()

shsb(cur,curx,cury)
show_screen()

def mvcur(x,y):
  global curx,cury
  rrct(curx,cury,curx+8,cury+8)
  curx+=x*4
  cury+=y*4
  shsb(cur,curx,cury)
  show_screen()

while True:
  k=getkey()
  if k==23: mvcur(-1, 0)
  if k==25: mvcur( 1, 0)
  if k==14: mvcur( 0,-1)
  if k==34: mvcur( 0, 1)