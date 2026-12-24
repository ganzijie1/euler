"""Two independent interval bounds for the Green product."""
from flint import arb,ctx
ctx.prec=5000
a,b=arb(1),arb(2)
u=(-arb(-1).ei())*arb(1).exp()
v=2*u-1
last=0
for n in range(1,2049):
    r=n*(1-2*arb(n).sqrt()*b*v)
    assert r>last and r<arb(11)/32
    last=r
    a,b=b,2*b-n*a/(n+1)
    u,v=v,2*v-n*u/(n+1)
print('2048 products checked, final correction',last.str(18))
