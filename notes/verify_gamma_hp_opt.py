"""Rational primal and dual certificates for discrete moment bounds."""
from flint import fmpq_mat as Mat, fmpq_poly as Poly
from math import factorial
from functools import lru_cache

def solve(d, sign):
    der = 1
    rhs, t, g = [], [], []
    f = [Poly([1])]
    for k in range(d+1):
        if k:
            der = k*der+(-1)**k
            f.append(f[-1]*Poly([1-k,1]))
        rhs.append(4*factorial(k)*der-2*f[k](1)-4*f[k](2))
        t.append(2*der**2)
        g.append(-2*f[k](0)-4*f[k](1)-7*f[k](2))
    b = Mat([rhs]).transpose()
    @lru_cache(None)
    def col(n):
        if n == -1: return t
        if n == -2: return g
        if n == 0: return [0]*d+[1]
        if n < -2: return [int(j==-n-3) for j in range(d+1)]
        return [h(n) for h in f]
    def inverse():
        return Mat([col(i) for i in base]).transpose().inv()
    base = [-1,-2]+[-3-j for j in range(2,d+1)]
    x = inverse()*b
    for j in range(2,d+1):
        if x[j,0]<0: col(base[j])[j] = -1
    grid = [0]+list(range(3,16*d*d+10))
    for phase in [1,2]:
        for step in range(5000):
            inv = inverse()
            x = inv*b
            assert all(x[j,0]>=0 for j in range(2,d+1))
            cost = [int(i<-2) if phase==1 else sign*int(i==-2) for i in base]
            row = Mat([cost])*inv
            P = -sum(row[0,j]*f[j] for j in range(d+1))
            p = P.numer()
            chosen = None
            score = 0
            for n in grid:
                v = p(n) if n else p[d]
                if v>=0: continue
                val = int(v)/(1+n/d)**d if n else int(v)*d**d
                if val<score:
                    chosen,score = n,val
            if chosen is None:
                assert min(base)>=-2
                assert p[d]>=0 and all(p(n)>=0 for n in grid[1:])
                break
            y = inv*Mat([col(chosen)]).transpose()
            _,idx = min((x[j,0]/y[j,0],j) for j in range(2,d+1) if y[j,0]>0)
            base[idx] = chosen
        else: raise ValueError('iteration limit')
    # Check the infinite part by a Taylor shift.
    assert all(c>=0 for c in p(Poly([grid[-1],1])).coeffs())
    assert sum(row[0,j]*t[j] for j in range(d+1))==0
    assert sum(row[0,j]*g[j] for j in range(d+1))==sign
    assert (row*b)[0,0]==sign*x[1,0]
    return x[1,0],sorted(base[2:])

if __name__=='__main__':
    for d in [*range(4,15),16,18,20]:
        for s in (1,-1):
            v,nodes = solve(d,s)
            print(d,s,v,nodes,flush=True)
