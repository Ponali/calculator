from gl import *
s="".join([chr(a) for a in range(33,255)])
f=[[50,12,"small"],[37,20,"medium"],[21,28,"large"]]
def show(f):
  c=f[0];h=f[1];n=f[2]
  clear_screen()
  for i in range(0,len(s),c):
    draw_string(0,int(i/c)*h,s[i:i+c],(0,0,0),n)
  show_screen()
show(f[0])