import os
from glob import glob
def s(d):
 a=d.split();o=[];i=1
 for _ in range(int(a[0])):
  r,c=map(int,a[i:i+2]);i+=2;g=''.join(a[i:i+r]);i+=r
  q=[g.find('S')];e=g.find('E');v=[-1]*r*c;v[q[0]]=0
  for x in q:
   for y in(x-c,x+c,x-1,x+1):
    if r*c>y>=0>v[y]and g[y]!='#'and(y//c==x//c or y%c==x%c):v[y]=v[x]+1;q+=[y]
  o+=[str(v[e])]
 return'\n'.join(o)+'\n'
f=glob('/input/*.in')
if f:
 os.makedirs('/output',exist_ok=1)
 for p in f:open('/output/'+p[7:-3]+'.out','w').write(s(open(p).read()))
else:print(s(open(0).read()),end='')
