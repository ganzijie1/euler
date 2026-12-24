from flint import fmpq,arb,ctx
from verify_gamma_orbit_q_rational import term


def data(k):
    n = 1<<k
    a = arb(1)/16
    r = (2+arb(3).sqrt())/4
    z1 = a/((r*r-a)*(2*r-1))
    x0 = (r-a)/a**2
    x1 = z1/a**2+(r+2)/a**3-2*r/a**4
    t,b = term(k)
    v = term(k+1)[0]
    y = 2*((k+2)*t-(k+1)*v)
    z = fmpq(1)
    for j in range(1,n//16+1):
        z = 1-fmpq(j,n)/z
    x = n*(arb.const_euler()-arb(y))/(2*(k+2)*arb(b))
    err1=n*(x-x0)/x1
    err2=n*(arb(z)-r)/z1
    print(k,float(err1),float(err2))
    assert 0<err1<2 and 0<err2<2


if __name__=='__main__':
    ctx.prec=1500
    for k in range(11,18):
        data(k)
