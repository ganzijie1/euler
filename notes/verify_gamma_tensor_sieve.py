"""Denominator certificates for all shifts n/8 through n/4."""
from verify_gamma_tensor_balanced import moments
from math import factorial,comb,log,prod
from fractions import Fraction as F
from sympy import primerange

def check(k,d):
    n=2**k
    original=list(moments(k,d))
    base=sum((1+(-1)**j*comb(d,j)*original[j-1])/j for j in range(1,d+1))
    coef=[F((-1)**j*comb(d,j)*factorial(j)*comb(n+j-1,j-1)*comb(n+j-1,j)**(k-1),j*comb(2*n-1,j)**k) for j in range(1,d+1)]
    const=base-sum(c*comb(n+j-1,j) for j,c in enumerate(coef,1))
    primes=[p for p in primerange(4*d+1,2*n) if comb(2*n-1,d)%p==0]
    candidates=range(n//8,n//4+1)
    bounds=[1]*len(candidates)
    for p in primes:
        def clear(c):
            v=c*p**k
            return v.numerator*pow(v.denominator,-1,p)%p
        vals=[clear(const)]+[clear(c) for c in coef]
        assert vals[-1]
        inv=[0]+[pow(i,-1,p) for i in range(1,d+1)]
        roots=set()
        for idx,t in enumerate(candidates):
            v=vals[0]
            f=1
            for j in range(1,d+1):
                f=f*(n+t+j-1)*inv[j]%p
                v+=f*vals[j]
            if v%p:
                bounds[idx]*=p**k
            else:
                roots.add(t%p)
        assert len(roots)<=d
    for idx in [0,len(candidates)-1,bounds.index(min(bounds))]:
        t=candidates[idx]
        a=const+sum(c*comb(n+t+j-1,j) for j,c in enumerate(coef,1))
        assert a.denominator%bounds[idx]==0
    print(k,d,len(candidates),len(primes),round(log(min(bounds)),2),round(k*log(prod(primes)),2),sum(b<=2**(10*d) for b in bounds),flush=True)
if __name__=='__main__':
    for k in range(9,15):
        check(k,2**k//(12*k))

