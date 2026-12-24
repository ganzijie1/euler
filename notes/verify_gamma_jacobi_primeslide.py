"""Certify a lower bound in a larger rectangular lattice, using only interval and integer operations."""
from math import prod
from sympy import primerange
from flint import arb, ctx, fmpz
from verify_gamma_million import reduce_pair


def test(p):
    D=fmpz(prod(primerange(p-p//10+1,p+1)))
    n=p//3
    ctx.prec=3*p+500
    scale=fmpz(1)<<(2*n+400)
    h=(arb.const_euler()*D*scale).floor().unique_fmpz()
    assert h is not None
    whole,r=divmod(h,scale)
    a,b,c,d=reduce_pair(scale,r,n)
    # Two columns of a scaled approximation lattice with determinant scale.
    v=(b*(scale>>(2*n)),a*scale+b*r)
    w=(d*(scale>>(2*n)),c*scale+d*r)
    def dot(x,y):
        return x[0]*y[0]+x[1]*y[1]
    while True:
        if dot(v,v)>dot(w,w):
            v,w=w,v
        if 2*abs(dot(v,w))<=dot(v,v):
            break
        t=(2*dot(v,w)+dot(v,v))//(2*dot(v,v))
        w=(w[0]-t*v[0],w[1]-t*v[1])
    unit=scale>>n
    assert abs(v[0]*w[1]-w[0]*v[1])==unit*unit
    # For an original max norm R, approximating D*gamma by h/scale
    # produces Euclidean norm at most 2R after restoring the units.
    assert 1<<(2*n+1)<scale
    assert (dot(v,v)<<20)>4*unit*unit
    print(p,D.bit_length(),round(float(arb(dot(v,v)).sqrt()/unit/2),6),flush=True)


if __name__=='__main__':
    for p in [1009,10007,100003,1000003]:
        test(p)
