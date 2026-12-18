"""Finite integer certificates and outward intervals for natural logarithms.
No floating-point operations and no Python assertions that -O can disable.
"""
import json
from pathlib import Path
from collections import Counter
from functools import lru_cache

def need(ok,msg):
    if not ok: raise ValueError(msg)
S=10**36
K=48
@lru_cache(None)
def logint(t):
    need(type(t) is int and t>0,'nonpositive logarithm argument')
    def part(a,b):
        # z=a/b <= 1/3, retain powers 1,3,...,95
        return sum(2*S*a**k//(k*b**k) for k in range(1,2*K,2))
    e=t.bit_length()-1
    lower=e*part(1,3)+part(t-(1<<e),t+(1<<e))
    return (lower,lower+(e+1)*(K+1))

def H(weights):
    T=sum(weights)
    a,b=logint(T)
    lo,hi=a*T,b*T
    for t in weights:
        if t:
            l,h=logint(t)
            lo-=t*h
            hi-=t*l
    return lo//T,-((-hi)//T)

def combine(*terms):
    lo=hi=0
    for m,(a,b) in terms:
        lo+=min(m*a,m*b)
        hi+=max(m*a,m*b)
    return lo,hi

def quotient(n,d):
    need(d[0]>0 and n[0]>0,'nonpositive numerator or denominator')
    return S*n[0]//d[1],-((-S*n[1])//d[0])

def show(name,iv):
    def fmt(x):
        return ('-' if x<0 else '')+str(abs(x)//S)+'.'+str(abs(x)%S).zfill(36)
    print(name,'['+fmt(iv[0])+', '+fmt(iv[1])+']')

def compute(rows,p):
    need(type(p) is int and p>2 and all(p%d for d in range(2,p)),'expected odd prime')
    need(bool(rows) and all(len(z)==3 and all(type(t) is int for t in z) and z[2]>0 for z in rows),'bad weight')
    need(len({(i%p,j%p) for i,j,w in rows})==len(rows),'duplicate mod p')
    X,Y,P,M=[Counter() for _ in range(4)]
    for i,j,t in rows:
        X[i%p]+=t; Y[j%p]+=t; P[(i+j)%p]+=t; M[(i-j)%p]+=t
    j=H([w for _,_,w in rows])
    x,y,a,m=[H(list(t.values())) for t in (X,Y,P,M)]
    n=combine((2,j),(1,m),(-1,a),(-2,x),(-2,y))
    d=combine((4,m),(-2,j))
    return (j,x,y,a,m,n,d)

