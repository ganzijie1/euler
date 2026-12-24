"""Lift ten prescribed residues to the integer Jacobi lattice."""
from fractions import Fraction as F
from math import comb
from flint import nmod_mat
from check_gamma_smooth_lattice import test


def lift(p):
    h = p-1
    basis = test(h,p,4*p,2*p,return_basis=True)
    diff = [(-1)**j*comb(h,j) for j in range(h+1)]
    def residues(w):
        z = [0]*(3*p+1)
        for s,x in enumerate(w):
            for j,d in enumerate(diff):
                z[s+j] += x*d
        c = [v*comb(p+i+h-1,h) for i,v in enumerate(z)]
        assert all(x%p==0 for x in c)
        return [(x//p)%p for x in c]
    T = nmod_mat([residues(row[-1]) for row in basis],p).transpose()
    targets = []
    for t in range(1,p//6+1):
        u = [0]*(3*p+1)
        for n,v in zip((p,2*p,3*p,4*p,2*(p+t),3*(p+t),p+2*t,3*(p+2*t),p+3*t,2*(p+3*t)),
                       (-1,5,-6,2,-18,18,12,-12,-9,9)):
            u[n-p] = v%p
        targets.append(u)
    M = nmod_mat([a+list(b) for a,b in zip(T.tolist(),zip(*targets))],p)
    R,r = M.rref()
    assert r==len(basis)
    sols = []
    for i,u in enumerate(targets):
        weights = [(int(R[j,r+i])+p//2)%p-p//2 for j in range(r)]
        def combine(values):
            return sum(x*y for x,y in zip(weights,values))
        w = [combine(v) for v in zip(*(row[-1] for row in basis))]
        A = combine(row[2] for row in basis)
        S = sum(w)
        assert residues(w)==u and S%(p*p)==0 and (6*A-1)%p==0
        B = sum(F(abs(v),(s+h)*comb(s+h-1,h)) for s,v in enumerate(w,p))
        sols.append((B,i+1,S,A,w))
    best = min(sols)
    print(p,r,float(max(row[0] for row in basis)),float(best[0]),*best[1:4],flush=True)
    return best


if __name__ == '__main__':
    for p in (11,13,17,19,23,29,31,37,41,43):
        lift(p)
