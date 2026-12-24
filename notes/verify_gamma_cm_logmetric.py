"""Rigorous finite tests of shifted rational approximation for Euler's constant."""
from flint import arb, ctx
from fractions import Fraction

def check(n):
    ctx.prec = 5*n+128
    x = (1<<n)*arb.const_euler()-arb(2).sqrt()
    Q = 1<<(2*n)
    D = 1<<(4*n+64)
    a = int((x*D).floor().unique_fmpz())
    y = Fraction(a,D).limit_denominator(Q)
    error = abs(x*y.denominator-y.numerator)*Q**2/y.denominator
    if error*n < 1 and y.denominator > Q//2:
        print(n, float(error), y.denominator.bit_length(), flush=True)
    else:
        assert error*n>1 or (y.denominator<=Q//2 and error < 0.5)

if __name__ == '__main__':
    for n in range(11,1025):
        check(n)
