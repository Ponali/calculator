# font inspect
from gl import *
from bigprint import bigprint

shps=False

def hzct(i,ch):
  return sum([1-(get_pixel(i,j)[0]//255) for j in range(ch)])>0
def vtct(i,x1,x2):
  return sum([1-(get_pixel(j,i)[0]//255) for j in range(x1,x2)])>0
def inch(cw,ch):
  x1=0
  x2=0
  y1=0
  y2=0
  for i in range(cw):
    p=hzct(i,ch)
    if p:
      x1=i
      break
  bx1=0
  bt=False
  for i in range(cw-1,-1,-1):
    if not hzct(i,ch):
      bx1=i
      if bt: break
    else:
      bt=True
  for i in range(i-1,-1,-1): # from 15 to 0
    p=hzct(i,ch)
    if p:
      x2=i
      break
  for i in range(ch):
    p=vtct(i,x1,x2)
    if p:
      y1=i
      break
  for i in range(ch-1,-1,-1):
    p=vtct(i,x1,x2)
    if p:
      y2=i
      break
  return [x1,y1,x2,y2,bx1]

def inspect(cw,ch,fnt):
  chs={}
  for i in range(32,127):
    clear_screen()
    draw_string(0,0,chr(i)+"|",(0,0,0),fnt)
    d=inch(cw,ch)
    chs[chr(i)]=d
    if shps:
      rect(d[0],0,1,ch)
      rect(d[2],0,1,ch)
      rect(0,d[1],cw,1)
      rect(0,d[3],cw,1)
      show_screen()
  return chs

if shps:
  bigprint(inspect(20,24,"medium"))