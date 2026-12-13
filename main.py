import os
f=os.listdir('/input')[0]
d=open('/input/'+f).read().split();i=1;o=[]
for _ in range(int(d[0])):
 r,c=map(int,d[i:i+2]);i+=2
 s=''.join(d[i:i+r]);i+=r
 q={s.index('S')};v=set(q);n=a=-1
 while q:
  n+=1
  if any(s[x]=='E'for x in q):a=n;break
  q={y for x in q for y in(x-1,x+1,x-c,x+c)if 0<=y<len(s)and s[y]!='#'and y not in v and abs(y%c-x%c)<2};v|=q
 o+=a,
open('/output/'+f[:-3]+'.out','w').write('\n'.join(map(str,o)))
