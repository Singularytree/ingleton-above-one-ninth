"""Re-read integer weights directly from the Lean file. No use of the trace bounds."""
from intervals import S,K,logint,compute,combine,quotient,show,need
from pathlib import Path
import re
from itertools import product
p=101
R=range(p)
A,B=11168443207188818871,10**20
def parse(src):
    values={'nilUp':0}
    for key,value in re.findall(r'^def (c\d+) : (?:Up|Dn) := (?:upper|lower) (\d+) ',src,re.M):
        need(key not in values,'duplicate weight')
        values[key]=int(value)
    def table(key):
        text=re.search(r'^def '+key+r' .*? := (.*)$',src,re.M).group(1)
        toks=iter(text.replace('(',' ( ').replace(')',' ) ').split())
        var='d.val' if key=='ww' else 'i.val'
        def tree(a,b):
            head=next(toks)
            if head=='(':
                need([next(toks) for _ in range(3)]==['if',var,'<'],'syntax')
                k=int(next(toks))
                need(a<k<b and next(toks)=='then','branch range')
                left=tree(a,k)
                need(next(toks)=='else','else')
                right=tree(k,b)
                need(next(toks)==')','close')
                return left+right
            if key=='ww':
                need(next(toks)=='i','row argument')
                return [table(head)]*(b-a)
            return [values[head]]*(b-a)
        result=tree(0,p)
        need(next(toks,None) is None,'trailing tokens')
        return result
    def scalar(key):return values[re.search('^def '+key+' := (c[0-9]+)$',src,re.M).group(1)]
    return table('ww'),table('md'),table('qx'),table('rx'),scalar('total'),scalar('cap')
def audit(data,alpha=A):
    w,m,q,r,t,s=data
    need(sum(m)==t>0 and max(sum(q),sum(r))<=s and s>0,'normalization')
    need([sum(row) for row in w]==m,'row sums')
    worst=None
    count=0
    for d,i in product(R,repeat=2):
        a=w[d][i]
        if a==0:continue
        count+=1
        j=(i-d)%p
        z=(i+j)%p
        iv=combine((2*B,logint(q[i])),(2*B,logint(q[j])),(B,logint(r[z])),
              (3*B-2*alpha,logint(t)),(-2*B-2*alpha,logint(a)),(4*alpha-B,logint(m[d])),
              (-5*B,logint(s)),(-1,logint(2)))
        need(iv[0]>0,'cell slack')
        worst=min(worst or (iv[0],d,i),(iv[0],d,i))
    need(count==3031,'support')
    return worst
def reject(data,alpha,why):
    try: audit(data,alpha)
    except ValueError as exc:
        need(str(exc)==why,'unexpected reason')
        print('Rejected deliberately corrupted input by',why)
    else: raise RuntimeError('invalid certificate was accepted')
def covers():
    cases=0
    for g in range(2,10):
        for mask in range(1,2**g):
            E={i for i in range(g) if (mask>>i)&1}
            H=set(range(g))
            T=set()
            while H:
                removed,t=max((sum((x-t)%g in E for x in H),t) for t in range(g))
                need(removed*g>=len(E)*len(H) and removed>0,'cover step')
                T.add(t)
                H={x for x in H if (x-t)%g not in E}
            need({(x+t)%g for x in E for t in T}==set(range(g)),'coverage')
            cases+=1
    print('Nonempty cyclic supports, orders 2 through 9, covered',cases)
def main():
    need(9*S < 4*(2*K+1)*3**(2*K+1),'tail')
    need(2*511**512<512**512,'cover contraction')
    need(2**110>(3*10201*111+1000)*B,'finite overhead')
    src=(Path(__file__).resolve().parents[1]/'proof'/'IngletonStrong.lean').read_text(encoding='utf-8')
    data=parse(src)
    w,m,q,r,t,s=data
    print('Read 10201 cells. Positive cells',sum(a>0 for row in w for a in row))
    print('Total, cap, q and r sums',t,s,sum(q),sum(r))
    print('Minimum certified residual lower bound in units of 1/10^56 and its indices',audit(data))
    vals=compute([(i,(i-d)%p,w[d][i]) for i,d in product(R,repeat=2) if w[d][i]],p)
    score=quotient(*vals[-2:])
    show('Unrounded seed entropy ratio (separate diagnostic)',score)
    need(B*score[0]>A*S,'entropy comparison')
    reject(data,A+1,'cell slack')
    reject((w,m,q,r,t+1,s),A,'normalization')
    x=[row[:] for row in w]
    x[0][0],x[0][40]=x[0][40],x[0][0]
    reject((x,m,q,r,t,s),A,'cell slack')
    covers()
    print('PASS independent arithmetic, cover tests and negative controls')
if __name__=='__main__':main()
