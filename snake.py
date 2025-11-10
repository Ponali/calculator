# Best score: 77

from random import *
from math import *
from gl import *
dlm=False
clm=False
wwm=False
bg=(255,255,255)
sc=(0,0,0)
ac=(255,0,0)
#if sum(bg)!=255*3:
#    rect(0,0,384,192,bg)
cs=8
gw=floor(384/cs)
gh=floor(192/cs)
fd=1600
def cell(x,y,c):
    rect(x*cs,y*cs,cs,cs,c)
    show_screen()
a=None
tr=[];f=2
r=0;x=2;y=2
def ap():
    global a,tr,x,y
    while a==None or a in tr or (x,y)==a:
        a=(randint(1,gw-2),randint(1,gh-2))
    #print(a,(x,y),tr)
    cell(a[0],a[1],ac)
def start():
    global tr,f,r,x,y,fd,a
    if sum(bg)==255*3:
      clear_screen()
    else:
      rect(0,0,384,192,bg)
    tr=[];f=2;r=0;x=2;y=2;fd=1600
    a=None;ap()
start()
def noop():
  return None
def dim():
  bgd=cmp(bg,(255,255,255),0.5)
  scd=cmp(sc,(255,255,255),0.5)
  acd=cmp(ac,(255,255,255),0.5)
  if bgd==(255,255,255):
    clear_screen()
  else:
    rect(0,0,384,192,bgd)
  for i in range(len(tr)):
    cell(tr[i][0],tr[i][1],scd)
  cell(a[0],a[1],acd)
def die(rs):
    if dlm:
        global tr,x,y
        tr.append((x,y))
        tr.reverse()
        p=tr.pop()
        x=p[0]
        y=p[1]
        return None
    br=sum(bg)>127*3
    cl=(0,0,0) if br else (255,255,255)
    #drect(0,0,384,192,(255,255,255) if br else (0,0,0))
    dim()
    draw_string(4,3,"YOU DIED!",cl,"large")
    draw_string(4,25,"Press OK to restart.",cl,"small")
    draw_string(4,161,rs,cl)
    draw_string(4,178,"Score: "+str(f-1),cl,"small")
    show_screen()
    while getkey()!=24: noop()
    while getkey()==24: noop()
    start()
while True:
    while len(tr)>f:
        l=tr[0]
        tr=tr[1:]
        if not l in tr:
          cell(l[0],l[1],bg)
    if r==0: x+=1
    if r==1: y+=1
    if r==2: x-=1
    if r==3: y-=1
    k=getkey()
    cell(x,y,sc)
    if k==24:
      while getkey()==24: noop()
      while getkey()!=24: noop()
      while getkey()==24: noop()
    if k==25 and r!=2: r=0
    if k==34 and r!=3: r=1
    if k==23 and r!=0: r=2
    if k==14 and r!=1: r=3
    if x<0 or y<0 or x>=gw or y>=gh:
        if wwm:
            if x<0 or x>=gw: x=gw if x<0 else -1
            if y<0 or y>=gh: y=gh if y<0 else -1
        else:
            die("You hit a wall")
    if (x,y) in tr and not clm:
        die("You hit yourself")
    if a[0]==x and a[1]==y:
        ap()
        f+=1
        fd/=1+f/500
        print(f,fd)
    tr.append((x,y))
    for i in range(0,int(fd)):
        show_screen()