"""Prime residue test with a centered harmonic sum and no moment equations."""
from fractions import Fraction as Q
from math import lcm, gcd
from flint import fmpz_mat
from sympy import primerange, isprime
from gamma_jacobi_log import short_kernel, valuation


def test(p,order=2):
    assert isprime(p) and p>5
    nodes=[s for s in range(p//4+1,p+2) if s!=p]
    logrows=[[valuation(s,r) for s in nodes] for r in primerange(2,p)]
    logrows=[row for row in logrows if any(row)]
    h=[Q(0)]
    for i in range(1,p+1):
        h.append(h[-1]+Q(1,i))
    corrections=(Q(1,12),Q(-1,120),Q(1,252),Q(-1,240),Q(1,132))
    values=[p*(h[s-1]+Q(1,2*s)+sum(c/s**(2*j)
            for j,c in enumerate(corrections[:order],1))) for s in nodes]
    den=lcm(*(v.denominator for v in values))
    assert den%p
    arow=[int(v*den)%den for v in values]
    rows=[list(row) for row in zip(*(logrows+[arow]))]
    rows.append([0]*len(logrows)+[-den])
    kernel = short_kernel(fmpz_mat(rows))
    basis=fmpz_mat([r[:-1] for r in kernel]).lll()
    found=[]
    for row in basis.tolist():
        w=list(map(int,row))
        if w[-1]%p==0:
            continue
        a=sum(t*v for t,v in zip(w,values))
        assert a.denominator==1 and a%p==w[-1]%p
        assert all(sum(x*y for x,y in zip(w,v))==0 for v in logrows)
        error=p*abs(corrections[order])*sum(Q(abs(t),s**(2*order+2))
                                             for t,s in zip(w,nodes))
        found.append((error,p*sum(w),int(a),w))
    assert found
    return len(kernel),len(found),min(found)


if __name__=='__main__':
    for p in (29,43,61,83,101,127):
        for j in (1,2):
            r,k,(bound,s,a,w)=test(p,j)
            print(p,j,r,k,max(map(abs,w)),float(bound),s,a,flush=True)
