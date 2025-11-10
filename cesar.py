# quick implementation of caesar cypher
def ces(s,f):
  o=""
  al="abcdefghijklmnopqrstuvwxyz"
  for i in range(len(s)):
    o=o+(al[(al.index(s[i])+26+f)%26] if s[i] in al else s[i])
  return o
