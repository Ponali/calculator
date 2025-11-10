def bigprint(d,end=""):
  s=str(d)
  #print(len(s))
  for i in range(0,len(s),500):
    print(s[i:i+500])
    #print(len(s[i:i+500]))