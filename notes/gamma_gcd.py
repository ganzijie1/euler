"""Check the gcd gain 1/3 for simultaneous exponent 1/2."""
from math import gcd
from flint import arb, ctx


def nearest(x):
    return int((x+arb(1)/2).floor().unique_fmpz())


def certify(bits=4096):
    ctx.prec = 3*bits+256
    x,y,z = (-arb(-n).ei() for n in (2,4,8))
    u,v = 2*x-y,x-2*y+z
    hits = []

    def test(q):
        a = nearest(q*u)
        if gcd(a,q)**3 < q:
            return
        for t in (u,v):
            score = q*(q*t-nearest(q*t))**2
            if score > 1:
                return
            assert score < 1
        hits.append(q)

    for q in range(1,65):
        test(q)
    p0,p1,d0,d1 = 0,1,1,0
    t = u
    count = trials = 0
    while True:
        a = int(t.floor().unique_fmpz())
        p0,p1 = p1,a*p1+p0
        d0,d1 = d1,a*d1+d0
        if d1 >= 1 << bits:
            break
        count += 1
        t = 1/(t-a)
        err = abs(u*d1-p1)
        assert err > 0
        if err**4*d1**5 > 1:
            continue
        m = 1
        while (m*d1).bit_length() <= bits:
            if m**3*d1*err**2 > 1:
                break
            if m*d1 > 64 and m*m >= d1:
                trials += 1
                test(m*d1)
            m += 1
    print(bits, count, trials, sorted(set(hits)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    certify()
