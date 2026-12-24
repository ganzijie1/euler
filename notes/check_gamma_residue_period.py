from fractions import Fraction as Q
from math import gcd,lcm,prod
from sympy import factorint


def sharp(bounds):
    S = prod(p**(2*k+1) for p,k in bounds.items())
    c = {1:S*(1-len(bounds))}
    for p,k in bounds.items():
        A = [S//(p**j) for j in range(k+1)]
        A.extend([-sum(A[1:]),0])
        for j in range(k+2):
            a,r = divmod(A[j]-A[j+1],p**j)
            assert not r
            c[p**j] = c.get(p**j,0)+a
    assert sum(n*v for n,v in c.items())==S
    for p,k in bounds.items():
        C = 0
        L = 0
        for j in range(1,k+3):
            u = p**j
            T = sum(n*v*((u if n%u==0 else 0)-(u//p if n%(u//p)==0 else 0)) for n,v in c.items())
            C += T
            assert (j>k or T==0) and (j<k+2 or C==-S)
            L += Q(S+C,u)
        assert L == 0
    return S,c


def grid(limit):
    h = [Q(0)]
    H = Q(0)
    D = 1
    g = 0
    mixed_lcm = 1
    odd_mixed = 1
    for n in range(1,limit+1):
        H += Q(1,n)
        h.append(H-Q(1,2*n))
        B = lcm(D,n)
        g *= B//D
        D = B
        factors = [p**j for p,j in factorint(n).items()]
        y = n*(h[n]-sum(h[a] for a in factors)+(len(factors)-1)*h[1])
        assert (2*D*y).denominator == 1
        g = gcd(g,int(2*D*y))
        if len(factors)>=2:
            mixed_lcm = D
            if n%2:
                odd_mixed = n
        if n>=32:
            predicted = (mixed_lcm//(mixed_lcm & -mixed_lcm))<<(odd_mixed.bit_length()-1)
            assert 2*D == g*predicted,(n,g,2*D//predicted)
    print('grid checked',32,limit)
    assert -(h[1]-2*h[2]+h[4])==Q(1,24)


if __name__=='__main__':
    S,c=sharp({2:8,3:5,5:3,7:2,11:1})
    print('mass',S,'degree',max(c)-1)
    grid(1024)
