from random import *
from gl import *
from math import *

c=[[ 0   ,-0.1 , 0   ],
   [-0.4 , 1.  ,-0.4 ],
   [ 0   ,-0.1 , 0   ]]

tau=asin(1)*4
s=8
def gsi():
  #return [[bytes([randint(0,255) for i in range(0,3)]) for j in range(0,s)] for k in range(0,s)]
  co=[(random()*2)**3*tau/2 for i in range(0,3)]
  tr=[random()*tau for i in range(0,3)]
  ns=[random()**3 for i in range(0,3)]
  return [
    [
      bytes(
        [
          int(lp((sin(x*co[c]+tr[c])*sin(y*co[c]+tr[c])+1)*127.5,randint(0,255),ns[c]))
          for c in range(0,3)
        ]
      )
      for x in range(0,8)
    ]
    for y in range(0,8)
  ]

def ac(m,i,j):
  global c
  s=0
  cs=len(c)
  for x in range(i,i+cs):
    for y in range(j,j+cs):
      if x<0 or x>=len(m[0]) or y<0 or y>=len(m):
        p=[127.5]*3
      else:
        p=m[y][x]
      for z in range(0,3):
        s+=(p[z]/255-0.5)*c[y-j][x-i]
  return s

def ts(i):
  sz=len(i)
  s=0
  for x in range(-1,sz+1):
    for y in range(-1,sz+1):
      #print(x,y)
      r=ac(i,x,y)
      s+=r
  return s

def pi(i,s):
  clear_screen()
  for x in range(0,len(i[0])):
    for y in range(0,len(i)):
      c=tuple(i[y][x])
      rect(192+(x-4)*6,20+y*6,6,6,c)
      #set_pixel(x,y,tuple(i[y][x]))
  draw_string(0,170,str(s))
  show_screen()

def lp(a,b,c):
  return (1-c)*a+c*b

def cl(a,b,c):
  d=bytes([
    int(lp(a[0],b[0],c)),
    int(lp(a[1],b[1],c)),
    int(lp(a[2],b[2],c))
  ])
  return d

def rc(c,f):
  return cl(c,[randint(0,255) for i in range(0,3)],random()*0.2*f)

def ri(i):
  f=random()
  for x in range(0,len(i[0])):
    for y in range(0,len(i)):
      r=rc(i[y][x],f*random())
      i[y][x]=r
  return i

def cpi(i):
  for d in range(2):
    i[randint(0,7)][randint(0,7)]=[randint(0,255) for i in range(3)]
  return i

def dip(i,c=(0,0,0)):
  rect(i+1,0,1,10,c)
  show_screen()

a=12
im=[gsi() for i in range(0,a)]
bs=0
while True:
  sm=[]
  for i in range(len(im)):
    s=ts(im[i])
    sm.append(s)
    r=(0,128,0) if s>bs else (255,255,255)
    dip(i,r)
    draw_string(int(i/15)*40,12+(i%15)*10,str(s-bs)[0:5],(127,127,127),"small")
    show_screen()
  bs=max(sm)
  if sm.index(bs)==0:
    a=a+1
  ci=im[sm.index(bs)]
  pi(ci,bs)
  im=[ci]+[gsi() for i in range(randint(1,int(a/2)))]
  for i in range(len(im)):
    dip(i)
  for vi in range(len(im),a,2):
    dip(vi)
    dip(vi+1)
    show_screen()
    im.append(ri([a.copy() for a in ci]))
    im.append(cpi([a.copy() for a in ci]))
