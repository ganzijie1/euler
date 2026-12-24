"""Integer tail correction with guaranteed size, using only rational arithmetic."""
from fractions import Fraction
from math import factorial, lcm, log


def run(k):
    n = 2**k
    m = 32*n
    den = factorial(m)*lcm(*range(1, m+1))
    coeff = [0] + [(-1)**(j-1)*(den//(j*factorial(j))) for j in range(1,m+1)]
    def f(x):
        y = 0
        for a in reversed(coeff):
            y = x*y + a
        return y
    baseline = (k+1)*f(n)-k*f(2*n)
    ref = (k+3)*f(4*n)-(k+2)*f(8*n)
    residual = baseline-ref
    weights = {n:k+1, 2*n:-k}
    digits = []
    for j in range(n, 2*n):
        delta = f(j)-f(j+1)-f(2*j)+f(2*j+2)
        assert delta > 0
        digit = residual//delta - (j == 2*n-1)
        residual -= digit*delta
        digits.append(digit)
        for x, sign in ((j,-1), (j+1,1), (2*j,1), (2*j+2,-1)):
            weights[x] = weights.get(x,0) + digit*sign
    assert delta <= residual < 2*delta
    assert sum(weights.values()) == 1
    product = Fraction(1)
    for x, w in weights.items():
        product *= Fraction(x)**w
    assert product == 1
    assert sum(w*f(x) for x,w in weights.items()) == residual+ref
    value = Fraction(residual+ref, den)
    print(n, 'digits', digits[:10], 'norm', sum(map(abs,weights.values())),
          'error relative to reference', float(Fraction(residual,den)),
          'log(D)/n', round(log(value.denominator)/n, 3))


if __name__ == '__main__':
    for power in (2,3,4,5):
        run(power)
