import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda w:[x for x in w if x[0].isupper()and x!='I']
L=lambda w:{x.lower()for x in w if len(x)>2}
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
m=W(d['message'])
M=L(m)
r=[]
for h in d['history']:
 if h[0]=='u':
  w=W(h[6:])
  if M&L(w):r+=N(w)
r=list(dict.fromkeys(r))
n=N(m)
p={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}[d['mood']]
s=d['name']+', '+p+(' '+' '.join(r)if r else '')+' again'
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':n})+'\n')
