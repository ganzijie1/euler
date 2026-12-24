from verify_gamma_harmonicrank import local_coefficients
from math import prod,log
from flint import fmpz_mat
from sympy import primerange


def basis(X,r):
    primes=list(primerange(X,2*X+1))
    assert primes[0]>2*r+3
    R=prod(primes)
    mod=R**(2*r-1)
    row=[0]*(r-1)
    for q in primes:
        local=q**(2*r-1)
        coeffs=local_coefficients(q,r)
        mult=mod//local
        scale=mult*pow(mult,-1,local)
        row=[(a+b*scale)%mod for a,b in zip(row,coeffs)]
    M=fmpz_mat([[mod]+[0]*(r-1)]+[[a]+[int(i==j) for j in range(r-1)] for i,a in enumerate(row)])
    return R,M


def test(X,r):
    R,M=basis(X,r)
    B,U=M.lll(transform=True)
    assert U*M==B and abs(U.det())==1
    G=B*B.transpose()
    previous=1
    bound=10**100
    for i in range(1,r+1):
        gram=int(fmpz_mat([row[:i] for row in G.tolist()[:i]]).det())
        assert gram>0
        assert (25*gram)**r > previous**r*R**(4*r-2)
        bound=min(bound,(log(gram)-log(previous))/2)
        previous=gram
    assert previous==R**(4*r-2)
    print(X,r,'log R',round(log(R),2),'lower/X',round(bound/X,6),'lower/log R',round(bound/log(R),6),'upper/log R',round(log(int(G[0,0]))/(2*log(R)),6),flush=True)


if __name__=='__main__':
    for X in (100,200,500):
        for r in (2,4,6,8):
            test(X,r)
