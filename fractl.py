def pr(a):
  for i in range(2,a):
    if a%i==0:
      return i
def ip(a):
  return pr(a)==None
def prs(a):
  o=[]
  while True:
    p=pr(a)
    if p==None:
      o.append(a)
      return o
    o.append(p)
    a=int(a/p)
def rp(a):
  o=[]
  for e in a:
    if len(o)>0 and o[-1][0]==e:
      o[-1][1]+=1
    else:
      o.append([e,1])
  return o
def cf(a,b):
  a=dict(rp(prs(a)))
  b=dict(rp(prs(b)))
  o=1
  for i in a:
    c=a[i]
    d=b.get(i)
    if d!=None:
      o*=i**min(c,d)
  return o
def cfm(n):
  o=n[0]
  for i in range(1,len(n)):
    o=cf(o,n[i])
  return o
def sim(a,b):
  c=cf(a,b)
  return (int(a/c),int(b/c),c)