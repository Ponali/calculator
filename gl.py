from casioplot import *
from sort import *
from random import *
from math import floor, ceil
dbrndc=False#True
def px(x,y,c=(0,0,0)):
  set_pixel(x,y,c)
  #draw_string(x,y,chr((x//64+y//64*86)%90+36),c,"small")
  #for i in range(25): show_screen()
def mkch(ch,vx,vy,w,h,fnt="medium"):
  def nf(x,y,c):
    if x<vx or y<vy:
      for j in range(max(y,0),max(y+h,0)):
        for i in range(max(x,0),max(x+w,0)):
          px(i,j,c)
      return
    draw_string(x-vx,y-vy,ch,c,fnt)
  return nf
sbrs=[
  [1,1,px],
  [2,2,mkch(".",1,7,2,2,"small")],
  [3,3,mkch(".",5,11,3,3)],
  [7,1,mkch("_",1,8,7,1,"small")],
  [9,2,mkch("_",1,12,9,2)],
  [2,16,mkch("|",2,1,2,16)],
  [1,10,mkch("|",2,0,1,10,"small")],
  [16,2,mkch("_",1,18,16,2,"large")]
]
for i in range(0,len(sbrs)):
  sbrs[i].append(sbrs[i][0]*sbrs[i][1])
def sbrc(x,y,w,h,c): #find largest sub-rect, apply & return resolution
  def sf(a):
    return -a[3]
  poss=[]
  for i in range(0,len(sbrs)):
    if sbrs[i][0]<=w and sbrs[i][1]<=h:
      poss.append(sbrs[i])
  poss=sort(poss,sf)
  func=poss[0][2]
  #func(x,y,[randint(0,255) for z in range(0,3)])
  #for z in range(25): show_screen()
  #print(poss)
  return (poss[0][0],poss[0][1],func)
def rect(x,y,w,h,c=(0,0,0)):
    # TODO: Find a better way of doing this, most likely with draw_string
    #for j in range(int(y),int(y+h)):
    #    for i in range(int(x),int(x+w)):
    #        px(i,j,c)
    w=int(x+w)-int(x)
    h=int(y+h)-int(y)
    x=int(x)
    y=int(y)
    if w<0:
      w=-w
      x=x-w
    if h<0:
      h=-h
      y=y-h
    if w==0 or h==0 or x<=-w or y<=-h or x>=384 or y>=192: return
    sdat=sbrc(x,y,w,h,c)
    xrep=ceil(w/sdat[0])
    yrep=ceil(h/sdat[1])
    mx=x+w-sdat[0]
    my=y+h-sdat[1]
    for j in range(yrep):
      for i in range(xrep):
        if dbrndc:
          c=[randint(0,255) for z in range(3)]
        sdat[2](min(x+i*sdat[0],mx),min(y+j*sdat[1],my),c)
        #if w*h<65536:
        #  for z in range(0,500): show_screen()
    #rect(x+sres[0],y,w-sres[0],sres[1],c)
    #rect(x+xrep*sdat[0],y,w-xrep*sdat[0]-1,sdat[1]-1,c)
    #rect(x,y+sdat[1],w-1,h-sdat[1]-1,c)
        
def rcot(x,y,w,h,c=(0,0,0)):
    for i in range(int(x),int(x+w)):
        px(i,int(y)    ,c)
        px(i,int(y+h-1),c)
    for j in range(int(y)+1,int(y+h)-1):
        px(int(x)    ,j,c)
        px(int(x+w-1),j,c)
def move(o,n,c=(255,255,255)):
    if o[0:4]==n[0:4]: return
    m=min(abs(n[0]-o[0]),n[2])
    x=o[0];w=o[2]-m
    if n[0]>o[0]:
        rect(o[0],o[1],m,o[3],c)
        rect(max(o[0]+o[2],n[0]),n[1],m,n[3],n[4])
        x=n[0]
    elif n[0]<o[0]:
        rect(max(n[0]+o[2],o[0]),o[1],m,o[3],c)
        rect(n[0],n[1],m,n[3],n[4])
    m=min(abs(n[1]-o[1]),n[3])
    if n[1]>o[1]:
        rect(x,o[1],w,m,c)
        rect(x,max(o[1]+o[3],n[1]),w,m,n[4])
    elif n[1]<o[1]:
        rect(x,max(n[1]+o[3],o[1]),w,m,c)
        rect(x,n[1],w,m,n[4])
def mmp(a,b,c): return int(a*(1-c)+b*c)
def cmp(a,b,c): return (mmp(a[0],b[0],c),mmp(a[1],b[1],c),mmp(a[2],b[2],c))
def trect(x,y,w,h,c,o):
    for j in range(y,y+h):
        for i in range(x,x+w): px(i,j,cmp(get_pixel(i,j),c,o))
def drect(x,y,w,h,c):
    for j in range(y,y+h):
        for i in range(x+j%2,x+w,2): px(i,j,c)