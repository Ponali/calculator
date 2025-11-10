from matplotlib.pyplot import *
from gl import *
clear_screen()
g=[[],[],[]]
for i in range(0,255):
  set_pixel(0,0,(i,i,i))
  o=get_pixel(0,0)
  for j in range(0,3): g[j].append(o[j])
  #set_pixel(i,o[0]%192,(0,0,0))
for i in range(len(g)):
  print("Plot "+str(i))
  plot(g[i])
show()