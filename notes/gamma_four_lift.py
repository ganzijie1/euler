"""Construct an integral lift and check its error bound exactly."""
from math import comb,lcm,log2
from fractions import Fraction as F
from flint import fmpz_mat,nmod_mat
from sympy import primerange
from gamma_jacobi_log import short_kernel,valuation


def lift(p, optimize=False, wide=False, constant=False):
    h,L,N = p-1,p+1,6*p if wide else 5*p+1
    nodes = list(range(L,N+1))
    starts = list(range(L,N-h+1))
    H = [F(0)]
    for j in range(1,N):
        H.append(H[-1]+F(1,j))
    C = fmpz_mat([[(-1)**(t-s)*comb(h,t-s)*comb(t+h-1,h)
                 if 0 <= t-s <= h else 0 for t in nodes] for s in starts])
    logs = C*fmpz_mat([[valuation(t,ell) for ell in primerange(N+1)] for t in nodes])
    den = lcm(*range(1,N))
    A = [H[s+h-1]+H[h] for s in starts]
    extra = [j for j,t in enumerate(nodes) if t%p==1]
    rows = [row+[int(a*den)%den]+[int(C[i,j])%p for j in extra]
            for i,(row,a) in enumerate(zip(logs.tolist(),A))]
    for j,d in enumerate([den]+[p]*len(extra)):
        rows.append([0]*logs.ncols()+[d*int(k==j) for k in range(1+len(extra))])
    basis = fmpz_mat([row[:len(starts)] for row in short_kernel(fmpz_mat(rows))]).lll()
    size = len(starts)
    B = fmpz_mat([[comb(size-1-i,j) for j in range(size)] for i in range(size)])
    ds = [comb(N-1,h+j) for j in range(size)]
    if optimize:
        scalar = 2**N
        weighted = fmpz_mat([[int(a)*(scalar//d) for a,d in zip(row,ds)]
                             for row in (basis*B).tolist()])
        _,change = weighted.lll(transform=True)
        basis = change*basis
        norms = [sum(F(int(a),d)**2 for a,d in zip(row,ds))
                 for row in (basis*B).tolist()]
        assert basis.nrows()==len(starts)-logs.ncols()
        assert basis.rank()==len(norms)
        assert all(abs(int(n))==0 for n in (basis*logs).entries())
        assert all(sum(int(v)*a for v,a in zip(row,A)).denominator==1
                   for row in basis.tolist())
        print("rank test",p,N,len(norms),sum(x<=p**3 for x in norms),
              round(log2(max(norms))/2,2),flush=True)
        if constant:
            factor = lcm(*ds)
            Z = fmpz_mat([[int(a)*(factor//d) for a,d in zip(row,ds)]
                         for row in (basis*B).tolist()])
            grams = Z*Z.transpose()
            sol = grams.solve(Z*fmpz_mat(size,1,[factor]*size))
            w = fmpz_mat([[round(F(int(t.p),int(t.q))) for t in sol.entries()]])*basis
            result = [int(a)//comb(t+h-1,h) for a,t in zip((w*C).entries(),nodes)]
            return result
    qrows = [[int(a)//p%p for a in row] for row in (basis*C).tolist()]
    assert all(a%p==0 for a in (basis*C).entries())
    target = dict.fromkeys(nodes,0)
    for t,a in [(p+1,3),(2*p+1,-5),((3*p+1)//2,-4),((5*p+1)//2,6)]:
        target[t] -= a
        target[2*t] += a
    aug = nmod_mat([list(row)+[target[t]] for t,row in zip(nodes,zip(*qrows))],p)
    red,rank = aug.rref()
    assert rank == basis.nrows()
    assert all(red[i,i] == 1 for i in range(rank))
    coeff = [(int(red[i,rank])+p//2)%p-p//2 for i in range(rank)]
    w = fmpz_mat([coeff])*basis
    assert not any((w*logs).entries())
    assert all((c-p*target[t])%(p*p)==0 for t,c in zip(nodes,(w*C).entries()))
    weights = [int(a) for a in w.entries()]
    a = sum(v*y for v,y in zip(weights,A))
    assert a.denominator == 1 and (20*a+1)%p == 0
    x = sum(weights)
    assert x%(p*p)==0
    bound = sum(F(abs(v),9*h*(s+h)*comb(s+h-1,h)) for s,v in zip(starts,weights))
    b = [int(v) for v in (w*B).entries()]
    assert b[0]==x
    assert a==x*(H[N-1]+H[h])-sum(F(v,r*comb(N-1,r)) for r,v in enumerate(b) if r)
    beta = sum(F(abs(v),9*h*N*d) for v,d in zip(b,ds))
    assert beta<=bound
    print(p,rank,round(log2(max(map(abs,weights))),2),2*p,round(log2(bound),2),
          x!=0,round(log2(beta),2),flush=True)
    return weights,x,a,bound


if __name__=='__main__':
    for p in (11,13,17,19,23,29,31,37,41,53):
        lift(p)
