"""Find and certify signed bounds using Taylor inequalities on two half-lines."""
from fractions import Fraction as Q
from math import factorial
import numpy as np
from scipy.optimize import linprog

def harmonic(j):
    return sum((Q(1,i) for i in range(1,j+1)),Q(0))

def search(N,L,sign,K=600):
    # Integral of P = sum a_j + b_j H_j - sign*gamma, where sum b_j=sign.
    n=np.arange(K+1,dtype=float)[:,None]
    j=np.arange(N+1)[None,:]
    F=np.asarray([1/factorial(i) for i in range(N+1)])
    blocks=[]
    for direction in (1,-1):
        y=L+(j if direction==1 else N-j)
        base=(y/(L+N))**n*F
        block=np.hstack((base,direction*n*base/y))
        blocks.append(block)
    M=np.vstack(blocks)
    M/=abs(M).max(axis=1)[:,None]
    c=np.r_[np.ones(N+1),[float(harmonic(jj)) for jj in range(N+1)]]
    eq=np.r_[np.zeros(N+1),np.ones(N+1)]
    bounds=[(None,None)]*(N+1)+[(0,0)]+[(None,None)]*(N-1)+[(0,0)]
    result=linprog(c,A_ub=-M,b_ub=np.full(len(M),-1e-8),A_eq=eq[None,:],
                   b_eq=[sign],bounds=bounds,method="highs",
                   options={"primal_feasibility_tolerance":1e-10,"dual_feasibility_tolerance":1e-10})
    if not result.success:
        return None
    scale=10**10
    a,b=np.split(result.x,2)
    a=[Q(round(x*scale),scale) for x in a]
    b=[Q(round(x*scale),scale) for x in b]
    b[1]+=sign-sum(b)
    return a,b

def integral(a,b):
    return sum(x+harmonic(j)*y for j,(x,y) in enumerate(zip(a,b)))

def verify(a,b,L,K=600):
    N=len(a)-1
    assert not b[0] and not b[-1] and abs(sum(b))==1
    for direction in (1,-1):
        terms=[(x/factorial(j),direction*y/factorial(j),L+(j if direction==1 else N-j))
               for j,(x,y) in enumerate(zip(a,b))]
        lead=terms[-1 if direction==1 else 0][0]
        if lead<=0:
            return False
        for n in range(K+1):
            if sum((x+y*Q(n,r))*r**n for x,y,r in terms)<=0:
                return False
        # The absolute contribution divided by (L+N)^n is decreasing beyond K.
        if K<L+N or sum((abs(x)+abs(y)*Q(K,r))*r**K for x,y,r in terms if r<L+N)>=lead*(L+N)**K:
            return False
    return True

if __name__=="__main__":
    for N in (4,6,8,10):
        for L in (1,5,20):
            for sign in (1,-1):
                data=search(N,L,sign)
                if data:
                    print(N,L,sign,float(integral(*data)),verify(*data,L))
