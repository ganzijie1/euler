"""Rational nonnegative certificates for the two log moment construction."""
from math import comb
from fractions import Fraction as F
from sympy import primerange, Matrix
from scipy.optimize import linprog
import numpy as np

def val(j,p):
    e=0
    while j%p==0:
        j//=p
        e+=1
    return e

def column(n,kind,r,i,s):
    # X^i (1-X)^s times a positive pair
    p=[F(0)]*n
    q=p.copy()
    def add(a,u,v,c):
        for j in range(v+1):
            a[u+j]+=c*(-1)**j*comb(v,j)
    if kind in (5,6):
        H=[F(0)]
        for k in range(1,r+1):
            H.append(H[-1]+F(1,k))
        for k in range(r+1):
            u=comb(r,k)**2
            v=2*u*(H[r-k]-H[k])
            add(p,i+k,s,-v if kind==5 else u+k*v)
            add(q,i+k,s,2*u if kind==5 else -2*k*u)
    elif kind==4:
        # Symmetric sum of fourth powers of Dirichlet sine ratios.
        d=r
        from sympy import symbols, chebyshevt, Poly
        u=symbols('u')
        tri=lambda k:max(0,d-abs(k))
        C=lambda k:sum(tri(j)*tri(j-k) for j in range(1-d,d))
        expr=C(0)+2*sum(C(k)*chebyshevt(k,2*u-1)*chebyshevt(k,F(i,s)) for k in range(1,2*d-1))
        for j,z in enumerate(Poly(expr,u).all_coeffs()[::-1]):
            p[j]=F(z)
    elif kind<=1:
        add([p,q][kind],i,s,1)
    elif kind==2:
        add(q,i,s,2)
        for j in range(1,r+1):
            add(p,i,s+j,F(-1,j))
    else:
        add(q,i+1,s,-2)
        for j in range(1,r+1):
            add(p,i+1,s+j,F(1,j))
        add(p,i,s+r+1,F(1,r+1))
    c=[[z/F(j**(m+1)) for j,z in enumerate(v,1)] for m,v in enumerate((p,q),1)]
    A=[sum(v) for v in c]
    B=[sum(j*z/m for j,z in enumerate(v,1)) for m,v in enumerate(c,1)]
    a=A[0]+F(3,2)*A[1]-B[1]
    b=sum(B)-sum(A)
    logs=[sum((j-m)*val(j,t)*z for j,z in enumerate(v,1)) for m,v in enumerate(c,1) for t in primerange(2,n+1)]
    return [a,b]+logs

def tags(n):
    for kind in range(4):
        for r in ([0] if kind<2 else range(1,n-(kind==3))):
            deg=n-1-(r if kind==2 else r+1 if kind==3 else 0)
            for i in range(deg+1):
                yield kind,r,i,deg-i

def solve(n,jackson=False):
    T=list(tags(n))
    if jackson:
        T.extend((4,r,i,8) for r in range(2,(n+1)//2+1) for i in range(-8,9))
    data=[column(n,*t) for t in T]
    M=np.array(data,dtype=float).T
    scales=np.maximum(abs(M[0]),abs(M[1]))
    M/=scales
    A=M[1:].copy()
    A/=np.maximum(1e-50,np.max(abs(A),axis=1))[:,None]
    for sign in [1,-1]:
        b=[sign]+[0]*(len(A)-1)
        lp=linprog(M[0],A_eq=A,b_eq=b,method='highs-ds')
        if not lp.success:
            print(n,sign,lp.message)
            continue
        idx=np.where(lp.x>1e-11)[0]
        R=Matrix([data[j][1:] for j in idx]).T
        try:
            z,pars=R.gauss_jordan_solve(Matrix(b))
            assert not pars and min(z)>=0 and R*z==Matrix(b)
        except (ValueError,AssertionError):
            print(n,sign,'unstable',lp.fun)
            continue
        out=-sign*sum(z[k]*data[j][0] for k,j in enumerate(idx))
        print(n,sign,float(out),len(idx),sum(T[j][0]==4 for j in idx))
        if n<=6:
            print([(T[j],str(z[k])) for k,j in enumerate(idx)])

if __name__=='__main__':
    for n in [4,5,6,8,10,12,16,20]:
        solve(n)
