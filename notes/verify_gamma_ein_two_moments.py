"""Exact coefficient checks for the two-moment argument."""
import sympy as sp

g, p, k, l, m, t = sp.symbols("g p k l m t")
a, b, d, f, x, y = sp.symbols("a b d f x y")

def direction(j):
    s = g + 2*sp.I*p*j
    return (1, s, s**2/2 + p**2/12)

v = sp.Matrix([direction(j) for j in (k,l,m)])
assert sp.expand(v.det() - (2*sp.I*p)**3*(l-k)*(m-k)*(m-l)/2) == 0
B = g + sp.I*p*(k+l)
A = (sp.Rational(1,12) - (k-l)**2/2)*p**2 - B**2/2
for j in (k,l):
    _, s, h = direction(j)
    assert sp.expand(h - A - B*s) == 0
    assert sp.expand(h - g*s + g**2/2 - p**2*(sp.Rational(1,12)-2*j**2)) == 0
for j in (k,-k):
    _, s, h = direction(j)
    slope = A.subs(l,-k)
    z = slope*(x+a)+g*y+b
    assert sp.expand(z+t*h-g*(y+t*s)-b-slope*(x+t+a)) == 0
    z = (a*g+b)*x+g*y+d*g+f
    diff = z+t*h-b*(x+t)-f-g*(y+t*s+a*(x+t)+d)
    assert sp.expand(diff-t*(slope-a*g-b)) == 0
print("OK: determinant, normals, shifted moment and both pencil identities")
