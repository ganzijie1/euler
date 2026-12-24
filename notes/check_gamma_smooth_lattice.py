"""Exact short-lattice tests with forbidden large prime factors."""
from math import comb,lcm,gcd
from fractions import Fraction as F
from flint import fmpz_mat
from sympy import primerange, factorint
from gamma_jacobi_log import short_kernel


def test(h,L,N,y,return_basis=False):
    primes=list(primerange(2,y+1))
    factors={n:factorint(n) for n in range(L,N+1)}
    holes=[n for n in factors if max(factors[n])>y]
    D=lcm(*range(1,N+1))
    H=[0]
    for i in range(1,N+1):
        H.append(H[-1]+D//i)
    rows=[]
    scales=[]
    for s in range(L,N-h+1):
        coeff=[(-1)**i*comb(h,i)*comb(s+i+h-1,h) for i in range(h+1)]
        row=[sum(c*factors[s+i].get(p,0) for i,c in enumerate(coeff)) for p in primes]
        row.extend((-1)**(n-s)*comb(h,n-s) if s<=n<=s+h else 0 for n in holes)
        row.append(H[s+h-1]+H[h])
        rows.append(row)
        scales.append((s+h)*comb(s+h-1,h))
    rows.append([0]*(len(primes)+len(holes))+[-D])
    for j,col in enumerate(zip(*rows)):
        g=gcd(*col) or 1
        for row in rows:
            row[j]//=g
    mat=fmpz_mat(rows)
    ker=short_kernel(mat)
    assert ker
    items=[]
    for row in fmpz_mat(ker).lll().tolist():
        row=list(map(int,row))
        assert not any((fmpz_mat([row])*mat).entries())
        w=row[:-1]
        bound=sum(F(abs(u),q) for u,q in zip(w,scales))
        items.append((bound,sum(w),row[-1],max(map(abs,w)),w))
    items.sort()
    if return_basis:
        return items
    first=next((row for row in items if row[1] or row[2]),None)
    second=next((row for row in items if first and row[1]*first[2]!=row[2]*first[1]),None)
    assert first and second
    index=gcd(*(a[1]*b[2]-a[2]*b[1] for i,a in enumerate(items) for b in items[:i]))
    assert index>0
    fmt=lambda row: (float(row[0]),*row[1:4])
    print(h,L,N,y,len(holes),len(ker),index,gcd(*(a[1] for a in items)),fmt(first),fmt(second),flush=True)
    return [first[-1],second[-1]]


if __name__=='__main__':
    for h in (4,6,8,10,12):
        for y in (2*h,4*h,12*h):
            test(h,3*h,12*h,y)
