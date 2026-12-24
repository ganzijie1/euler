"""Exact finite-window recovery for the two-step formula."""
from fractions import Fraction as F
from math import factorial,comb
import sympy as s


def values(r,n):
    x,y,z,h,j,p=-2*r,F(-2*r),0,F(1),0,F(1)
    a=[F(r*r)]
    for m in range(1,n+1):
        p=-p
        j=m*h/(2*m-1)
        h=j/(2*m)
        x=2*(p-h)/m
        z=(m*z-m*y/2-2*j)/(m-F(1,2))
        y=y+(-z/2+2*h-2)/m
        a.append(a[-1]+(x-y)/m)
    return a


def check(n,k,idx):
    a,b=values(0,n),values(1,n)
    mat=s.eye(5)
    w=[]
    for t in range(n,n-max(idx)-2*k,-1):
        q=s.Rational(1,t)
        w.append(s.Matrix([[-q,0,-2*q*q,0,2*q*q]])*mat)
        mat=s.Matrix([[1,q/2,-2*q,2*q,0],
                      [s.Rational(1,2),1-q/4,4-q,q,0],
                      [0,0,4*t-2,0,0],[0,0,0,1,0],[0,0,0,0,-1]])*mat
    rows=[]
    squares=[]
    for i in idx:
        p=sum(((-1)**j*comb(k-1,j)*(w[i+2*j]+w[i+2*j+1]) for j in range(k)),s.zeros(1,5))
        delta=lambda x:sum((-1)**j*comb(k,j)*x[n-i-2*j] for j in range(k+1))
        r=s.Rational(delta(a)/(delta(a)-delta(b)))
        rows.append(p.row_join(r*p[:,:2]))
        squares.append([p[j]*p[l] for j in range(2) for l in range(j,5)])
    sol=s.Matrix.vstack(*rows).nullspace()
    assert any(any(x[5:]) for x in sol)
    for x in sol:
        if any(x[5:]):
            assert x[2]/x[3]==s.Rational(factorial(n),factorial(2*n))
    return (len(sol),s.Matrix(squares).rank())


if __name__=='__main__':
    from verify_gamma_ein_branch import values as original
    for r in (F(0),F(1),F(7,13)):
        a=original(100,r)
        assert values(r,100)==[sum(comb(n,i)*2**i*(-1)**(n-i)*a[i] for i in range(n+1)) for n in range(101)]
    print('303 direct coefficient checks passed')
    for n in (80,120,200):
        for k in (1,2,4,7):
            print(n,k,check(n,k,range(0,18,2)),check(n,k,[0,2,6,10,12,16,24,32,40]))
