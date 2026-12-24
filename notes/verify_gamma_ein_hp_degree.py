"""Verify degree-constrained adjustments from the defining moments."""
from fractions import Fraction as F
from math import comb, factorial, lcm

def check(n):
    H=[F(0)]
    for i in range(1,n+1):
        H.append(H[-1]+F(1,i))
    fac=factorial(n)
    def coords(j):
        A=B=C=0
        for i in range(n+1):
            v,D=F(1),F(0)
            for k in range(j):
                v,D=v*(i-n+k)/(k+1),(v+D*(i-n+k))/(k+1)
            w=comb(n,i)**2*factorial(i)
            A+=w*(D+(2*H[n-i]-H[i])*v)
            B+=w*v
            # e times integral x^(j-i-1) exp(-x) over [1, infinity), constant part
            h=F(0)
            if j>i:
                for k in range(j-i):
                    h=1+k*h
            else:
                for k in range(1,i-j+1):
                    h=(1-h)/k
            C+=F((-1)**i*fac*comb(n,i),factorial(j))*h
        return A,B,C
    powers=[coords(j) for j in range(2*n+1)]
    assert powers[n][2]==(-1)**(n+1)*sum((-1)**i*factorial(i) for i in range(n))
    for d in range(2,2*n+1):
        if d<=n:
            L=lcm(*range(1,n+1))
            W=[0]*(d-1)+[(-1)**d*L*powers[d][1],(-1)**(d-1)*L*powers[d-1][1]]
            if d<n:
                s=sum((-1)**i*factorial(i) for i in range(n))
                r=sum((-1)**i*factorial(i) for i in range(n-d))
                assert (F(factorial(d)*s,fac)*comb(n,d)-F(r,factorial(n-d))).denominator==1
        else:
            r=2*n+2-d
            def binom(t,i):
                return comb(t,i) if t>=0 else (-1)**i*comb(i-t-1,i)
            vals=[r*binom(t,r)*binom(t-r,n+1-r)**2 for t in range(n,n-d-1,-1)]
            W=[sum((-1)**i*comb(j,i)*vals[i] for i in range(j+1)) for j in range(d+1)]
        A,B,C=[sum(u*v for u,v in zip(W,col)) for col in zip(*powers)]
        assert A.denominator==1 and B==0 and C>0
        assert (C*factorial(d)/fac**2).denominator==1
        if d>n:
            assert C==F((fac//factorial(n+1-r))**2,factorial(r-1))
            assert A==C*sum(F((-1)**i,factorial(i)) for i in range(r))
    print("n",n,"degrees 2 through",2*n,"OK")

for n in (2,4,9,15,24):
    check(n)
