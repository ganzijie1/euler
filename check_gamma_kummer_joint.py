"""Exclude simultaneous approximations in a box by exact lattice coordinates."""
from flint import arb,ctx,fmpz_mat
from itertools import product


def check(p,m):
    assert m%3==0
    q = 2**m
    scale = 2**(3*m+20)
    radius = scale//2**(2*m//3)
    weight = radius//q
    values = [arb(p**i+1).digamma()+arb.const_euler() for i in (3*m,3*m+1)]
    approx = [int((x*scale).floor().unique_fmpz()) for x in values]
    orig = fmpz_mat([[weight,*approx],[0,scale,0],[0,0,scale]])
    base,transform = orig.lll(transform=True)
    assert base==transform*orig and abs(transform.det())==1
    inv = base.inv()
    limits = [radius,radius+q,radius+q]
    bounds = [int(sum(abs(inv[i,j])*limits[i] for i in range(3)).floor())
              for j in range(3)]
    for coeff in product(*(range(-b,b+1) for b in bounds)):
        a,b,c = [int(v) for v in (fmpz_mat([list(coeff)])*base).entries()]
        if not 0<a<=radius or max(abs(b),abs(c))>radius+q:
            continue
        d = a//weight
        errs = [abs(d*x-(d*x+arb(1)/2).floor()) for x in values]
        if max(errs)*scale<=radius:
            return False
        assert max(errs)*scale>radius
    return True


if __name__=='__main__':
    ctx.prec = 2200
    for p in (2,3):
        print(p,[m for m in range(12,513,3) if not check(p,m)])
