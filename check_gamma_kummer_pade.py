"""Certified Farey brackets for M log(u/v)."""
from math import factorial, isqrt
from flint import ctx, arb, fmpq


def minimum(x,M,H):
    z = (-x/M).exp()
    t = z
    a,b,c,d = 0,1,1,0
    while True:
        k = int(t.floor().unique_fmpz())
        if b + k*d > H:
            break
        a,b,c,d = c,d,a+k*c,b+k*d
        t = 1/(t-k)
    k = (H-b)//d
    a,b = a+k*c,b+k*d
    assert abs(a*d-b*c)==1 and b+d>H and 0<b<=H and 0<d<=H
    assert (z-arb(a)/b)*(z-arb(c)/d)<0
    left = abs(M*(arb(b)/a).log()-x)
    right = abs(M*(arb(d)/c).log()-x)
    if left<right:
        return left,fmpq(b,a)
    assert right<left
    return right,fmpq(d,c)


def pade(x,r):
    return sum(fmpq(factorial(2*r-i)*factorial(r),
                    factorial(2*r)*factorial(r-i)*factorial(i))*x**i
               for i in range(r+1))


if __name__=='__main__':
    ctx.prec = 3600
    for r in range(1,5):
        for m in (96,128,160,192):
            M = 2**m
            x = fmpq(3,5)
            err,ratio = minimum(arb(x),M,2**(m*r+m//4))
            assert ratio==pade(x/M,r)/pade(-x/M,r)
            lead = fmpq(factorial(r)**2,factorial(2*r)*factorial(2*r+1))*x**(2*r+1)
            assert abs(err*M**(2*r)/lead-1)<arb(1)/M
    for m in (64,128,192,256,320):
        M = 2**m
        row = []
        for x in (arb.const_euler(),arb(3).log()-arb.const_euler(),arb(3).log()-arb(3)/5):
            for a in (5,7,9):
                err,_ = minimum(x,M,2**(m*a//4))
                row.append(round(float(-err.log()/arb(M).log()),4))
        print(m,row)
    vals = []
    for m in range(8,257):
        M = 2**m
        val = minimum(arb.const_euler(),M,isqrt(M**3))[0]*M**2
        assert val<arb(1)/10 or val>arb(1)/10
        vals.append(val)
    print(len(vals),sum(v>arb(1)/10 for v in vals),min(map(float,vals)),max(map(float,vals)))
