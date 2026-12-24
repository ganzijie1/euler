from math import gcd,lcm
from flint import fmpq
from sympy import primerange
from verify_gamma_sondow_integerpart import data


def check(n):
    t,A,F,N,G = data(n)
    K = A*N
    indices = set(range(4*n-1))
    for q in primerange(2,2*n*n+1):
        Q=q
        while Q*q<=2*n*n or Q<=4*n:
            Q *= q
        e = next(i for i in range(q%2,4*n,2) if G[i]%q)
        indices.add((Q-e-2)//2)
    num,den = 0,1
    for j in sorted(indices):
        x = sum(fmpq(a,j+1+i) for i,a in enumerate(K.coeffs()))
        x -= sum(fmpq(a,2*j+2+i) for i,a in enumerate(G.coeffs()))
        num = gcd(num,int(x.p))
        den = lcm(den,int(x.q))
    assert num==1 and den%lcm(*range(1,2*n*n+1))==0
    return len(indices)


if __name__ == "__main__":
    print(sum(check(n) for n in range(2,41)))
