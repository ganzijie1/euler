"""Look for a positive error polynomial in the integral log-free lattice."""
from math import comb, cos, pi
import numpy as np
from scipy.optimize import linprog
from gamma_jacobi_log import search


def positive(c,depth=20):
    if min(c)>=0:
        return 1
    if depth==0 or c[0]<0 or c[-1]<0:
        return 0
    # Split the homogeneous polynomial at equal arguments.
    def half(coeff):
        return [2**i*sum(comb(k,i)*coeff[k] for k in range(i,len(c)))
                for i in range(len(c))]
    left=positive(half(c),depth-1)
    if not left:
        return 0
    right=positive(half(c[::-1]),depth-1)
    return left+right if right else 0


def solve(p):
    h=(p-3)//8
    basis=search(p,True,h,p-h,graph=True)
    d=p-2*h
    polynomials=[[(-1)**(h+i)*w for i,w in enumerate(row)]
                 for b,s,a,row in basis]
    n=len(basis)
    grid=12*d
    mat=[]
    for k in range(grid+1):
        t=round(100000*(1-cos(pi*k/grid)))
        v=[t**i*(200000-t)**(d-i) for i in range(d+1)]
        line=[sum(a*b for a,b in zip(v,c)) for c in polynomials]
        scale=max(map(abs,line))
        mat.append([x/scale for x in line])
    result=linprog([0]*n+[-1],A_ub=np.column_stack((-np.array(mat),np.ones(len(mat)))),
                   b_ub=np.zeros(len(mat)),bounds=[(-1,1)]*n+[(0,None)])
    assert result.success
    for size in [1,2,4,8,16,32,64,128,512,1024,4096,65536]:
        mult=[round(x*size) for x in result.x[:-1]]
        c=[sum(a*b for a,b in zip(mult,col)) for col in zip(*polynomials)]
        if any(c) and (leaves:=positive(c)):
            bound=sum(abs(a)*row[0] for a,row in zip(mult,basis))
            s=sum(a*row[1] for a,row in zip(mult,basis))
            A=sum(a*row[2] for a,row in zip(mult,basis))
            assert A.denominator==1 and (bound>=p+1 or s!=0)
            print(p,n,round(-result.fun,6),size,leaves,float(bound),flush=True)
            return c,s,int(A),bound
    print(p,n,round(-result.fun,6),'no certificate',flush=True)


if __name__=='__main__':
    for p in [29,43,61,83,101,127]:
        solve(p)
