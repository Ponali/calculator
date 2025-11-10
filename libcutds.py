# Library for drawing a string
# while being cut off.
from gl import draw_string, rect, show_screen

def cut_string(x,y,s,c=(0,0,0),f="medium",x1=0,y1=0,x2=384,y2=192):
  draw_string(x,y,s,c,f)

rect(50,20,60,15,(0,127,255))
cut_string(51,23,"This is a test.",(0,0,0),"medium",50,20,110,35)
show_screen()
