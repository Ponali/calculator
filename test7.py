from math import *
from random import *
from gl import *

def lptl(a,i):
  return a[i:]+a[:i]

for y in range(0,192,4):
  for x in range(0,384,4):
    rect(x,y,4,4,lptl([x,y,randint(0,255)],int((x+y)/96)%3))
    if x%8==0: show_screen()

def bist():
  for k in range(0,8):
    x=randint(0,384-8*12)
    v=randint(0,255)
    for i in range(0,192):
      for j in range(0,8):
        if ((i^v)>>j)&1==1: rect(j*12+x,i,int(12*((i/192-0.5)*sin(v*77.7)+0.5)),1,(x^v,v,(i+v)&255))
      if i%4: show_screen()

def txbn():
  sl=["Characters and characters on the screen show up, like if they were bouncing weirdly. Would this be mimicking an Amiga demo, by any chance?",
  "When anything appears on-screen, is it always interesting, or always boring? What makes stuff art different from a children's nonsensical drawing?",
  "The calculator-generated imagery takes an excessive use of repetition of pixels, or rather, sequences of pixels, in a 2-dimensional manner. This makes calculator generated glitchart pretty much possible."]
  for s in sl:
    x=randint(0,384-16)
    y=randint(0,192-16)
    vx=randint(0,1)*2-1
    vy=6.0
    i=0
    for c in s:
      x+=vx*12
      y+=vy
      if x<0:      vx= 1
      if x>384-16: vx=-1
      if y<0:      vy= random()*9+6
      if y>192-16: vy=-10.0
      vy-=0.4
      cl=(int(x*4)&255,int(y*4)&255,(i*4)&255)
      draw_string(x+1,int((192-16)-y)+1,c,(255-cl[0],255-cl[1],255-cl[2]))
      draw_string(x,int((192-16)-y),c,cl)
      for Z in range(200): show_screen()
      i+=1

def gsr(x,y,w,h):
  return [[get_pixel(i,j) for i in range(int(x),int(x+w))] for j in range(int(y),int(y+h))]

def psr(x,y,d):
  for j in range(len(d)):
    for i in range(len(d[j])):
      if d[j][i]!=None: set_pixel(x+i,y+j,d[j][i])

def melt():
  for i in range(120):
    x=randint(0,384)
    psr(x,randint(0,4),gsr(x,randint(0,4),4,192-4))
    show_screen()

def mvbk():
  c=[]
  for i in range(8): c.append([randint(0,384-16),randint(0,192-16),randint(0,1)*2-1,randint(0,1)*2-1])
  for i in range(128):
    for j in range(len(c)):
      e=c[j]
      n=[e[0]+e[2]*2,e[1]+e[3]*2]
      n[0]=min(max(n[0],0),384-17)
      n[1]=min(max(n[1],0),384-17)
      if n[0]<=0:      e[2]= 1
      if n[0]>=384-17: e[2]=-1
      if n[1]<=0:      e[3]= 1
      if n[1]>=192-17: e[3]=-1
      if (j+i//16)%(len(c)*2)>0:
        psr(e[0],e[1],gsr(n[0],n[1],16,16))
      else:
        psr(n[0],n[1],gsr(e[0],e[1],16,16))
      e[0]=n[0]
      e[1]=n[1]
      show_screen()

def bswp():
  bs=choice([8,12,16,24])
  for i in range(0,768//bs):
    p1=(randint(0,384//bs)*bs,randint(0,192//bs)*bs)
    p2=(randint(0,384//bs)*bs,randint(0,192//bs)*bs)
    d1=gsr(p1[0],p1[1],bs,bs)
    d2=gsr(p2[0],p2[1],bs,bs)
    psr(p1[0],p1[1],d2)
    psr(p2[0],p2[1],d1)
    show_screen()

def smbk():
  def abpw(v,f):
    if v==0: return v
    return (abs(v)**f)*(v/abs(v))
  def lerp(a,b,c):
    return a*(1-c)+b*c
  def clrp(a,b,c):
    return (
      lerp(a[0],b[0],c),
      lerp(a[1],b[1],c),
      lerp(a[2],b[2],c)
    )
  def intc(c):
    return [int(v) for v in c]
  for y in range(192):
    c=get_pixel(0,y)
    for x in range(1,384):
      s=abpw(sin(x/48+y/180)*cos(y/42-x/180),0.4)*0.8+0.8
      n=get_pixel(x,y)
      c=clrp(c,n,s)
      set_pixel(x,y,intc(c))
      if x%48: show_screen()
  show_screen()

while True:
  bist()
  txbn()
  melt()
  mvbk()
  if randint(0,3)==0:
    smbk()
  else:
    bswp()