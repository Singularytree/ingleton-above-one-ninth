from create import *
from pathlib import Path
assert p==101 and h==50
base=Path(__file__).parent
def trace(x,up):
    if not x:return 0,[]
    path=[]
    for i in range(10):
        y=x**256
        j=max(0,y.bit_length()-145)
        x=(y>>j)+int(up)
        path.append((j,x))
    a=x.bit_length()-1+int(up)
    l=[]
    for k,(j,x) in enumerate(reversed(path)):
        l.append((j,x,a));a+=256**k*j
    return a,l[::-1]
vals={}
def put(x,up):
    a=vals.get((x,up))
    if a:return a
    if not x:return 'nilUp'
    name='c'+str(len(vals))
    vals[x,up]=name
    return name
tname=put(tw,False)
sname=put(T+101,True)
def choose(data,term):
    def go(a):
        if len(a)==1:return a[0][1]
        k=len(a)//2
        return '(if '+term+' < '+str(a[k][0])+' then '+go(a[:k])+' else '+go(a[k:])+')'
    l=[]
    for i in range(p):
        if not l or l[-1][1]!=data[i]:l.append((i,data[i]))
    return go(l)
defs=[]
for key,tab,up in [('qx',q,False),('rx',r,False),('md',m,True)]:
    data={i%p:put(x,up) for i,x in tab.items()}
    defs.append('def '+key+' (i : F) : '+('Up' if up else 'Dn')+' := '+choose(data,'i.val'))
for d in range(p):
    data={i:put(w.get(((d+h)%p-h,(i+h)%p-h),0),True) for i in range(p)}
    defs.append('def r'+str(d)+' (i : F) : Up := '+choose(data,'i.val'))
defs.append('def ww (d i : F) : Up := '+choose(['r'+str(d)+' i' for d in range(p)],'d.val'))
with open(base/'Numbers.lean','w',encoding='utf-8') as f:
 print('import Trace\nimport Field\nnamespace Advance\nopen Finset\nset_option maxRecDepth 8192\nset_option maxHeartbeats 0',file=f)
 for (x,up),name in vals.items():
    z,l=trace(x,up)
    print('def '+name+' : '+('Up := upper' if up else 'Dn := lower')+f' {x} {z} {l} (by decide +kernel)',file=f)
 print('\n'.join(defs),file=f)
 print('def total := '+tname+'\ndef cap := '+sname,file=f)
 print('end Advance',file=f)
print('constants',len(vals))
