"""Exact polynomial and rational certificates for the sign rule."""
import sympy as s

n = s.Symbol('n')

def b(x, count):
    return sum(s.bernoulli(2*j)/(2*j*x**(2*j)) for j in range(1,count+1))

def e(x, upper):
    a = s.Rational(4,3)+2/(24*x*x+24*x+3)
    i = 5 if upper else 6
    return (a-1)*b(x,i) - (2*a-1)*b(2*x,11-i) + a*b(4*x,i)

def p(x):
    m = 2*x+1
    return (160*m**4+280*m**2-1005)/s.Integer(60)

def positive(f, start):
    num, den = s.fraction(s.cancel(f))
    for poly in (num,den):
        co = s.Poly(poly,n).shift(start).all_coeffs()
        assert min(co) >= 0 and co[-1] > 0, (start,min(co))

eps = s.Rational(1,120)
positive(1-12*(p(n)-eps)*e(n,True),64)
positive(12*(p(n)+eps)*e(n,False)-1,64)
positive(1-12*(n*n+s.Rational(1,10)-1/n**2)*b(n,3),2)
positive(12*(n*n+s.Rational(1,10)+1/n**2)*b(n,2)-1,2)
assert 14*4**14 > p(64)+1 and 14/4**14 < eps

def threshold(k):
    c = k*(4**k+s.Rational(1,10))
    j = 1
    while p(j) < c:
        j += 1
    return j

def g(x):
    return s.harmonic(x)-s.Rational(1,2*x)

# Euler constant equals g(16)-4 log(2)+b(16).
log_lo = 2*sum(s.Rational(1,(2*i+1)*3**(2*i+1)) for i in range(26))
log_hi = log_lo+s.Rational(9,4*3**53)
lo = g(16)-4*log_hi+b(16,6)
hi = g(16)-4*log_lo+b(16,5)
for k in range(1,14):
    j = threshold(k)
    for x in (j-1,j):
        if x < 1:
            continue
        a = s.Rational(4,3)+s.Rational(2,24*x*x+24*x+3)
        f = g(2**k)-k*(g(2*x)-g(x))+k*a*(2*g(2*x)-g(x)-g(4*x))
        assert (f>hi if x<j else f<lo), (k,x)
    print(k,j)
print("all certificates passed")
