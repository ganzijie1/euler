"""Exact beta-weighted kernel bounds after removing the common content."""
from math import comb, gcd, lcm, log
from flint import fmpz_mat
from notes.gamma_sondow_mass import matrix
from notes.gamma_laguerre_interval import dyadic


def kernel(n, s, r, moment=True):
    d = lcm(*range(1, 2*n+r+1))
    B = fmpz_mat([row[:-1] for row in matrix(n,s,r,moment)])
    k = B.rank()
    assert k < B.nrows()
    weights = []
    harmonic = [0]
    for i in range(1,2*n+r+1):
        harmonic.append(harmonic[-1]+d//i)
    A = []
    for h in range(s,r+1):
        q = n*comb(2*n+h,n)
        assert d%q == 0
        weights.append((d//q)**2)
        A.append(sum(comb(n,i)**2*harmonic[n+h+i] for i in range(n+1)))
    size = B.nrows()
    scale = d**4
    aug = fmpz_mat([[w*int(i==j) for j in range(size)]+[scale*x for x in row]
                    for i,(w,row) in enumerate(zip(weights,B.tolist()))])
    reduced = aug.lll()
    L = fmpz_mat([row[:size] for row in reduced.tolist() if not any(row[size:])])
    assert L.nrows()==size-k
    R = fmpz_mat([[x//w for x,w in zip(row,weights)] for row in L.tolist()])
    assert (R*B).is_zero()
    assert all(x*w==y for row,v in zip(R.tolist(),L.tolist())
               for x,w,y in zip(row,weights,v))
    sat = R.transpose().hnf()
    assert all(sat[i,j]==int(i==j) for i in range(sat.nrows()) for j in range(sat.ncols()))
    return d,A,R,L


def bounds(n, s, r, moment=True):
    d,A,R,L = kernel(n,s,r,moment)
    content = 0
    candidates = []
    for row,v in zip(R.tolist(),L.tolist()):
        c = list(map(int,row))
        a = d*comb(2*n,n)*sum(c)
        b = sum(x*y for x,y in zip(c,A))
        content = gcd(content,a,b)
        if a:
            candidates.append((sum(map(abs,map(int,v))),gcd(a,b)))
            x,g = candidates[-1]
            if x < d*g:
                lo,hi = dyadic(6)
                assert (a*lo-b)*(a*hi-b)>0
                assert max(abs(a*lo-b),abs(a*hi-b))*d < x
                print("certified",n,r,a//g,b//g,x/(d*g),flush=True)
    assert candidates
    gram = (L*L.transpose()).tolist()
    prev = 1
    ratios = []
    for i in range(1,len(gram)+1):
        det = int(fmpz_mat([row[:i] for row in gram[:i]]).det())
        ratios.append((det,prev*(d*content)**2))
        prev = det
    lower = min((log(x)-log(y))/(2*n) for x,y in ratios)
    upper = (log(min(x for x,g in candidates))-log(d*content))/n
    individual = min((log(x)-log(d*g))/n for x,g in candidates)
    return len(gram),lower,upper,individual,all(x>y for x,y in ratios)


if __name__ == '__main__':
    for n in (12,16,20):
        for r in (2*n, 5*n//2, 3*n):
            print(n,r,bounds(n,0,r),flush=True)
