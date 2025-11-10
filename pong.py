from gl import *
p1=20
p2=20
p1x=10
p2x=364
pw=10
ph=80
bs=14
b=[50,20,1,1]
fg=(0,0,0)
rect(p1x,p1,pw,ph,fg)
rect(p2x,p2,pw,ph,fg)
rect(b[0],b[1],bs,bs,fg)
while True:
  k=getkey()
  v=-4
  if k==14 or k==34:
    if k==34:
      v=-v
    e=((p1x,p1,pw,ph,fg),(p1x,p1+v,pw,ph,fg))
    move(*e)
    p1+=v
  bb=b.copy()
  b[0]+=b[2]
  b[1]+=b[3]
  if b[0]>384-bs:
    b[0]=384-bs
    b[2]=-abs(b[2])
  if b[0]<0:
    b[0]=0
    b[2]=abs(b[2])
  if b[0]<p1x+pw and b[1]<p1+ph and b[1]>=p1:
    b[0]=p1x+pw
    b[2]=abs(b[2])
  if b[1]>192-bs:
    b[1]=192-bs
    b[3]=-abs(b[3])
  if b[1]<0:
    b[1]=0
    b[3]=abs(b[3])
  move((bb[0],bb[1],bs,bs,fg),(b[0],b[1],bs,bs,fg))
  show_screen()