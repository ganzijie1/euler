from math import gcd,lcm,comb
from fractions import Fraction as F
from sympy import primerange

def test(D,m,pairs):
    N=3*D
    L=lcm(*range(D,N+1))
    H=[0]
    # Differences only use terms with index >= D.
    for i in range(1,N+1):
        H.append(H[-1]+(L//i if i>=D else 0))
    g=0
    jumps=0
    for a,b in pairs:
        lo=(D+a-1)//a
        hi=N//b
        G={i:i**m*(H[b*i-1]-H[a*i-1]) for i in range(lo,hi+1)}
        for i in range(lo,hi-m):
            f=sum((-1)**j*comb(m+1,j)*G[i+j] for j in range(m+2))
            g=gcd(g,f)
        for p in primerange(2,N+1):
            Q=p
            while p*Q<=N:Q*=p
            for k in range(D//Q,N//Q+1):
                n=k*Q//b+1
                start=n-m-1 if n%p else n-1
                stop=start+m+1
                if not lo<=start<=stop<=hi:continue
                if not (k-1)*Q<a*start<=a*stop<=k*Q<b*stop<=(k+1)*Q:continue
                if b*start<=(k-1)*Q or b*start>k*Q:continue
                f=sum((-1)**j*comb(m+1,j)*G[start+j] for j in range(m+2))
                assert F(f,L).denominator%Q==0
                jumps+=1
    step=F(g,L)
    assert step.numerator==1
    assert step.denominator%lcm(*range(1,5*D//4+1))==0
    print(D,m,L.bit_length(),step.denominator.bit_length(),jumps)
for D in [1000,2500,5000]:
    for m in [2,4,6,8]:test(D,m,[(2,3),(7,8)])
