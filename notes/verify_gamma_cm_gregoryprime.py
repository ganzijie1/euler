"""Check reflection, quadratic moment and exact log-defect valuation."""
from math import comb
from sympy import primerange
from verify_gamma_cm_gregoryterminal import data


def check(p):
    T,D,b=data(p)
    def reduce(x):
        return int(x.numerator)*pow(int(x.denominator),-1,p*p)%(p*p)
    assert reduce(p*T[0])%p==1
    row=[0]+[(-1)**i*reduce(T[i]) for i in range(1,p)]
    W=[0]
    for a in range(1,p):
        v=sum(row[i]*comb(a-1,i) for i in range(a))
        assert v%p==0
        W.append(v//p%p)
    assert all((2*i*(W[i]-W[p-i])+1)%p==0 for i in range(1,p))
    assert (18*sum(i*i*W[i] for i in range(1,p))+1)%p==0
    assert any((W[i*j]-W[i]-W[j])%p for i in range(2,p)
               for j in range(2,(p-1)//i+1))


if __name__=='__main__':
    primes=list(primerange(5,401))
    for p in primes:
        check(p)
    print(len(primes),primes[-1])
