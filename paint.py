from random import *
from gl import *
b=2
ba=3
im=False
x=0
y=0
d=False
kb=None
#c=b'\xff'*(384*192*3)
c=[b'\xff'*3]*(384*192)
def ocs(px,py):
  global x,y
  px-=x
  py-=y
  return (abs(px)<4 and py==0) or (abs(py)<4 and px==0)
def dcs():
  global x,y
  for i in range(0,7):
    set_pixel(x+i-3,y)
    set_pixel(x,y+i-3)
def scp(x,y,p=(0,0,0)):
  if x<0 or y<0 or x>=384 or y>=192: return
  global c
  #i=(x+y*384)*3
  #c=c[0:i]+bytes(p)+c[i+3:]
  i=x+y*384
  c[i]=bytes(p)
  if not ocs(x,y):
    set_pixel(x,y,p)
def gcp(x,y):
  global c
  #i=(x+y*384)*3
  #return tuple(c[i:i+3])
  i=x+y*384
  if x<0 or y<0 or x>=384 or y>=192:
    return (255,255,255)
  return tuple(c[i])
def dcr(x,y,w,h):
  for j in range(max(y,0),min(y+h,192)):
    for i in range(max(x,0),min(x+w,384)):
      set_pixel(i,j,gcp(i,j))
def ccs():
  global x,y
  dcr(x-3,y,7,1)
  dcr(x,y-3,1,7)
def ucp(xv,yv):
  global x,y
  ccs()
  x+=xv
  y+=yv
  dcs()
def brush(x,y):
  global b
  if b==0: scp(x+randint(-4,4),y+randint(-4,4))
  if b==1:
    for i in range(x-4,x+4):
      for j in range(y-4,y+4):
        if (i+j)%2: scp(i,j)
  if b==2: scp(x,y)
  if b==3: cir(x,y,2)
def bimg(b,x,y):
  for i in range(x,x+8):
    for j in range(y,y+8):
      o=False
      if b==0: o=choice([True,False])
      if b==1: o=(i+j)%2
      if b==2: o=i==3 and j==3
      if o: set_pixel(i,j)
def uim():
  global im,ba
  im=not im
  rp=(0,192-12,ba*10,12)
  if im:
    rect(rp[0],rp[1],rp[2],rp[3],(255,255,255))
    for i in range(0,ba):
      bimg(i,1+i*10,192-11)
    rect(b*10,192-2,10,1,(0,0,0))
  else:
    dcr(rp[0],rp[1],rp[2],rp[3])
def ubi(i):
  global b
  rect(b*10,192-2,10,1,(255,255,255))
  b=min(max(b+i,0),ba-1)
  rect(b*10,192-2,10,1,(0,0,0))
def kdwn(k):
  global d,im
  if k==35: uim()
  if im:
    if k==25: ubi(1)
    if k==23: ubi(-1)
    if k==24: uim()
  else:
    if k==24: d=not d
while True:
  k=getkey()
  if im==0:
    if k==25: ucp(1,0)
    if k==23: ucp(-1,0)
    if k==34: ucp(0,1)
    if k==14: ucp(0,-1)
    if d: brush(x,y)
  if k!=kb: kdwn(k)
  for i in range(0,50):
    show_screen()
  kb=k