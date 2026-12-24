"""Exact consistency checks for the leading terms in the mixed-order proof."""
from fractions import Fraction as Q
from math import factorial as fact
from itertools import combinations
from sympy import symbols, Poly, QQ


def test(nmax):
    x=symbols('x')
    A=[Poly(1,x,domain=QQ)]
    for i in range(1,nmax+1):
        # H_i specialised at T=1, fixed rational higher log-series terms.
        j=Poly(x,x,domain=QQ)*A[-1]
        for r in range(2,i+1):
            j+=A[i-r]*Q(r,2 if r==2 else r+1)
        A.append(j.mul_ground(Q(1,i)))
        assert A[i].LC()==Q(1,fact(i)) and A[i].diff()==A[i-1]
    signatures={}
    for n,m in combinations(range(1,nmax+1),2):
        if m<3:
            continue
        B=A[m-1]*A[n-1]
        for k in (2,3):
            t=A[m-k]*A[n-1]
            if n>=k:
                t-=A[n-k]*A[m-1]
            if k==2:
                t=t.mul_ground(Q(1,2))
            assert t.degree()==B.degree()+1-k
            assert t.LC()/B.LC()==(Q(m-n,2) if k==2 else (m-n)*(m+n-3))
        sig=(m-(m%2==0),Q(m-n,(m+n-3)**2))
        assert sig not in signatures
        signatures[sig]=(n,m)
    return len(signatures)


if __name__=='__main__':
    print(test(22))
