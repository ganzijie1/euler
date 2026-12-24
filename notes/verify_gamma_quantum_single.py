from verify_gamma_quantum_grid import *
from itertools import product
W=Matrix([[0,0,1],[0,-1,-h-j],[1,-1,-2*h]])
C=(W.inv()*down(j,h-1)*W.subs(h,h-1)).applyfunc(cancel)
assert C==Matrix([[0,0,h*h],[1,0,1-(h+j)**2-2*h],[0,1,2*(h+j)]]).applyfunc(cancel)
V=(W.inv()*step(0)*W.subs(j,j+1)).applyfunc(cancel)
assert V==Matrix([[(h+j+1)**2,h*h,h*h],[-2*h-2*j-1,1-2*h,2-2*h*j-4*h-j*j],[1,1,2*j+3]]).applyfunc(cancel)
T=[V,(V*C.subs({j:j+1,h:h+1}).inv()).applyfunc(cancel)]
for a,b in product(range(2),repeat=2):
    A=T[a]
    B=T[b].subs({j:j+1,h:h+a})
    U=Matrix.hstack(eye(3)[:,0],A[:,0],(A*B[:,0]).applyfunc(cancel))
    det=factor(U.det())
    assert all(v>0 for t in det.as_numer_denom() for v in SPoly(t,j,h).coeffs())
    for c in range(2):
        D=T[c].subs({j:j+2,h:h+a+b})
        X=Matrix.hstack(U,(A*B*D[:,0]).applyfunc(cancel))
        from sympy import lcm,gcd
        v=[cancel((-1)**i*X[:,[k for k in range(4) if k!=i]].det()) for i in range(4)]
        denom=lcm([q.as_numer_denom()[1] for q in v])
        v=[cancel(q*denom) for q in v]
        div=gcd(gcd(v[0],v[1]),gcd(v[2],v[3]))
        z=Matrix([cancel(q/div) for q in v])
        assert (X*z).applyfunc(cancel)==zeros(3,1)
        print(a,b,c,[SPoly(q,j,h,domain='ZZ').total_degree() for q in z],flush=True)

