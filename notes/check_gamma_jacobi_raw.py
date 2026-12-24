"""Exact checks for smooth-node divided differences and local corrections."""
from math import comb, factorial, prod
from fractions import Fraction as Q
from sympy import primerange

def run(N,J,h0,cut):
    primes=list(map(int,primerange(2,N+J+1)))
    smooth=[True]*(N+J+1)
    for p in primes:
        if p>cut:
            for s in range(p,len(smooth),p):
                smooth[s]=False
    D=1
    for q in primes:
        if q<=2*J:
            r=q
            while r*q<=N+J:
                r*=q
            D*=r
    H=[Q(0)]
    for i in range(1,N+J+1):
        H.append(H[-1]+Q(1,i))
    def block(u,h,z):
        T=[s for s in range(u,u+J+1) if smooth[s]][:h+1+z]
        assert len(T)==h+1+z
        c=[]
        for s in T:
            x,y=divmod(factorial(J)*comb(s+h-1,h),prod(r-s for r in T if r!=s))
            assert not y
            c.append(x)
        assert sum(c)==(0 if z else (-1)**h*factorial(J)//factorial(h))
        assert sum(Q(x,s) for s,x in zip(T,c))==0
        assert sum(Q(x,s*s) for s,x in zip(T,c))==Q(factorial(J),h*prod(T))
        return D*sum(x*H[s-1] for s,x in zip(T,c))
    A=block(N-J+1,h0,0)
    count=0
    for p in primes:
        if 2*J<p<=N:
            t=N//p*p
            h=next(h for h in range(h0,0,-1) if smooth[t-h])
            diff=block(t-h,h,1)*comb(t+J-h,J-h)
            assert diff.denominator==p
            value=A*p
            A+=diff*((-value.numerator*pow(value.denominator*diff.numerator,-1,p))%p)
            count+=1
    assert A.denominator==1
    print(N,J,h0,cut,count,flush=True)

if __name__=='__main__':
    run(257,32,12,64)
    run(1024,64,28,181)
    run(2048,98,42,304)

