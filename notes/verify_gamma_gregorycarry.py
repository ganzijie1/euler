from verify_gamma_cm_gregoryterminal import data,gcd
from math import comb
from fractions import Fraction as F
from random import Random

def check(p,d0):
    T,D,b=data(p)
    n=p-1
    M=D[n-1]
    start=n-d0
    H=D[start]//M
    A={}
    for r in range(start,n-1):
        a=(n-r)//2
        V=sum(T[r+l]*(-1)**l*comb(a-1,l) for l in range(a))
        w=D[r]*V/p
        assert w.denominator==1 and gcd(int(w),b[r])==1
        A[r]=int(w)
    rng=Random(p)
    u=7
    Y=F(-H*27+rng.randrange(H),H)
    s=u+p*Y/M
    seen=set()
    for I in (range(H) if H<50000 else [rng.randrange(H) for _ in range(500)]):
        v=s+F(p*I,D[start])
        z=F(0)
        digits=[]
        for r,w in A.items():
            assert (D[r]*v).denominator==1
            c=-int(D[r]*v)*pow(w*p,-1,b[r])%b[r]
            digits.append(c)
            v+=F(p*w*c,D[r])
            z+=F(w*c*M,D[r])
        seen.add(tuple(digits))
        assert (M*v).denominator==1
        assert M*(v-u)/p==-((-Y-z)//1)
        assert (v-F(p,M)*(-((-Y-z)//1))).denominator==1
        start_value=s+F(p*I,D[start])
        R=(D[start]*(u-start_value)/p)%D[start]
        assert R.denominator==1
        for k in (1,2,97):
            corrected=(k*M*(u-v)/p+(k*M*(v-start_value)/p+F(1,2))//1)%M
            assert corrected==((M*k*R/D[start]+F(1,2))//1)%M
    if H<50000:assert len(seen)==H
    return len(seen)
if __name__=='__main__':
    print(sum(check(p,d) for p in (11,13,17,23,31,79,137) for d in (2,3,4,6,8)))
