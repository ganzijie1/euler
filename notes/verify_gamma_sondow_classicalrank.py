from math import comb
from sympy import Matrix, Rational as Q, factorint, primerange


def harmonic(k):
    return sum(Q(1,j) for j in range(1,k+1))


def row(n,primes):
    row={p:0 for p in primes}
    W=0
    for k in range(1,n+1):
        W+=2*comb(n,k-1)**2*(harmonic(n-k+1)-harmonic(k-1))
        assert W>0
        if n<=15:
            direct=-2*sum(Q((-1)**(i+j)*comb(n,i)*comb(n,j),j-i)
                          for i in range(k) for j in range(k,n+1))
            assert W==direct
        for p,a in factorint(n+k).items():
            row[p]+=W*a
    assert sum(row.values())>=comb(2*n,n)
    return [comb(2*n,n),-sum(comb(n,j)**2*harmonic(n+j) for j in range(n+1)),
            *row.values()]


if __name__=='__main__':
    primes=list(primerange(2,21))
    mat=Matrix([row(n,primes) for n in range(1,11)])
    for n in range(1,11):
        npr=len(list(primerange(2,2*n+1)))
        print(n,npr,mat[:n,2:].rank(),mat[:n,[0,*range(2,10)]].rank(),mat[:n,:].rank())
    print(mat[:5,:6])
    print(mat[:5,2:6].T.nullspace())
    print(mat[:5,[0,2,3,4,5]].det())
    print(mat[:8,:8].det())
