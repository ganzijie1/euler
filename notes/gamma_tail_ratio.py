"""Certify separation of the first two dyadic tails by a rational witness."""
from flint import arb, ctx, fmpz_mat
from math import gcd


def theta_check():
    # Beyond this endpoint use Dusart's explicit estimate.
    limit = 1054111
    prime = bytearray([1])*(limit+1)
    ctx.prec = 128
    theta = arb(0)
    for p in range(2,limit+1):
        if p == 426:
            assert 100*theta < 103*426
        if not prime[p]:
            continue
        if p*p <= limit:
            prime[p*p::p] = bytes((limit-p*p)//p+1)
        if p >= 640:
            assert 10*theta > 9*p, p
        theta += arb(p).log()
        if p >= 426:
            assert 100*theta < 103*p, p
    assert 10*theta > 9*limit


def certify(y):
    ctx.prec = 6*y + 256
    t, u, v = (-arb(-i*y).ei() for i in (1, 2, 4))
    alpha = t/u
    mass = (arb(7*y)/5).exp()
    error = arb(-4*y).exp()
    bound = (mass*u+error)/t
    tol = (mass*v+error)/u
    p0, p, q0, q = 0, 1, 1, 0
    z = alpha
    while True:
        a = int(z.floor().unique_fmpz())
        p0, p = p, a*p+p0
        q0, q = q, a*q+q0
        if q > bound:
            break
        z = 1/(z-a)
    assert gcd(p,q) == 1 and q > bound
    assert bound*abs(q*alpha-p)+q*tol < 1, y
    print(y, q.bit_length())


def three_tails(y):
    ctx.prec = 14*y+256
    mass = arb(2*y).exp().ceil().unique_fmpz()
    error = (arb(-23*y)/4).exp()
    scale = (mass/error).floor().unique_fmpz()
    tails = [-arb(-j*y).ei() for j in (1,2,4,8)]
    assert mass*tails[3] < error
    rows = []
    for i, t in enumerate(tails[:3]):
        z = (scale*t).floor().unique_fmpz()
        assert abs(scale*t-z) < 1
        rows.append([int(i == j) for j in range(3)] + [z])
    mat = fmpz_mat(rows)
    red, change = mat.lll(transform=True)
    assert abs(change.det()) == 1 and change*mat == red
    g = red*red.transpose()
    cap = 10*mass**2
    a = g[0,0]
    b = a*g[1,1]-g[0,1]**2
    assert a > cap and b > cap*a and g.det() > cap*b, y
    print("Three tails certified:", y)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    theta_check()
    for k in range(5, 13):
        certify(1 << k)
        three_tails(1 << k)
