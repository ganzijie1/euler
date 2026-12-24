"""Exact local tests of the rational projective criterion."""
import sympy as s

z = s.Symbol("z")


def D(f):
    return s.cancel(z * s.diff(f, z))


def B(h):
    l = s.cancel(D(h) / h)
    return s.cancel(l**2 / 4 - D(l) / 2)


def recover(R):
    _, den = s.fraction(s.cancel(R))
    roots = s.roots(den, z)
    assert sum(roots.values()) == s.degree(den, z)
    h = s.Integer(1)
    for a, m in roots.items():
        assert m == 2
        term = s.simplify(2*s.fraction(s.cancel(R))[0].subs(z,a) /
                          (a**2 * s.diff(den,z,2).subs(z,a)))
        order = s.simplify(s.sqrt(1 + 4 * term) - 1)
        assert order.is_integer and order != 0
        h *= (1 - z / a)**order
    h = s.cancel(s.simplify(h))
    return h, s.cancel((R - B(h)) / h**2)


cases = [z, z*(1-z), z*(1-z)**5, z*(1+z)**7,
         z*(1-z)**2*(1+z)**2, ((1+z)**4-1)/4]
for P in cases:
    h = s.cancel(D(P) / P)
    for d in [0, 1, -3, s.Rational(2, 7)]:
        R = s.cancel(B(h) + d*P*h**2)
        hh, q = recover(R)
        assert s.cancel(hh-h) == 0
        assert s.cancel(q-d*P) == 0
print("24 rational pullbacks recovered")

# Hypergeometric equation in t=z with parameters a,1-a and c=1.
for a in [s.Rational(1,2), s.Rational(1,3), s.Rational(1,5)]:
    b = -z/(1-z)
    R = s.cancel(a*(1-a)*z/(1-z) + D(b)/2 + b**2/4)
    h, q = recover(R)
    assert s.cancel(h-1/(1-z)) == 0
    assert s.cancel(q - a*(1-a)*z*(1-z)) == 0
    assert s.cancel(D(q)-q*h) != 0
print("3 hypergeometric equations excluded")

P = z*(1-z)**2/(64*(1+3*z)**3)
h = s.cancel(D(P)/P)
bj = -864*z/(1-1728*z)
Rj = s.cancel(60*z/(1-1728*z) + D(bj)/2 + bj**2/4)
target = B(1/(1-z)) + 3*z/(16*(1-z))
assert s.cancel(B(h)+h**2*Rj.subs(z,P)-target) == 0
print("3-adic exception verified by rational identity")
P = z*(1-z)**3/(27*(1+8*z)**3)
h = s.cancel(D(P)/P)
target = B(1/(1-z)) + 2*z/(9*(1-z))
assert s.cancel(B(h)+h**2*Rj.subs(z,P)-target) == 0
print("2-adic exception verified by rational identity")

