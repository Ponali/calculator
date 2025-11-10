from gl import *
from math import *
from random import *

f=2
y=192

def sfd(a,b):
  if b==0:
    return 1e+1000
  else:
    return a/b

def rc():
  return tuple([randint(0,255) for i in range(0,3)])

while True:
  f=f+1
  if f%2==0: continue
  c=rc()
  for i in range(0,384):
    n=float(i**2)/f
    #draw_string(0,0,str(n))
    #draw_string(0,20,str(sfd(1.0,n%1.0)))
    v=(n%(1.0/f))*f
    v=int(min(max(v,0),1)*y)
    rect(i,192-v,1,v,c)
    if i%8==0:
      show_screen()
  y=y-1
  if y==0: break