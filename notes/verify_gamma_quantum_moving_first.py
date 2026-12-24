from verify_gamma_quantum_moving_rank import test
from math import comb
from sympy import Matrix

p = 1009
r = 171
assert (8*r*r+r-11)%p==0


def corr(t,a,s):
    A = (a*t+16*t*t)%p
    C = (a*t+32*t*t)%p
    return ((2*s-s*s)*pow(A,-1,p)+s*C*pow(2*A*A,-1,p))%p


def det(t):
    rows = test(pow(t,-1,p),p,15,True)
    mat = []
    for s,c in enumerate(rows):
        factor = pow(r,2*s,p)*(1+t*(corr(r,1,s)-corr(1,3,s)))%p
        mat.append(c+[x*factor%p for x in c[:7]])
    return int(Matrix(mat).det(method="domain-ge"))%p


# Sum over s of (2s+1) is 225.
v = [det(t) for t in range(1,227)]
h = sum(pow(t,-1,p) for t in range(1,227))%p
w = [(-1)**i*comb(226,i+1)*a%p for i,a in enumerate(v)]
print(sum(w)%p,sum(a*(pow(i+1,-1,p)-h) for i,a in enumerate(w))%p)
