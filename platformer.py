from random import *
from math import *
from gl import *
from turtle import *
def sign(v):
    if v==0: return 0
    return v/abs(v)
def clmp(v,a,b): return min(max(v,a),b)
def r2b(r): return [r[0],r[1],r[2]+r[0],r[3]+r[1]]
def bc(r1,r2): return not (r1[0]>=r2[2] or r1[2]<=r2[0] or r1[3]<=r2[1] or r1[1]>=r2[3])
def rc(r1,r2): return bc(r2b(r1),r2b(r2))
def sr(r,s):
    r=r.copy()
    for i in range(0,4): r[i]/=s
    return r
def scr1():
    s=1.5;spx=0;spy=0;x=0;y=0;vx=0;vy=0;pw=16;ph=16;gy=192*s-ph;lk=23;rk=25;uk=14;dk=34;rp=[];f=0
    c1=(80,60,255);c2=(40,140,200);ce=(255,0,0)
    p=[[0,120,40,20,c1],[50,100,20,50,c1],[160,180,90,20,c2,"b"],[80,90,80,20,c2,"f"],[250,100,80,20,c2],[80,250,450,20,ce,"e"]]
    for v in p:
        rp.append(v.copy())
        e=sr(v,s)
        rect(e[0],e[1],e[2],e[3],e[4])
    while True:
        f+=1;k=getkey()
        if k==12: break
        if k==21:
            x=0
            y=0
        for i in range(0,len(p)):
            if p[i]!=rp[i]:
                e=p[i]
                re=rp[i]
                move(sr(re,s),sr(e,s))
                rp[i]=p[i].copy()
                break
        op=[x,y,pw,ph]
        mx=True
        my=True
        pd=None
        pg=None
        for e in p:
            if rc([x+vx,y,pw,ph],e): mx=False
            if rc([x,y+vy,pw,ph],e):
                my=False;pg=e
            if mx and my and rc([x+vx,y+vy,pw,ph],e):
                mx=False;my=False;pg=e;break
        if not my:
            pd=sign(vy)
        g=y>=gy or not my
        if k==lk: vx-=1
        if k==rk: vx+=1
        if k==uk and g: vy=-12-abs(vx)/2
        if k==dk: vy+=1.5
        if False: # not mx or not my:        
            print(mx,my,vx,vy)
        if mx: x+=vx
        if my: y+=vy
        elif pd==1: vy=min(0,vy)
        elif pd==-1: vy=max(0,vy)
        if y>=gy: y=gy
        if g: # on ground
            vy=min(0,vy)
            vx/=1.1
            if pg!=None and len(pg)>5:
                v=pg[5]
                if pd==1:
                    if "b" in v:
                        vy=-18
                    if "f" in v:
                        # while getkey()!=31: continue
                        # while getkey()==31: continue
                        pg[1]+=3
                        y+=3
                    if "e" in v:
                        x=spx
                        y=spy
                        vx=0
                        vy=0
                else:
                    if "f" in v:
                        pg[1]-=1
        else: # on air
            vx=clmp(vx,-10,10)
            vy+=1.8
        move(sr(op,s),sr([x,y,pw,ph,(0,128,255)],s))

        #ds= "" # str(k) if k else ""
        #rect(0,0,len(ds)*12,16,(200,200,200))
        #draw_string(0,0,ds)
        for i in range(0,1): show_screen()
try: scr1()
except KeyboardInterrupt: print("Interrupted")
