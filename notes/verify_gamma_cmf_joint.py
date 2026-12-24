from fractions import Fraction as F
from math import factorial as fac,prod
from random import Random
rng=Random(871)
def ev(N,D,j):
    a=[x-j for x in N]+[x+j for x in D]
    neg=[u for u in a if u<0]
    if len(neg)>1:
        return F(0),F(0)
    w=F(1,prod(fac(x) for x in a if x>=0))
    if neg:
        assert neg[0]==D[0]+j
        h=-neg[0]
        return F(0),w*(-1)**(h-1)*fac(h-1)
    return w,w*sum((1 if i<len(N) else -1)*sum(F(1,l) for l in range(1,x+1)) for i,x in enumerate(a))

def factors(pairs):
    v,h=1,0
    for a,b in pairs:
        h=h*a+v*b
        v*=a
    return v,h
count=0
for r in range(3,7):
    for m in (1,3,5):
        n=2*r*m+12
        g=m+3
        D=[-g,0]+[rng.randint(0,10) for i in range(r-3)]
        N=[n,n]+[n+rng.randint(1,4) for i in range(r-2)]
        W=[ev(N,D,j) for j in range(n+m+1)]
        for j in range(m+1,n+m+1):
            w,p=ev([a+m for a in N],D,j)
            for i in range(m+1):
                v,h=factors([(j-t+a,1) for a in D for t in range(i)]+
                            [(a-j+t,-1) for a in N for t in range(i+1,m+1)])
                assert W[j-i]==(v*w,h*w+v*p)
                count+=1
print(count,'exact coefficient and derivative shift pairs')
