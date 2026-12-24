from gamma_gregory_precondition import basis
from flint import fmpz_mat, arb, ctx
from sympy import Poly, Symbol
import numpy as np
from scipy.optimize import linprog

def run(n):
    F,Z,S,C=basis(n,False)
    ctx.prec=n*6
    B=np.array(F.tolist(),dtype=float)/4**n
    B[:,1:]*=2
    norms=np.abs(B).sum(axis=1)
    x=np.cos(np.pi*(np.arange(8*n)+.5)/(8*n))
    M=np.polynomial.chebyshev.chebvander(x,n)@(B/norms[:,None]).T
    winner=None
    for d in range(len(norms)-1,2,-4):
        I=np.argsort(norms)[:d]
        if not any(Z[int(i),0] for i in I): break
        A=M[:,I]
        A=A/np.maximum(1e-14,np.abs(A).sum(axis=1))[:,None]
        res=linprog([0]*d+[-1],A_ub=np.column_stack((-A,np.ones(len(x)))),b_ub=np.zeros(len(x)),bounds=(-1,1))
        if not res.success or res.fun>=-1e-8: continue
        for k in range(15):
            y=[0]*len(norms)
            for j,i in enumerate(I):
                y[i]=round(res.x[j]*max(norms[I])/norms[i]*2**k)
            T=fmpz_mat([y])
            l=int((T*Z)[0,0])
            if not l: continue
            f=(T*F).tolist()[0]
            b=int(2*sum(map(abs,f))-abs(f[0]))/4**n
            if b>=1 or (winner and b>=winner[0]): break
            row=list(map(int,(T*C).tolist()[0]))
            p=Poly.from_list(row[::-1],gens=Symbol('x'))
            if any(l0<0 and m%2 for (l0,h),m in p.intervals(sup=0)): continue
            s=int((T*S)[0,0])
            winner=b,l,s,(arb.const_euler()*l+s).str(6),row
            if b<1e-12: return winner
            break
    return winner
if __name__=='__main__':
    import sys
    for arg in sys.argv[1:]:
        print(arg,run(int(arg)),flush=True)
