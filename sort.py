from random import randint
def sort(a,f):
  if len(a)<2:
    return a
  l,s,h=[],[],[]
  p=a[randint(0,len(a)-1)]
  cp=f(p)
  for i in a:
    ci=f(i)
    if ci<cp:
      l.append(i)
    elif ci==cp:
      s.append(i)
    elif ci>cp:
      h.append(i)
  return sort(l,f)+s+sort(h,f)