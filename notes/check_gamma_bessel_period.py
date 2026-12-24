"""Exact double-node compression at z=1 and congruence checks."""
from math import lcm
from flint import fmpq as Q
from check_gamma_bessel_integer import matrices


def pair(n,z=1):
    h = [Q(0)]
    for k in range(1, 2*n+1):
        h.append(h[-1]+Q(1,k))
    a, u, v, w, r, s = 1, 0, 0, 1, 0, 0
    if not n:
        return 1, 0
    phi = inv = 1
    f = g = 0
    for k in range(1, n+1):
        phi = phi*(n+1-k)*(n+k)//k
        p = Q(phi**2,z**k)
        e = 2*p*(2*h[n]-h[n+k]-h[n-k]+h[k])
        v -= k*p
        w += p
        r += p-k*e
        s += e
        f += inv
        g += h[k-1]*inv
        inv = Q(inv)*z/(k*k)
        t = (e-4*p*h[n])*f+2*p*g
        u += t
        a += p*f-k*t
    d = (a*w-u*v)*z**(2*n)
    b = (u*(r-a+1)-a*(s-u))*z**(2*n)
    assert d.q == b.q == 1
    return int(d), int(b)


def direct(n,z=1):
    c, g, r = matrices(n,2)
    d = (z*c+g).det()/c.det()
    b = d*(r.transpose()*((z*c+g).solve(z*r)-c.solve(r)))[0,0]
    return d,b


if __name__ == '__main__':
    values = [pair(n) for n in range(101)]
    for n in range(1,16):
        assert values[n] == direct(n), (n, values[n], direct(n))
    for n, (d,b) in enumerate(values):
        for j, (x,y) in enumerate(values[:n]):
            m = lcm(n-j,n+j+1)
            assert (d-x)%m == (b-y)%m == 0
    print('15 matrix checks and 5050 congruence pairs passed')
