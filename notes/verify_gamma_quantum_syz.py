from verify_gamma_quantum_stair import *
from sympy import zeros, lcm
def search(bound,delta,verbose=False):
    P=(step(delta)*(h+1)**(2*delta)).applyfunc(cancel)
    c=[j**i*h**(n-i) for n in range(bound+1) for i in range(n+1)]
    forms=[]
    for col in range(6):
        for a in c:
            forms.append((a*P[:,col]) if col<3 else -(h+1)**(2*delta)*a*Matrix.eye(3)[:,col-3])
    matrices=[{(i,u):cc for i,z in enumerate(f) for u,cc in SPoly(z,j,h).terms() if cc} for f in forms]
    keys=set().union(*matrices)
    ns=Matrix([[d.get(k,0) for d in matrices] for k in keys]).nullspace()
    sol=Matrix.hstack(*[(Matrix(6,len(c),t)*Matrix(c)).applyfunc(factor) for t in ns]) if ns else zeros(6,0)
    if ns:
        cols=sol.subs({j:37,h:22}).rref()[1]
        if len(cols)==3:
            assert bound==2
            L=(4*sol[:3,cols]).applyfunc(cancel)
            U=(4*sol[3:,cols]).applyfunc(cancel)
            assert (P*L-(h+1)**(2*delta)*U).applyfunc(cancel)==zeros(3)
            assert factor(L.det()+16*(h+1)*(h+3-2*delta))==0
            bound=max(sum(abs(v) for v in SPoly(a,j,h,domain='ZZ').coeffs()) for a in [*U,*L])
            print(delta,factor(L.det()),factor(U.det()),bound)
            assert bound<=100
            if verbose:
                print(sol.shape,L,U)
            return L,U
if __name__=='__main__':
    for delta in [0,1]:
        assert not search(1,delta)
        assert search(2,delta,True)
