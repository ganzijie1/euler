"""Exact divisibilities, using forward recurrences independently of the sum for U."""
from flint import fmpq, fmpz
from math import gcd, comb


def check(last):
    Q=[fmpz(1),fmpz(2)]
    P=[fmpq(0),fmpq(1)]
    H=[fmpq(0)]
    for j in range(1,last+1):
        H.append(H[-1]+fmpq(1,j))
        Q.append(2*(j+1)*Q[-1]-j*j*Q[-2])
        P.append(2*(j+1)*P[-1]-j*j*P[-2]+fmpq(2,j+1)-1)
    for k in range(last+1):
        for n in range(last+1-k):
            N=n+k
            u,v=Q[n],P[n]
            term=total=fmpz(1)
            for j in range(1,n+1):
                term*=N+1-j
                total+=comb(n,j)*term
            assert u==total and (2*H[N]*u-v).q==1
            d=(2*H[N]).q
            b=(v/u).q
            assert b%(d//gcd(d,u))==0 and d*u%b==0
        Q=[Q[j+1]-(j+k+1)*Q[j] for j in range(len(Q)-1)]
        P=[P[j+1]-(j+k+1)*P[j] for j in range(len(P)-1)]
    print((last+1)*(last+2)//2, 'exact checks')


check(150)
