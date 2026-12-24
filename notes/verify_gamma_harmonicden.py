from verify_gamma_harmonicfirst import run
from sympy import nextprime,primerange
from math import isqrt,log
from flint import fmpq


def check(M):
    w=run(M,1,1)
    p=int(nextprime(isqrt(M)))
    top=M*p**3
    coeff=[-1,p+2,-2*p-1,p]
    terms={}
    for i,a in enumerate(coeff):
        for j,v in enumerate(w):
            if v:
                n=j*p**i
                terms[n]=terms.get(n,0)+a*v
    def harmonic(left,right):
        if right-left<=32:
            return sum(fmpq(1,k) for k in range(left,right))
        mid=(left+right)//2
        return harmonic(left,mid)+harmonic(mid,right)
    Y=fmpq(0)
    z=0
    last=0
    for n in sorted(terms):
        z+=harmonic(last+1,n+1)
        Y+=terms[n]*z
        last=n
    assert int(Y.p)%p**p==(-int(Y.q)*p**(p-1))%p**p
    tails=[sum(w[j:]) for j in range(M+1)]
    primes=list(primerange(top//2+1,top+1))
    Qprod=1
    for q in primes:
        if tails[(q+p**3-1)//p**3]%q:
            Qprod*=q
    from flint import fmpz
    allprod=fmpz(1)
    for q in primes:
        allprod*=q
    assert allprod.gcd(Y.q)==Qprod
    print(M,p,top,round(log(int(Y.q))/top,5),round(log(Qprod)/top,5),flush=True)


if __name__=='__main__':
    for M in (16,24,26,48,50,120):
        check(M)
