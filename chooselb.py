# Input library for choosing
from gl import *

fh=[10,18,24]

def choose(c,sl=0,a=(0,0,384,192),f=2):
  def rel(i):
    ey=a[1]+i*fh[f]
    fg=(0,0,0)
    if i==sl:
      fg=(255,255,255)
      rect(a[0],ey,a[2]-a[0],fh[f],(0,0,0))
    draw_string(a[0],ey,c[i],fg,["small","medium","large"][f])
  def upd(d):
    sb=sl
    sl=min(max(sl-d,0),len(c)-1)
    if sl==sb: return
    rect(a[0],a[1]+sb*fh[f],a[2]-a[0],fh[f],(255,255,255))
    rel(sb)
    rel(sl)
    show_screen()
  for i in range(0,len(c)):
    c[i]=str(c[i])
  h=a[3]-a[1]
  while fh[f]*len(c)>h and f>0: f-=1
  for i in range(0,len(c)):
    rel(i)
    #ey=i*fh[f]
    #fg=(0,0,0)
    #if i==0:
    #  fg=(255,255,255)
    #  rect(a[0],ey,a[2]-a[0],fh[f],(0,0,0))
    #draw_string(a[0],a[1]+ey,c[i],fg,["small","medium","large"][f])
  show_screen()
  kb=None
  while True:
    k=getkey()
    if kb!=k:
      if k==24 or k==95: break
      if k==14: upd( 1)
      if k==34: upd(-1)
      kb=k
  clear_screen()
  return sl,c[sl]

#print(choose(["opt "+chr(97+i) for i in range(3)],1,(10,10,374,182)))
