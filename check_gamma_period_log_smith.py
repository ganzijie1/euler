"""Check log multiplication lattice indices with exact integer Hermite forms."""
from math import lcm, prod
from sympy import primerange
from flint import fmpz_mat


def index(n):
    D=lcm(*range(1,n+1))
    mat=fmpz_mat([[D//(j-i)*(-1)**(j-i-1) if j>i else 0
                   for j in range(1,n+1)] for i in range(n)]
                 + [[D*int(i==j) for j in range(n)] for i in range(n)])
    H=mat.hnf()
    return D**n//prod(int(H[i,i]) for i in range(n))


def predicted(n):
    ans=1
    for p in primerange(2,n+1):
        r=1
        while r*p**r-(r-1)*p**(r-1)<=n:
            r+=1
        ans*=p**((r-1)*(n+1-p**(r-1)))
    return ans


if __name__=='__main__':
    for n in list(range(1,51))+[63,64,95,96,97,100]:
        assert index(n)==predicted(n),n
    print('56 exact index checks passed')
