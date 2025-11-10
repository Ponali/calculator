# TODO: make class subscriptable

def b2by(a):
  d=0
  while len(a)<8: a.append(0)
  for i in range(7,-1,-1):
    d=d<<1|int(a[i])
  return d

class BA:
  def __init__(s,arr):
    s.len=len(arr)
    ba=[b2by(arr[i:i+8]) for i in range(0,len(arr),8)]
    d=bytes(ba)
    s.d=d
  def __len__(s):
    return s.len
  def get(s,i):
    return i