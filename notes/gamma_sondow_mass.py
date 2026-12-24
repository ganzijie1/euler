"""Compute the positive generator of the mass image, or zero for a trivial image."""
from math import comb, lcm, log
from flint import fmpz_mat, nmod_mat
from sympy import factorint
from notes.gamma_sondow_mixed import pair


def matrix(n,s,r,moment):
    d = lcm(*range(1,2*n+r+1))
    _,W = pair(n,d)
    factors = [factorint(k) for k in range(n+s+1,2*n+r+1)]
    primes = sorted(set().union(*factors))
    rows = []
    z = 0
    for h in range(s,r+1):
        row = dict.fromkeys(primes,0)
        for j,w in enumerate(W):
            for p,e in factors[h-s+j].items():
                row[p] += e*w
        if h>s:
            q = (n+h)*comb(2*n+h,n)
            assert d%q == 0
            z += (d//q)**2
        rows.append(list(row.values())+([z] if moment else [])+[1])
    return rows


def mass(n,s,r,moment):
    H = fmpz_mat(matrix(n,s,r,moment)).hnf()
    for i in range(H.nrows()):
        if H[i,H.ncols()-1] and all(not H[i,j] for j in range(H.ncols()-1)):
            return int(H[i,H.ncols()-1])
    return 0


def certify(n,width):
    s = n-width//2
    rows = matrix(n,s,s+width,True)
    p = 1000000007
    if nmod_mat(rows,p).rank()==len(rows[0]):
        return 1
    if nmod_mat([row[:-1] for row in rows],p).rank()==len(rows):
        return -1
    return 0


def witness(n,width,bits=0):
    s = n-width//2
    rows = matrix(n,s,s+width,True)
    B = fmpz_mat([row[:-1] for row in rows])
    H,V = B.hnf(transform=True)
    k = H.rank()
    basis = fmpz_mat(V.tolist()[k:]).lll()
    assert (basis*B).is_zero() and basis.nrows()+B.rank()==B.nrows()
    # A primitive row lattice of full kernel rank is the entire integer kernel.
    saturation = basis.transpose().hnf()
    assert all(saturation[i,j]==int(i==j)
               for i in range(saturation.nrows()) for j in range(saturation.ncols()))
    gram = basis*basis.transpose()
    prev = 1
    lower = []
    for i in range(1,basis.nrows()+1):
        minor = int(fmpz_mat([row[:i] for row in gram.tolist()[:i]]).det())
        assert minor > prev*(1 << (2*bits))
        lower.append((log(minor)-log(prev))/(2*n))
        prev = minor
    c = min((list(map(int,c)) for c in basis.tolist() if sum(c)),
            key=lambda c:sum(map(abs,c)))
    return min(lower),log(sum(map(abs,c)))/n


if __name__ == '__main__':
    for n in (20,30,40,50,60,80,100,200,400):
        w = int(4*n/log(n))
        assert certify(n,w)==1
        if n<=50:
            print(n,w,witness(n,w,11*n),flush=True)
    for n in range(1,11):
        assert mass(n,0,2*n+5,False)==(1 if n<=6 else 343)
    for n in (20,30,40,50,60,80):
        width = int(3*n/log(n))
        s = n-width//2
        r = s+width
        a,b = (mass(n,s,r,t) for t in (False,True))
        assert not b or (a and b%a==0)
        print(n,width,*(round(log(v)/n,4) if v else None for v in (a,b)),flush=True)
