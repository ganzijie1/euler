"""Taylor coefficients of the parameter Wronskian from truncated fractions."""
from flint import fmpq_poly as P, fmpq as Q
from math import comb

x = P([0,1])

def mul(a,b):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a))]


def polys(p,r,n):
    N = p**r
    h = (N-1)//2
    c = [Q(1)]+[Q(0)]*n
    series = [[q] for q in c]
    for i in range(1,h+1):
        numerator = [Q((2*i-1)**2,4),Q((2*i-1)*N),Q(N*N)]+[Q(0)]*(n-2)
        denominator = [Q(1,i*i)*Q(-N,i)**k for k in range(n+1)]
        c = mul(c,mul(numerator,denominator))
        for row,q in zip(series,c):
            row.append(q)
    f = list(map(P,series))
    g = [q(P([1,-1])) for q in f]
    fg = mul(f,[q.derivative() for q in g])
    gf = mul(g,[q.derivative() for q in f])
    raw = [(-1)**h*P([0,1,-1])*(v-w)/p**(r+1) for v,w in zip(fg,gf)]
    return mul(raw,[Q((-2)**k*(k+1)) for k in range(n+1)])


def check(p,r,n=4):
    a,b = polys(p,r,n),polys(p,r+1,n)
    for k in range(n+1):
        for v in (b[k]-a[k](x**p)).coeffs():
            assert int(v.q)%p and int(v.p)%p**(r+k)==0
    diff = -2*p**(r+1)*b[0]+2*p**r*a[0](x**p)
    assert any(int(v.p)%p**(r+1) for v in diff.coeffs())


if __name__=="__main__":
    cases = [(3,1),(3,2),(3,3),(3,4),(5,1),(5,2),(7,1),(11,1),(13,1)]
    for p,r in cases:
        check(p,r)
    print(len(cases), "pairs through degree 4")
