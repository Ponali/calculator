from gl import *
from random import *
from smolfont import draw_string

maps=[
  ["Walkie-talkie",10,10,[
    0b0001000000,
    0b0001000000,
    0b0001000000,
    0b0011111100,
    0b0010000100,
    0b0011111100,
    0b0010111100,
    0b0010100100,
    0b0010100100,
    0b0011111100
  ]],
  ["Hashtag",5,5,[
    0b01010,
    0b11111,
    0b01010,
    0b11111,
    0b01010
  ]]
]

midx=randint(0,len(maps)-1)
mapd=maps[midx][3]
w=maps[midx][1];h=maps[midx][2]

celd=[]
for i in range(w*h): celd.append(0)

cs=15
cx=0
cy=0

def mapb(x,y):
  return mapd[y]>>(w-x-1)&1

def grps(x,y):
  return [
    (x-w/2)*(cs+1)+192,
    (y-h/2)*(cs+1)+102
  ]

def rblk(x,y):
  rpos=grps(x,y)
  rx=rpos[0]
  ry=rpos[1]
  d=celd[x+y*w]
  bc=(0,255,255)
  mc=(0,180,255)
  dc=(0,100,255)
  if x==cx and y==cy:
    mc=(40,220,255)
  if d==2:
    bc=(0,60,200)
    mc=(0,20,80)
    dc=(0,0,0)
    if x==cx and y==cy:
      mc=(0,30,120)
  rect(rx,ry,1,cs-1,bc)
  rect(rx+1,ry,cs-1,1,bc)
  rect(rx+1,ry+1,cs-2,cs-2,mc)
  rect(rx+cs-1,ry,1,cs,dc)
  rect(rx,ry+cs-1,cs-1,1,dc)
  if d==1:
    for i in range(5):
      rect(rx+i*2+2,ry+i*2+2,2,2,(0,40,120))
      rect(rx+i*2+2,ry+(4-i)*2+2,2,2,(0,40,120))

def gprc(l):
  o=[0]
  for i in range(len(l)):
    if l[i]==1:
      o[len(o)-1]+=1
    else:
      o.append(0)
  o2=[]
  for i in range(len(o)):
    if o[i]>0: o2.append(o[i])
  return o2

def rhpr(y):
  l=[]
  for i in range(w):
    l.append(mapb(i,y))
  p=gprc(l)
  
  rpos=grps(-1,y)
  rx=rpos[0]
  ry=rpos[1]
  for i in range(len(p)):
    if p[i]>=10:
      draw_string(int(rx+(i-len(p)+1)*12-3),int(ry+2),str(p[i]),(0,0,0),"small")
    else:
      draw_string(int(rx+(i-len(p)+1)*12),int(ry),str(p[i]),(0,0,0),"medium")

def rvpr(x):
  l=[]
  for i in range(h):
    l.append(mapb(x,i))
  p=gprc(l)
  
  rpos=grps(x,-1)
  rx=rpos[0]
  ry=rpos[1]+6
  fh=10
  ft="small"
  if len(p)>2:
    fh=7
    ft="smol"
    rx=rx+5
    ry=ry+3
  else:
    rx=rx+2
  for i in range(len(p)):
    draw_string(int(rx),int(ry+(i-len(p)+1)*fh),str(p[i]),(0,0,0),ft)

for x in range(w):
  rvpr(x)
for y in range(h):
  for x in range(w):
    rblk(x,y)
  rhpr(y)
  show_screen()

def move(vx,vy):
  global cx,cy
  ox=cx
  oy=cy
  cx=min(max(ox+vx,0),w-1)
  cy=min(max(oy+vy,0),h-1)
  if cx==ox and cy==oy: return
  rblk(ox,oy)
  rblk(cx,cy)
  show_screen()

def blkp():
  ci=cx+cy*w
  if mapb(cx,cy)==1:
    celd[ci]=2
  else:
    celd[ci]=1
  rblk(cx,cy)
  show_screen()

def kdwn(k):
  if k==14: move(0,-1)
  if k==34: move(0,1)
  if k==23: move(-1,0)
  if k==25: move(1,0)
  if k==24: blkp()

kb=None
while True:
  k=getkey()
  if k!=kb:
    kb=k
    kdwn(k)