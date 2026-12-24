"""Check harmonic cancellation and rational moment approximants."""
from math import comb,log
from fractions import Fraction as F
from collections import defaultdict
def vp(a,p):
    assert a
    v=0
    while a%p==0:
        v+=1
        a//=p
    return v
def sample(k,d):
    n=2**k
    w=defaultdict(int,{n:1-k,2*n:k})
    for i in range(1,n):
        b=(n+i-1)//i
        w[i*b]+=b
        w[i*b+1]-=b
    assert sum(w.values())==1
    if n<=4096:
        h=F(0)
        total=F(0)
        for a in range(1,2*n+1):
            if a==n: old=h
            total+=w[a]*h
            if a!=2*n: h+=F(1,a)
        assert total==k*(h-old)
    coeff=[1]
    f={a:1 for a,v in w.items() if v}
    for j in range(1,d+1):
        for a in f: f[a]=f[a]*(a+j-1)//j
        s=sum(v*w[a] for a,v in f.items())
        coeff.append(s*F(comb(n+j-1,j),comb(2*n-1,j))**k)
    def calc(t):
        a=F(0)
        for i in range(1,d+1):
            a+=((1-1/t)**i-1+(-1)**(i-1)*comb(d,i)*coeff[i]/t**i)/i
        return -a
    res=[calc(t) for t in (F(3,2),F(2),F(5,3))]
    if vp(d,3) and 3**vp(d,3)>log(d,3) and all(v==0 or vp(v.numerator,3)-vp(v.denominator,3)>=j-d+vp(j,3)-vp(d,3)+1 for j,v in enumerate(coeff) if j):
        assert vp(res[0].denominator,3)==d+vp(d,3)
    print(k,d,vp(res[0].denominator,3),d+vp(d,3),[round(log(v.denominator),2) for v in res],flush=True)
for k,d in [(9,9),(10,18),(11,27),(12,36),(13,54),(14,81),(15,108)]:
    sample(k,d)

