from gl import *

x=48
y=48
w=16
h=16
while True:
  clear_screen()
  rect(x,y,w,h)
  show_screen()
  while True:
    k=getkey()
    if k==14:
      h=h-1
      break
    if k==23:
      w=w-1
      break
    if k==34:
      h=h+1
      break
    if k==25:
      w=w+1
      break
    if k==62:
      y=y-1
      break
    if k==71:
      x=x-1
      break
    if k==82:
      y=y+1
      break
    if k==73:
      x=x+1
      break
    if k==24:
      dbrndc=not dbrndc
      break