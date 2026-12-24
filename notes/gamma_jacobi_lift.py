"""Nearest plane for the prime degree elevation problem, with exact checks."""
from fractions import Fraction as Q
from math import comb
from flint import fmpz_mat, fmpz_poly
from gamma_jacobi_log import search, valuation, primerange


def certificate(p):
    n = p-1
    assert p>=5 and p in primerange(p,p+1)
    rows = search(n,True,1,n-1,graph=True)
    mat = fmpz_mat([v[-1] for v in rows])
    factors = fmpz_mat([list((fmpz_poly([1,1])**(2*m)*
                           fmpz_poly([1,-1])**(2*(n-m))).coeffs())[:n+1]
                        for m in range(1,n)])
    # Coefficients for the constant polynomial P=1, excluding its endpoints.
    start = fmpz_mat([[(-1)**m*(comb(p,m+1)//p) for m in range(1,n)]])
    modes = mat*factors
    rhs = start*factors
    gram = modes*modes.transpose()
    co = gram.solve(modes*rhs.transpose())
    ix = fmpz_mat([[round(Q(int(t.p), int(t.q))) for t in co.entries()]])
    short = start-ix*mat
    terms = list(map(int,(short*factors).entries()))
    upper = Q(2*sum(map(abs,terms))-abs(terms[-1]),4**n)
    w = [p]+[p*int(t) for t in short.entries()]+[1]
    c = [sum(w[m]*(-1)**j*comb(m,j)*comb(n+m-j,m) for m in range(j,n+1))
         for j in range(n+1)][::-1]
    s = sum(w)
    a = sum(Q(sum(c[j:]),j) for j in range(1,p))
    for ell in primerange(2,p+1):
        assert not sum(z*valuation(j+1,ell) for j,z in enumerate(c))
    assert a.denominator == 1 and a%p==0 and s%p==1
    assert sum(c)==s and c[0]==1 and c[-1]==0
    elevated = [Q((p+1+j)*x-j*y,p) for j,(x,y) in enumerate(zip(w+[0],[0]+w))]
    assert all(v.denominator==1 for v in elevated)
    return upper,s,int(a),w


if __name__=='__main__':
    for p in (29,31,37,41,43,47,53,59,61):
        u,s,a,w=certificate(p)
        print(p,float(u),s,a,flush=True)
