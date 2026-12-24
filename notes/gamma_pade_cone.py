"""Positive partial sums in a Binet Pade lattice, with exact verification."""
from fractions import Fraction as F
from math import lcm
from sympy import bernoulli, primerange, Matrix
from gamma_jacobi_log import valuation, short_kernel
from flint import fmpz_mat
from scipy.optimize import linprog
import numpy as np


def pade(r):
    moments=[abs(F(bernoulli(2*j+2)))/(2*j+2) for j in range(2*r+1)]
    if r:
        mat=Matrix([[moments[i+j] for j in range(r)] for i in range(r)])
        c=list(map(F,mat.inv()*Matrix([-moments[i+r] for i in range(r)])))+[F(1)]
    else:
        c=[F(1)]
    assert all(sum(a*moments[i+j] for j,a in enumerate(c))==0 for i in range(r))
    scale=lcm(*(a.denominator for a in c))
    coeff=[int(a*scale) for a in c]
    def at(s):
        z=-s*s
        D=sum(a*z**j for j,a in enumerate(coeff))
        P=-sum(a*sum(moments[j-i-1]*z**i for i in range(j))
               for j,a in enumerate(coeff))
        assert (-1)**r*D>=scale*s**(2*r)
        return abs(D),F(P,D)
    return at,moments[2*r],coeff


def search(r,L,M):
    at,mu,coeff=pade(r)
    ns=list(range(L,M+1))
    H=[F(0)]
    for i in range(1,M+1):
        H.append(H[-1]+F(1,i))
    D,P=zip(*(at(s) for s in ns))
    V=[H[s]-F(1,2*s)+a for s,a in zip(ns,P)]
    den=lcm(*((d*v).denominator for d,v in zip(D,V)))
    primes=list(primerange(2,M+1))
    data=[[d*valuation(s,p) for p in primes]+[int(den*d*v)%den]
          for s,d,v in zip(ns,D,V)]
    data.append([0]*len(primes)+[-den])
    kernel=short_kernel(fmpz_mat(data))
    basis=fmpz_mat([[int(a)*d for a,d in zip(w,D)] for w in kernel]).lll().tolist()
    columns=np.cumsum(np.array(basis,dtype=float),axis=1).T
    norms=np.max(abs(columns),axis=1)
    n=len(basis)
    result=linprog([0]*n+[-1],A_ub=np.column_stack((-columns/np.maximum(1,norms[:,None]),
                   (norms>0).astype(float))),b_ub=np.zeros(len(ns)),
                   bounds=[(-1,1)]*n+[(0,1)])
    assert result.success
    for k in range(50):
        xs=[round(2**k*x) for x in result.x[:-1]]
        w=[int(sum(t*x for t,x in zip(col,xs))) for col in zip(*basis)]
        S=sum(w)
        if S<=0 or min(sum(w[:j]) for j in range(1,len(w)+1))<0:
            continue
        A=sum(x*v for x,v in zip(w,V))
        assert A.denominator==1 and all(x%d==0 for x,d in zip(w,D))
        assert all(sum(x*valuation(s,p) for x,s in zip(w,ns))==0 for p in primes)
        bound=mu*sum(F(max(x,0),s**(4*r+2)) for s,x in zip(ns,w))
        print(r,L,M,S,int(A),float(bound),flush=True)
        return S,A,bound,w
    print(r,L,M,'not found',flush=True)


if __name__=='__main__':
    for r in range(5):
        print('Q',pade(r)[2],flush=True)
        for L in (8,16,24):
            search(r,L,4*L)
