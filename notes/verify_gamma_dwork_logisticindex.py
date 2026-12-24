from math import comb,prod,isqrt
from flint import fmpz_mat as Z
from sympy import primerange

def test(n,a,b):
    primes=list(primerange(1,b+1))
    def row(p):
        u=[0]*(b+1)
        for j in range(p,b+1,p):
            u[j]=1+u[j//p]
        return [sum((-1)**i*comb(n+1,i)*u[j+i] for i in range(n+2)) for j in range(a,b-n)]
    L=Z([row(p) for p in primes]).transpose().hnf()
    index=prod(int(L[i,i]) for i in range(len(primes)))
    expected=prod(primerange(isqrt(b)+1,n+2))
    assert index==expected,(n,a,b,index,expected)
    return index

if __name__=='__main__':
    data=[test(n,a,b) for n in (10,12,16,18,22) for b in ((n+1)**2-1,(n+1)**2,(n+1)*((4*n+8)//5)) for a in (1,b//2-n)]
    print(len(data),data)
