from math import lcm
from flint import fmpz_mat
from sympy import factorint,primerange
from scipy.optimize import linprog
import numpy as np


def run(N,s,a):
    A=max(1,N//7)
    J=2*lcm(*range(1,N+1))
    f=sum(J//i for i in range(1,N+1))-J//(2*N)
    v=[factorint(i) for i in range(A,N+1)]
    cons=[[u.get(p,0)-t.get(p,0) for t,u in zip(v,v[1:])]+[-s*v[-1].get(p,0)]
          for p in primerange(2,N+1)]
    cons.append([J//(2*i)+J//(2*i+2) for i in range(A,N)]+[a*J-s*f])
    rows=[r for r in cons if any(r)]
    n=N-A
    mat=np.array([r if r is not cons[-1] else [b*10**5/J for b in r] for r in rows],dtype=float)
    # Maximize the smallest prefix at fixed mass and harmonic projection.
    sol=linprog([0.]*n+[-1.],A_ub=np.column_stack((-np.eye(n),np.ones(n))),
                b_ub=np.zeros(n),A_eq=np.column_stack((mat[:,:n],np.zeros(len(rows)))),
                b_eq=-mat[:,n],bounds=(0,None))
    if not sol.success:
        return
    center=np.rint(sol.x[:-1]).astype(int)
    Z=10**15
    G=[[int(i==j) for j in range(n)]+[0]+[Z*r[i] for r in rows] for i in range(n)]
    G.append([-int(x) for x in center]+[10**8]+[Z*r[-1] for r in rows])
    for t in fmpz_mat(G).lll().tolist():
        if abs(t[n])!=10**8 or any(t[n+1:]):
            continue
        W=[int(c)+int(x)*int(t[n]//10**8) for x,c in zip(t[:n],center)]
        if min(W)<0:
            continue
        assert all(sum(b*w for b,w in zip(r,W))+r[-1]==0 for r in rows)
        w={i:u-t for i,t,u in zip(range(A,N+1),[0]+W,W+[s]) if u!=t}
        den=J*J
        inv=sum(z*(J//i)**2 for i,z in w.items())
        assert 0<inv
        print(N,s,a,min(W),inv/den,den**2>=N*inv**2,len(w),flush=True)
        return w


if __name__=='__main__':
    for s,a in [(7,4),(19,10),(26,15),(52,30),(123,71),(149,86),(272,157),(395,228)]:
        for N in range(8,180,4):
            w=run(N,s,a)
            if w:
                print(w,flush=True)
                break
