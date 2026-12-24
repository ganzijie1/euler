"""Check the local symmetric tensor basis and exclusions at large primes."""
from itertools import combinations_with_replacement,product
from math import comb,prod
from collections import defaultdict
from sympy import nextprime,Matrix
from check_gamma_cubic_square import Z


def Y(n,F):
    w=defaultdict(int)
    for j in range(F+1):
        for i,t in Z(n-2*j).items():
            w[i]+=(-1)**j*comb(F,j)*t
    return [(i,t) for i,t in w.items() if t]


def verify(h,F):
    C=h*(2*F+2)+1
    B=2*h*h+1
    A=[C*B**i for i in range(h+1)]
    n=10000*A[-1]**2
    T=2*n+2
    shifts=A+[-(h-1)*i for i in A]
    vectors={a:Y(n+a,F) for a in shifts}
    primes=[int(nextprime(T**h-(2*j+1)*T**(h-1))) for j in range(h)]
    coeff=[[] for _ in primes]
    count=0
    for terms in combinations_with_replacement(shifts,h):
        totals=[0]*h
        for indices in product(*(vectors[t] for t in terms)):
            v=prod(i for i,c in indices)
            if v<min(primes):
                continue
            assert v<2*min(primes)
            c=prod(c for i,c in indices)
            for j,p in enumerate(primes):
                if v>p:
                    totals[j]+=c
        for j,p in enumerate(primes):
            assert bool(totals[j]%p)==(sum(terms)==0)
            if not sum(terms):
                coeff[j].append((A.index(terms[0]),h*totals[j]))
            count+=1
    for p,rows in zip(primes,coeff):
        mat=Matrix([[c*i**j for j in range(h+1)] for i,c in rows])
        assert mat.shape==(h+1,h+1) and mat.det()%p
    return count


if __name__=='__main__':
    for h in (2,3):
        print(h,verify(h,3),flush=True)
