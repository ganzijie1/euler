from flint import fmpq, fmpq_poly as poly, arb, ctx
from math import log


def polynomial(n):
    a, b = poly([0]), poly([2])
    for k in range(1, n):
        a,b = b,(2*b*poly([0,1])+(k-1)*a)/(k+1)
    return poly([b[2*i]*(-4)**i for i in range(n//2+1)])


def integral(f, dual):
    return sum(x*(-1)**i*fmpq.bernoulli(2*i+2)/(2*i+2)*
               (1-fmpq(1,4**(i+1)) if dual else 1) for i,x in enumerate(f))


def run(m,n):
    p = polynomial(n)
    q = p(-m*m)
    assert integral(p*p,True) == fmpq(1,4*n)
    assert integral(p*p*poly([0,1]),True) == fmpq(n,32)
    w,r = divmod(q*q-p*p,poly([m*m,1]))
    assert not r
    c = integral(w,False)/q**2
    d = integral(w,True)/q**2
    ctx.prec = 40*(m+n)
    h = sum(fmpq(1,j) for j in range(1,m+1))
    a = arb(m).log()+arb.const_euler()-arb(h)+arb(1)/(2*m)-arb(c)
    b = arb(h+sum(fmpq(1,j) for j in range(m+1,2*m+1))-h+fmpq(1,4*m)-d)-arb(2).log()
    assert a>b and a<2*b
    phi=2*m*(arb(n)/(2*m)).asinh()+n*(arb(2*m)/n).asinh()
    print(m,n,(a/b).str(9),(a*(2*phi).exp()/(2*arb.pi())).str(9),
          round(log(int(c.q))/m,4), round(float(2*phi)/m,4),round(log(int((c*q*q).q))/m,4))


if __name__=='__main__':
    for m in (8,16,32,64,128,256):
        run(m,m+1)
