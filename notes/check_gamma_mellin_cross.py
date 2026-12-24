"""Finite independent tests using falling factorials, exact integers and gcds."""
from math import gcd, factorial, lcm, isqrt

def primes(n):
    return [p for p in range(2,n+1) if all(p%i for i in range(2,isqrt(p)+1))]

def valuation(v,p):
    assert v
    e=0
    while v%p==0:
        v//=p
        e+=1
    return e

def test(N,a,b):
    ps=primes(N+1)
    coef=[1]
    fac=1
    values=[0]
    denom=1
    count=0
    for n in range(1,N+1):
        fac*=n
        coef=[x-(n-1)*y for x,y in zip([0]+coef,coef+[0])]
        f=b*(1-fac)-a*n
        values.append(f)
        num=sum(x*y for x,y in zip(coef,values))
        denom=lcm(denom,fac//gcd(fac,num))
        rem=f
        g=gcd(2**n-1,3**n-1)
        for p in ps:
            if p>n+1:
                break
            if p>3:
                if n%(p-1)==0:
                    seed=b-a*((1+p)**n-1)//p+b*p**(n-p+1)
                    assert (f-seed)%p**(1+valuation(n,p))==0
                    rem-=(1-p**n)*seed
                e=1+valuation(n,p)+max(0,valuation(fac,p)-(p-1))
                g=gcd(g,(p**n-1)*p**e)
            if p>2 and n%p==0 and b%p and (n>p or (a+b)%p):
                assert valuation(fac,p)-valuation(num,p)==n//p
                count+=1
        assert rem%g==0
    print(a,b,N,count,denom.bit_length())

if __name__=="__main__":
    for a,b in [(1,2),(4,7),(228,395),(-2,1)]:
        test(384,a,b)

