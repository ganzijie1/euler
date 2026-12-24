"""Enclose each row sum on a closed interval, using Arb throughout."""
from flint import arb, ctx


def bound(a,u,jmax=18):
    pi = arb.pi()
    k = 2*a+1
    a = arb(a)
    if a<2:
        central = (u.sin_pi()/(u*pi))**2
    else:
        central = (u-1)*(2-u)/(2*u**2)
    total = arb(0)
    for j in range(1,jmax+1):
        for i in range(int(k)):
            weight = abs(u.cos_pi()) if i==1 else 1
            total += weight/(4*a*j+(i-a)*u)**2
    total += k/(4*a*a*(4*jmax-u))
    return central+total/pi**2


if __name__=='__main__':
    ctx.prec = 96
    for a in (1,1.5,2,2.5,3,3.5):
        values = [bound(a,arb(2*j+1,1)/600) for j in range(400,600)]
        assert all(v<arb(1)/12 for v in values)
        assert all(v<arb(7)/100 for v in values[80:])
        print(a,max(float(v.upper()) for v in values))
