"""Exact checks for the shifted Legendre kernel and dyadic moment corrections."""
from fractions import Fraction as Q
from math import comb
from sympy import Matrix


def kernel(N):
    r=[Q(0)]*(N+4)
    for k in range(1,N+2):
        u=[(-1)**(k-j)*comb(k,j)*comb(k+j,j) for j in range(k+1)]
        scale=-Q(2*k+1,k*(k+1))*sum(j*(j-1)**2*u[j] for j in range(1,k+1))
        for j in range(1,k+1):
            r[j+1]+=scale*j*u[j]/(j+1)
            r[j+2]-=scale*j*u[j]/(j+2)
    assert sum(r)==sum(j*c for j,c in enumerate(r))==r[0]==r[1]==0
    assert all(sum(c/(j+n) for j,c in enumerate(r))==n for n in range(1,N+1))


def corrections(N):
    m=N+5
    n=64
    v=Matrix([Q(j+1,n**(m+N+1)) for j in range(N)])
    for step in range(12):
        a=Matrix(N,N,lambda j,i:Q(1,(m+j+1)*comb((i+1)*n+m+j+1,m+j+1)))
        sol=a.inv()*v
        v-=a*sol.applyfunc(lambda x:round(Q(x)))
        for j in range(N):
            assert 2*abs(v[j])<=sum(a.row(j))
        n*=2


if __name__=='__main__':
    for N in range(2,33):
        kernel(N)
    for N in range(2,9):
        corrections(N)
    print('exact kernels 2..32, dyadic corrections 2..8 x 12 passed')
