"""Exact integral tests for positive sums of consecutive Jacobi differences."""
from fractions import Fraction as Q
from math import comb, lcm
from sympy import primerange
from flint import fmpz_mat
from gamma_jacobi_log import valuation, short_kernel
from scipy.optimize import linprog
import numpy as np


def system(h,L,M):
    ns=list(range(L,M+1))
    ps=list(primerange(2,M+h+1))
    H=[Q(0)]
    for i in range(1,M+h):
        H.append(H[-1]+Q(1,i))
    den=lcm(*range(1,M+h))
    logs=[]
    for s in ns:
        w=[(-1)**i*comb(h,i)*comb(s+i+h-1,h) for i in range(h+1)]
        assert sum(w)==(-1)**h
        assert sum(t*H[s+i-1] for i,t in enumerate(w))==(-1)**h*(H[s+h-1]+H[h])
        logs.append([sum(t*valuation(s+i,p) for i,t in enumerate(w)) for p in ps])
    rows=[[x-y for x,y in zip(a,b)]+[(-den//(s+h))%den]
          for a,b,s in zip(logs,logs[1:],ns)]
    rows.append(logs[-1]+[int(den*(H[M+h-1]+H[h]))%den])
    rows.append([0]*len(ps)+[-den])
    return fmpz_mat(rows),H


def solve(h,L,M):
    matrix,H=system(h,L,M)
    ns=list(range(L,M+1))
    ker=short_kernel(matrix)
    if not ker:
        return
    basis=fmpz_mat([r[:-1] for r in ker]).lll().tolist()
    mat=np.array(basis,dtype=float).T
    n=len(basis)
    result=linprog([0]*n+[-1],A_ub=np.column_stack((-mat,np.max(np.abs(mat),axis=1))),
                  b_ub=np.zeros(len(ns)),bounds=[(-1,1)]*n+[(0,1)])
    if not result.success or -result.fun<1e-10:
        print(h,L,M,n,'no interior found',flush=True)
        return
    for k in range(40):
        mult=[round(2**k*t) for t in result.x[:-1]]
        w=[int(sum(t*a for t,a in zip(mult,col))) for col in zip(*basis)]
        if min(w)<0 or not w[-1]:
            continue
        A=w[-1]*(H[M+h-1]+H[h])-sum(Q(t,s+h) for t,s in zip(w[:-1],ns))
        vals=(fmpz_mat([w])*fmpz_mat(matrix.tolist()[:-1])).entries()
        assert not any(vals[:-1]) and A.denominator==1
        bound=sum(Q(t,(s+h)*comb(s+h-1,h)) for t,s in zip(w,ns))
        print(h,L,M,n,k,w[-1],int(A),float(bound),flush=True)
        return w,A,bound


if __name__=='__main__':
    for h in (1,2,3,4,6,8):
        for M in (40,70,100):
            solve(h,2*h,M)
