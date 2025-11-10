from gl import *
from smolfont import draw_string
from edt3v1 import edt
clear_screen()
wday=0
week=0
days=["Monday","Tuesday","Wednesday","Thursday","Friday"]

def head():
  clear_screen()
  draw_string(0,0,"School calendar - Week "+chr(65+week)+", "+days[wday],(0,0,0),"small")
  show_screen()

def tstr(n):
  return "%d:%02d"%(n//60,n%60)

def tobr(c): # YOUR TOO BRIGHT MAMMA MIA
  br=c[0]+c[1]+c[2]
  return br>172*3

def gety(t,gst,get):
  return int((t-gst)/(get-gst)*180+11)

def rend():
  gst=edt["stime"][0]
  get=edt["etime"][-1]
  ls=edt["lst"][wday]
  
  lt=edt["lunch"][wday]
  if type(lt) in [int,float]:
    lty=gety(lt,gst,get)
    lts=tstr(lt)
    rect(48,lty,384-48,1,(255,0,0))
    draw_string(48,lty+2,"Dejeuner",(192,0,0),"small")
    draw_string(48-len(lts)*8+2,lty-4,lts,(192,0,0),"small")

  for i in range(len(ls)):
    st=edt["stime"][i]
    et=edt["etime"][i]
    el=ls[i]
    if type(el)==list:
      el=el[week]
    if el==None: continue
    y1=gety(st,gst,get)
    y2=gety(et,gst,get)
    rect(48,y1,384-48,y2-y1,el.col)
    nsme=i==0 or ls[i-1]==None or el.id!=ls[i-1].id
    eleb=i>0 and edt["etime"][i-1]==st
    if nsme:
      tc=(255,255,255)
      if tobr(el.col): tc=(0,0,0)
      draw_string(48+1,y1+2,el.title,tc,"small")
      if hasattr(el,"desc"):
        draw_string(48+2,y1+12,el.desc,tc,"smol")
    sts=tstr(st)
    ets=tstr(et)
    if nsme:
      oy=1
      if eleb: oy=-5
      draw_string(48-len(sts)*8+2,y1+oy,sts,(0,0,0),"small")
    if i+1==len(edt["stime"]) or et!=edt["stime"][i+1]:
      draw_string(48-len(ets)*8+2,y2-10,ets,(0,0,0),"small")
    show_screen()
  show_screen()

def kdwn(k):
  global wday,week
  if k==25 and wday<4:
    wday+=1
    head()
  if k==23 and wday>0:
    wday-=1
    head()
  if k==14 and week<edt["weeks"]-1:
    week+=1
    head()
  if k==34 and week>0:
    week-=1
    head()
  if k==24: rend()

head()
kb=None
while True:
  k=getkey()
  if k!=kb:
    kb=k
    kdwn(k)