from gl import *
def hsv2rgb(h,s,v):
    if not s: return (v,v,v)
    h=(h%1.0)*6.0;i=int(h);f=h-i;w=v*(1.0-s);q=v*(1.0-s*f);t=v*(1.0-s*(1.0-f));return ([v,q,w,w,t,v][i],[t,v,v,q,w,w][i],[w,w,t,v,v,q][i])
def scr2():
    clear_screen();w=384;h=192;b=6;bh=(h/2)/b
    for x in range(0,w):
        c=int(x/w*256);rect(x,0,1,bh,(c,0,0));rect(x,bh,1,bh,(0,c,0));rect(x,bh*2,1,bh,(0,0,c));rect(x,bh*3,1,bh,(c,c,0));rect(x,bh*4,1,bh,(0,c,c));rect(x,bh*5,1,bh,(c,0,c));show_screen()
    bh=int(bh*b)
    for rx in range(0,w):
        for ry in range(bh,h):
            x=rx/w;y=(ry-bh)/(h-bh);c=hsv2rgb(x,min(y*2,1),min((1-y)*2,1));c=(int(c[0]*255),int(c[1]*255),int(c[2]*255));set_pixel(int(rx),int(ry),c)
        show_screen()
scr2()