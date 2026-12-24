from math import prod,gcd,comb,isqrt
from itertools import combinations
from sympy import primerange
from fractions import Fraction as Q
from random import Random


def determinants(I,k):
    return gcd(*(prod(b-a for a,b in combinations(T,2)) for T in combinations(I,k)))


def val(x,p):
    v=0
    while x%p==0:
        v+=1
        x//=p
    return v


def ratios(N):
    from math import lcm
    a=[Q(1)]
    for i in range(1,N):
        a.append(-sum(a[j]/(i-j+1) for j in range(i)))
    d=1
    b={}
    for i in range(N-1,0,-1):
        y=sum(a[j-i]/j for j in range(i,N))
        z=lcm(d,y.denominator)
        b[i]=z//d
        d=z
    return b


if __name__=='__main__':
    gen=Random(8713)
    checks=hits=0
    for N in range(4,101):
        b=ratios(N)
        for repeat in range(4):
            m=gen.randrange(min(N-2,6))
            I=sorted(gen.sample(range(1,N+1),N-m))
            if N<=14:
                det=[determinants(I,k) for k in range(1,len(I)+1)]
            for p in primerange(isqrt(N)+1,2*N):
                counts=[0]*p
                for a in I:
                    counts[a%p]+=1
                levels=sorted(j for t in counts for j in range(t))
                for r in range(1,len(I)):
                    vp=levels[r]-r//p
                    if N<=14:
                        assert vp==val(det[r],p)-val(det[r-1],p)-r//p
                        checks+=1
                    if p>2*max(m+1,N**.5+1) and N%p and b[r]%p==0:
                        hits+=1
                        assert vp==0
    print(checks,hits)
