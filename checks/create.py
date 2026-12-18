from decimal import Decimal as D, getcontext
from collections import Counter
getcontext().prec=100
s=D('0.11168443207188818871');rho=s-D('.5')
T=10**44
sigma=D('3.0'); var=sigma*sigma
p=101
h=p//2
R=range(-h,h+1)
def pmf(v):
 q=[(-i*i/(2*v)).exp() for i in R]
 return {i:1+int(a*T/sum(q)) for i,a in zip(R,q)}
q=pmf(var)
r=pmf(2*var*(1+rho))
w={}
for d in R:
 for i in R:
  j=i-d
  if abs(j)>h or abs(i+j)>h: continue
  a=(-(i*i+j*j-2*rho*i*j)/(2*var*(1-rho*rho))).exp()
  if a>D('1e-26'):w[d,i]=a
t=sum(w.values())
w={k:int(a*T/t) for k,a in w.items()};tw=sum(w.values())
m=Counter()
for (d,i),a in w.items():m[d]+=a
def slack(d,i):
 j=i-d
 return 2*D(q[i]).ln()+2*D(q[j]).ln()+D(r[i+j]).ln()-(2+2*s)*D(w[d,i]).ln()-(1-4*s)*D(m[d]).ln()+(3-2*s)*D(tw).ln()-5*D(T+101).ln()
if __name__=='__main__':
 print(tw,len(w),len(set(w.values())),min(w.values()),len(m),sum(q.values()),sum(r.values()))
 print(min((slack(*z),z) for z in w))
