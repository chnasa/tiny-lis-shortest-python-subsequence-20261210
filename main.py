import bisect,os
f=os.listdir('/input')[0];L=list(open('/input/'+f));w=open('/output/'+f[:-2]+'out','w')
for l in L[2::2]:
 t=[]
 for x in map(int,l.split()):
  j=bisect.bisect_left(t,x);t[j:j+1]=x,
 print(len(t),file=w)