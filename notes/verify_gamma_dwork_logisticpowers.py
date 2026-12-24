from math import comb,prod,isqrt
from flint import fmpz_mat as Z
from sympy import primerange

def test(n,a,b):
    primes=list(primerange(1,b+1))
    weights=[(-1)**i*comb(n+1,i) for i in range(n+2)]
    def row(p):
        u=[0]*(b+1)
        for j in range(p,b+1,p):
            u[j]=1+u[j//p]
        return [sum(weights[i]*u[j+i] for i in range(n+2)) for j in range(a,b-n)]
    def exponent(p):
        m=p
        while m*p<=b:
            m*=p
        return max(0,1+(n+1-m)//(m-m//p))
    exp=[exponent(p) for p in primes]
    rows=[row(p) for p in primes]
    for p,e,r in zip(primes,exp,rows):
        assert all(x%p**e==0 for x in r)
    H=Z(rows).transpose().hnf()
    index=prod(int(H[i,i]) for i in range(len(primes)))
    expected=prod(p**e for p,e in zip(primes,exp))
    assert index==expected,(n,a,b,index,expected)
    return max(exp)

if __name__=='__main__':
    out=[]
    for n in (8,12,18,24,33,45,60,80):
        for k in (3,4,5,7):
            b=k*(n+1)
            for a in (1,b//2-n):
                out.append(test(n,a,b))
    print(len(out),max(out))
