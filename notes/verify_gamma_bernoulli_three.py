from math import lcm,prod,comb
from flint import arb,ctx
from sympy import primerange


def best(x,h):
    t,s=0,1
    z=x-x.floor()
    while True:
        z=1/z
        a=int(z.floor().unique_fmpz())
        if a*s+t>h:
            return s
        t,s=s,t+a*s
        z-=a


def check(m):
    n=2*m
    primes=list(primerange(m,n))
    b=prod(primes[-3:])
    p=primes[-1]
    assert 2*p>3*m
    d=2*lcm(*range(1,n+2))
    v=[arb(n*n-j*j).log()-2*arb(n).log() for j in range(1,m+1)]
    x=arb(n).log()
    for k in range(1,m+1):
        y=comb(2*k,k)
        den=2*k*(2*k+1)*y
        u=arb(0)
        for j in range(1,k+1):
            y=-y*(k-j+1)//(k+j)
            u+=y*v[j-1]
        x-=u/den
    x*=d//b
    q=best(x,2*b)
    e=q*x
    assert abs(e-(e+arb(1)/2).floor())<arb(1)/(2*b+1)
    z=x*(b//p)
    r=best(z,4*p)
    t=r*z
    assert abs(t-(t+arb(1)/2).floor())<arb(1)/(4*p+1)
    return b,q,p,r


if __name__=='__main__':
    ctx.prec=2100
    results=[check(m) for m in range(16,257)]
    print(len(results),sum(q%b!=0 for b,q,p,r in results),
          [(p,r) for b,q,p,r in results if p==r],results[:3],results[-1])
