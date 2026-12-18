"""Small complete-difference examples. Check exact Shannon products without logarithms."""
from collections import Counter
from itertools import product
from fractions import Fraction
from math import prod
def check(g,a,b):
    # Build the actual four-variable probability table.
    atoms=[(x,(x+a[z]+b[z])%g,(x+a[z])%g,(x+b[z])%g)
           for x in range(g) for z in range(g)]
    n=len(atoms)
    def projection(idx):
        return Counter(tuple(row[j] for j in idx) for row in atoms)
    for i in range(4):
        if set(projection((i,)).values())!={g}:raise ValueError('uniformity')
    if len(projection((2,3)))!=n: raise ValueError('pair not bijective')
    if any((p+q-r-s)%g for p,q,r,s in atoms):raise ValueError('additive law')
    def entropy(values):
        # exp(n H) for a uniform list, with H in nats.
        return Fraction(n**n,prod(i**i for i in values.values()))
    def h(*idx):return entropy(projection(idx))
    def info(i,j):return h(i)*h(j)/h(i,j)
    def cond(i,j,k):return h(i,k)*h(j,k)/(h(k)*h(i,j,k))
    if info(2,3)!=1 or h(0,1,2,3)!=n**n:raise ValueError('independence or joint')
    actual=info(0,1)/(cond(0,1,2)*cond(0,1,3)*info(2,3))
    u,v,p=[Counter(y*g) for y in [list(a),list(b),[(a[z]+b[z])%g for z in range(g)]]]
    expected=Fraction(g**(3*n),1)/(entropy(u)**2*entropy(v)**2*entropy(p))
    if expected!=actual:raise ValueError('score identity')
    if actual*(len(u)**2*len(v)**2*len(p))**n < g**(3*n):raise ValueError('support estimate')
if __name__=='__main__':
    total=0
    for g in range(2,6):
        for a in product(range(g),repeat=g):
            check(g,a,[(a[i]-i)%g for i in range(g)])
            total+=1
    print('PASS exact joint-law and entropy identities for all',total,'functions on cyclic groups of order 2 through 5')
    try:check(5,[0]*5,[0]*5)
    except ValueError as exc:
        if str(exc)!='pair not bijective':raise
        print('PASS rejected uniform but dependent marginals')
    else: raise RuntimeError('accepted the dependent negative control')
