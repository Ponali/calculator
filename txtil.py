# Text-like input library
from gl import *
from random import *
import keyboard as kb
kb.dim=True
kb.dgae=True
pui=None

def pup(w,h,wbg):
  global pui
  w=int(w)
  h=int(h)
  x=int((384-w)/2)
  y=int((192-h)/2)
  #print(x,y,w,h)
  if wbg:
    pui=[x,y,w,h]
  else:
    pui=[x,y,[[bytes(get_pixel(i,j)) for i in range(x,x+w+2)] for j in range(y,y+h+2)]]
  rcot(x,y,w,h,(0,0,0))
  if not wbg: rect(x+1,y+1,w-2,h-2,(255,255,255))
  trect(x+w  ,y    ,1  ,h+1,(0,0,0),2/3)
  trect(x    ,y+h  ,w  ,1  ,(0,0,0),2/3)
  trect(x+w+1,y    ,1  ,h+1,(0,0,0),1/3)
  trect(x    ,y+h+1,w+1,1  ,(0,0,0),1/3)
  show_screen()
  return x,y

def rpup():
  global pui
  if pui==None: return
  x=pui[0]
  y=pui[1]
  if len(pui)==3:
    a=pui[2]
    for j in range(len(a)):
      for i in range(len(a[j])):
        set_pixel(x+i,y+j,tuple(a[j][i]))
  else:
    w=pui[2]
    h=pui[3]
    rect(x,y,w+2,h+2,(255,255,255))
  pui=None
  show_screen()

def exp():
  while True:
    clear_screen()
    for i in range(0,24):
      draw_string(0,i*10,"".join([chr(randint(32,127)) for i in range(0,50)]),[randint(0,200) for i in range(0,3)])
    show_screen()
    for i in range(0,2):
      x,y=pup(100,40,False)
      draw_string(x+2,y+2,"Example")
      #for i in range(0,1000): show_screen()
      #draw_string(150,80,"E",(255,255,255))
      show_screen()
      rpup()

def gtxg(l=16,v="",s="",wbg=False):
  m=l<=8
  w=l*12+4+12
  x,y=pup(w,21 if m else 31,wbg)
  kb.stps=[x+w-13,y+1]
  if not m: draw_string(x+1,y+2,s,(102,102,102),"small")
  ty=y+2 if m else y+12
  rect(x+2,ty,1,17)
  draw_string(x+3,ty,v)
  show_screen()
  rkb=True
  def ona(w):
    v=(v+w)[:l]
    draw_string(x+3,ty,v)
    show_screen()
  def onc(c):
    #global rkb
    #print("ch "+str(c))
    print(rkb)
    if c==64:
      draw_string(x+3,ty,v,(255,255,255))
      v=v[:-1]
      draw_string(x+3,ty,v)
      show_screen()
    if c==95 or c==24:
      rkb=False
  kb.onwd=ona
  kb.onch=onc
  while rkb:
    kb.update()
  rpup()
  return v
def gtxt(l=16,v="",wbg=False):
  return gtxg(l,v,"Insert text...",wbg)
#print(gtxt(10,"default"))
def gscg(l=16,v="",ca="",s="",vf=None,wbg=False):
  m=l<=8 or s==""
  x,y=pup(l*12+4,21 if m else 31,wbg)
  if not m: draw_string(x+1,y+2,s,(102,102,102),"small")
  ty=y+2 if m else y+12
  def rv():
    c=(0,0,0)
    if vf and not vf(v): c=(255,0,0)
    draw_string(x+1,ty,v,c)
    show_screen()
  rv()
  def bs():
    draw_string(x+1,ty,v,(255,255,255))
    v=v[:-1]
    rv()
  def ch(c):
    if len(ca)==0 or c in ca:
      v=(v+c)[:l]
      rv()
  def ir(v,mn,mx):
    return v>=mn and v<=mx
  def kdwn(k):
    if k==64: bs()
    if ir(k//10,6,8) and ir(k%10,1,3):
      n=(2-(k//10-6))*3+k%10
      ch(str(n))
    if k==91: ch("0")
    if k==92: ch(".")
    if k==85: ch("-")
  kb=None
  while True:
    while True:
      k=getkey()
      if kb!=k:
        if k==95 or k==24: break
        if k!=None: kdwn(k)
        kb=k
    if vf==None or vf(v):
      rpup()
      return v
#print(gscg(16,"111","",""))
def gnum(d=None,l=12,h="Insert a number...",wbg=False):
  def vf(v):
    try: float(v)
    except: return False
    return len(v)!=0
  s=gscg(l,"" if d==None else str(d),"-0123456789.",h,vf,wbg)
  if "." in s: return float(s)
  return int(s)
#print(gnum())
def gflt(d=None,l=12,h="Insert a float...",wbg=False):
  def vf(v):
    try: float(v)
    except: return False
    return len(v)!=0
  s=gscg(l,"" if d==None else str(d),"-0123456789.",h,vf,wbg)
  return float(s)
#print(gflt())
def gint(d=None,l=12,h="Insert an integer...",avf=None,wbg=False):
  def vf(v):
    try: int(v)
    except: return False
    return len(v)!=0 and not "." in v and (avf(v) if avf else True)
  s=gscg(l,"" if d==None else str(int(d)),"-0123456789",h,vf,wbg)
  return int(s)
#print(gint())

#print(exp())