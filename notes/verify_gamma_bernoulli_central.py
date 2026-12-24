"""Central factorial positive approximants and primes in the upper half."""
from flint import fmpq as Q, fmpz_poly,arb,ctx
from math import factorial,log
from sympy import primerange


def check(b):
    n=2**b
    P=fmpz_poly([1])
    for j in range(n):
        P*=fmpz_poly([j*j,1])
    T,r=divmod(P,fmpz_poly([n*n,1]))
    div=factorial(2*n)//2
    assert r[0]==div
    x=sum(t*(-1)**i*Q.bernoulli(2*i+2)/(2*i+2)*(1+b*(4**(i+1)-1))
          for i,t in enumerate(T))/div
    def f(m):
        return sum(Q(1,j) for j in range(1,m+1))-Q(1,2*m)
    a=(1-b)*f(n)+b*f(n//2)-x
    for q in primerange(n+2,2*n):
        assert T[(q-3)//2]%q and a.q%(q*q)==0 and a.q%(q**3)
    v=2*n+b-((b-1)&(1-b)).bit_length()+1
    assert a.q%(2**v)==0 and a.q%(2**(v+1))
    ctx.prec=3*n+160
    err=arb.const_euler()-a
    assert err>0
    print(n,round(log(int(a.q))/n,4),round(float(err.log()/n),4),flush=True)


if __name__=='__main__':
    for b in range(2,10):
        check(b)
