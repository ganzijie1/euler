"""Exact checks for translated lattices and the two endpoint germs."""
from math import factorial, prod
from fractions import Fraction as Q
from sympy import Matrix, Rational, binomial, lcm, ZZ
from sympy.matrices.normalforms import smith_normal_form


def valuation(x,p):
    assert x
    v = 0
    while x%p == 0:
        x //= p
        v += 1
    return v


def translated():
    count = 0
    for p in (2,3,5,7):
        for h in (1,2):
            for d in range(1,11):
                z = Rational(1,p**h)
                c = Matrix(d+1,d+1,lambda i,j:binomial(z,j-i))
                scale = lcm([v.q for v in c])
                factors = smith_normal_form(c*scale,domain=ZZ).diagonal()
                actual = [valuation(abs(x),p)-valuation(scale,p) for x in factors]
                expected = [(2*j-d)*h+valuation(factorial(j),p)
                            -valuation(factorial(d-j),p) for j in range(d+1)]
                assert actual == expected
                count += 1
    print("translated matrices",count)


def boundary():
    count = 0
    for p in (5,7,11,13,17,19,23,29,31):
        a = Q(p*p-1,p)
        q = Q(3,4)
        wilson = (factorial(p-1)+1)//p
        harmonic = Q(0)
        cumulative = (p-1)*q
        for n in range(5*p+1):
            # Direct coefficients of exp(x) (F(a x^p) - p F(x) + (p-1)q).
            if n:
                harmonic += Q(1,n)
            direct = (p-1)*q-p*harmonic
            f = Q(1,factorial(n))
            for j in range(1,n//p+1):
                factor = (-a)**j/(factorial(j)*factorial(n-p*j))
                direct -= factorial(n)*factor/j
                f += factor
            if n:
                cumulative -= p*factorial(n-1)*f
            assert direct == cumulative
            modulus = p*p if n>=p else p
            discrepancy = direct-(p-1)*q+p*wilson
            assert discrepancy.denominator%p and discrepancy.numerator%modulus == 0
            y = p*harmonic
            den = y.denominator
            power = 1
            while den % p == 0:
                den //= p
                power *= p
            part = Q((y.numerator*pow(den,-1,power)) % power,power)
            assert (direct-(p-1)*q+y-part).denominator == 1
            count += 1
    print("Taylor coefficients",count)


def saddle_checks():
    """Numerical diagnostics against exact jets, not bounds on the remainder."""
    from mpmath import mp
    with mp.workdps(48):
        for p in (5,7):
            b = p*p-1
            g = [1]*p
            c = Q(3*(p-1),4)-sum(Q(p,i) for i in range(1,p))
            for n in range(p,3001):
                g.append(g[-1]-b*prod(range(n-p+1,n))*g[-p])
                c -= Q(p*g[-1],n)
            r = mp.root(mp.mpf(n)/b,p)
            theta = mp.pi/p
            scale = mp.factorial(n)*mp.exp(mp.mpf(n)/p+r*mp.cos(theta))/(r**n*mp.sqrt(2*mp.pi*p*n))
            actual = -n*mp.mpf(c.numerator)/c.denominator/(2*p*scale)
            sectors = []
            for k in range(p):
                angle = theta*(2*k+1)
                z = r*mp.exp(1j*angle)
                correction = -mp.mpf(p)/12+(p-1)*z/(2*p)-z*z/(2*p)+z
                sectors.append(mp.re(mp.exp(z-r*mp.cos(theta)-1j*n*angle)*(1+correction/n))/2)
            print("saddle errors",p,float(abs(actual-sectors[0]-sectors[-1])),
                  float(abs(actual-sum(sectors))))


if __name__ == "__main__":
    translated()
    boundary()
    saddle_checks()
