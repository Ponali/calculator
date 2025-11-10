from math import *
from matplotlib.pyplot import *
a=0
def ln(x1,y1,x2,y2):
  arrow(x1+.25,y1+.25,x2+.25,y2+.25)
while True:
  ln(sin(a),cos(a),-sin(a),-cos(a))
  show()
  a+=0.4