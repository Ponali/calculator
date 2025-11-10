from gl import *
from stalsinl import *
from txtil import gtxg
s=gstat()
#s=StatTbl()
#s.v=[1,2,3]
#s.e=[2,1,2]
l=s.len()
p=l%2==0
r=[]
rp=[]
if p:
  ps=[[0,l//2],[l//2,l]]
else:
  ps=[[0,l//2],[l//2,l//2+1],[l//2+1,l]]
def cpr(f,t):
  for i in range(f,t):
    r.append(s.git(i))
for pt in ps:
  rl=len(r)
  if pt[1]-pt[0]<=4:
    cpr(pt[0],pt[1])
  else:
    cpr(pt[0],pt[0]+2)
    r.append("...")
    cpr(pt[1]-2,pt[1])
  rp.append([rl,len(r)])

ojn=gtxg(16,"valeurs","Nom de l'objet?",wbg=True)
unt=gtxg(10,"","Unite de l'objet?",wbg=True)

clear_screen()
fh=12
for i in range(len(r)):
  draw_string(0,i*fh,str(r[i]),(0,0,0),"small")
rs=4
rx=12
for i in range(len(r)):
  if r[i]!="...":
    rx=max(rx,len(str(r[i]))*8)
rx+=10
for i in range(len(rp)):
  rc=rp[i]
  if p or i!=1:
    c=(0,127,0)
    sy=rc[0]*fh
    ey=rc[1]*fh
    if p:
      sy+=i*8
      ey-=(1-i)*8
    rect(rx,sy,rs,ey-sy,c)
    rect(rx-rs,sy,rs,rs,c)
    rect(rx-rs,ey-rs,rs,rs,c)
    draw_string(rx+rs+2,(sy+ey-8)//2,str(l//2)+" valeurs",c,"small")
my=(len(r)*fh-rs)//2
rect(max(20,rx-8),my,30,rs,(0,0,192))
fm=0
if p:
  fm=(s.git(l//2-1)+s.git(l//2))/2
  draw_string(max(20,rx+8)+20,my-2,"M=("+str(s.git(l//2-1))+"+"+str(s.git(l//2))+")/2="+str(fm),(0,0,0),"small")
else:
  fm=s.git(l//2)
  draw_string(max(20,rx-8)+35,my-6,"Mediane")
show_screen()

def fstr(n):
  s=str(n)
  if s.endswith(".0"):
    return s[:-2]
  return s

rect(0,140,384,1,(192,192,192))
draw_string(0,142,"Au moins 50% des "+ojn+" sont inferieurs ou egales a",(0,0,0),"small")
draw_string(0,154,fstr(fm)+unt)
show_screen()