from random import *
from gl import *

rows=4
cols=4

gx=int((384-32*cols)/2)
gy=int((192-32*rows)/2)

cs=cols*rows
c=[None for i in range(cs)]
for i in range(1,cs):
  p=None
  while p==None or c[p]!=None:
    p=randint(0,cs-1)
  c[p]=i
print(c)

e=c.index(None)
e=[e%cols,e//cols]

def dnc(n,x,y,c=(0,0,0)):
  n=str(n)
  l=len(n)*10
  for i in range(len(n)):
    draw_string(int(x+(i-len(n)/2)*10),int(y),n[i],c)

for i in range(0,1+cols):
  rect(i*32+gx,gy,1,32*rows)
for i in range(0,1+rows):
  rect(gx,i*32+gy,32*cols,1)

def rit(i,cl=(0,0,0)):
  #print(i,len(c))
  if c[i]!=None:
    dnc(c[i],gx+(i%cols)*32+16,gy+int(i/cols)*32+10,cl)

for i in range(0,cs): rit(i)

def kdwn(k):
  def upd(xv,yv):
    oi=e[0]+e[1]*cols
    ni=(e[0]+xv)+(e[1]+yv)*cols
    rit(ni,(255,255,255))
    c[oi]=c[ni]
    c[ni]=None
    rit(oi)
    e[0]+=xv
    e[1]+=yv
    show_screen()
  if k==23 and e[0]>0:      upd(-1,0)
  if k==25 and e[0]<cols-1: upd( 1,0)
  if k==14 and e[1]>0:      upd(0,-1)
  if k==34 and e[1]<rows-1: upd(0, 1)

show_screen()
kb=None
while True:
  k=getkey()
  if k!=kb:
    kdwn(k)
    kb=k

show_screen()