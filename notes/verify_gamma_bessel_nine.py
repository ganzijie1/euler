from sympy import symbols, binomial, expand, factor, Rational, diff
from verify_gamma_bessel_five import P

x, m, d, a, I, h = symbols('x m d a I h')
polys = [expand(p) for p in P(x-3)]

def term(m, k):
    return sum(p.coeff(x, 10-j)*binomial(-m, k-j)*(i-Rational(5, 2))**(k-j)
               for i, p in enumerate(polys) for j in range(k+1))

assert all(term(5,k)==0 for k in range(5))
assert all(term(7,k)==0 for k in range(3))
r = -term(5,5)/term(7,3)
assert r == -Rational(15,8)
c = 2*a**2*d**2*h + ((4*m**2+4*m-1)*a**4*d**2-(4*m+2)*a**2*d+1)*h**3/(8*a**2)
c += (-(8*m**2+14*m-5)*a**4*d**2+(8*m+7)*a**2*d-2)*h**5/(128*a**2)
u = expand(diff(c,d,2)/(8*I))
v = expand(-diff(c,d)/4)
w = expand(v+2*I*d*u)
assert w.coeff(h,1)==0
assert factor((v**2-u*I*c).expand().coeff(h,4)) == -Rational(1,16)
delta = factor(2*w.coeff(h,5)/w.coeff(h,3)-u.coeff(h,3)/u.coeff(h,1)-r)
assert factor(delta*(8*(2*m+1))+4*m**3+6*m**2-25*m-12)==0
print(r, delta)
from sympy import resultant, factorint
F = (2*x+3)*(2*x+5)**2*(2*x+7)*(8*(x+2)*(x+3)-45)
assert factorint(abs(resultant(F,F.subs(x,x+3),x))) == {2:71,3:18,5:11,29:1}
assert factorint(abs(resultant(F,F.subs(x,x+4),x))) == {2:77,3:26,5:9,17:2}
print('resultants OK')


