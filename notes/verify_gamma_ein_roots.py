"""Check the derivative formula and recovery of the projected ratio over Q."""
from fractions import Fraction as F
from math import comb, factorial as fac, log
from verify_gamma_ein_six import A,B,s
from verify_gamma_ein_branch import values


def slope(n,k):
    m=n-k
    a=sum(F(fac(j-1)*fac(m),fac(j-k)*fac(n-j)*2**(j-k)*fac(2*j)) for j in range(k,n+1))
    b=sum(F(comb(m,l)*(-1)**l,2**l*(l+k)) for l in range(m+1))
    return (a+(-1)**(k-1)*b)/2**(k-1)


def delta(a,n,k):
    return sum((-1)**j*comb(k,j)*a[n-j] for j in range(k+1))


def verify(n,k,a,b):
    M=s.eye(7)
    obs=[]
    for j in range(k+21):
        obs.append(M[0,1:])
        t=n-j
        M=2*A.inv()*(t*s.eye(7)-B)*M/t
    rows=[]
    for i in range(21):
        t=n-i
        p=sum(((-1)**j*comb(k,j)*obs[i+j] for j in range(k+1)),s.zeros(1,6))
        y=delta(a,t,k)
        z=delta(b,t,k)-y
        assert z==slope(t,k) and z
        r=-y/z
        rows.append(p.row_join(p[:,:3]*s.Rational(r)))
    mat=s.Matrix.vstack(*rows)
    basis=mat.nullspace()
    c=lambda j:sum(comb(2*j,2*i)*fac(2*i)//fac(i) for i in range(j+1))
    rat=2*n-s.Rational(4*n*(2*n-1)*c(n-1),c(n))
    assert any(any(u[6:]) for u in basis)
    for u in basis:
        if any(u[6:]):
            assert u[4]/u[3]==rat
    return mat.rank()


if __name__=='__main__':
    a=values(150,F(0))
    b=values(150,F(1))
    for n in [48,80,100,150]:
        for k in [1,2,3,5,8]:
            rank=verify(n,k,a,b)
            r=-delta(a,n,k)/slope(n,k)
            print(n,k,rank,round(log(r.denominator)/(n*log(n)),3))
