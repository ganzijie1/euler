"""Exact degree-15 primal and dual certificates for quadratic kernels."""
import sympy as s

n = 16
indices = range(1, n + 1)
# Columns of B are normalized Bernstein polynomials in the power basis.
B = s.Matrix(n, n, lambda i, j: (-1)**(i-j)*s.binomial(n-1,j)
             * s.binomial(n-1-j,i-j) if i >= j else 0)
constraints = s.Matrix([[1]*n, [(-1)**i for i in range(n)]] +
                       [[s.factorint(j).get(p, 0) for j in indices]
                        for p in s.primerange(n+1)])
F = constraints * B
rhs = s.eye(F.rows)[:, 0]
cost = s.Matrix([(3+(-1)**j)*s.harmonic(j)
                 - (-1)**j*s.harmonic(j//2) - s.Rational(1,j)
                 for j in indices])
objective = B.T * cost
active = [2, 5, 6, 9, 10, 13, 14, 15]
inverse = F[:, active].inv()
weights = inverse * rhs
dual = inverse.T * objective[active, :]
assert min(weights) > 0
assert min(F.T * dual - objective) >= 0
u = B[:, active] * weights
assert constraints * u == rhs
assert cost.dot(u) == dual.dot(rhs)
bound = cost.dot(u) / 3
assert bound == s.Rational(99436850209, 172272980880)

# Independent check from the original diagonal, without the transfer formula.
t = s.Symbol("t")
U = sum(c*t**i for i, c in enumerate(u))
R = s.exquo(U, 1+t, t)
D = s.Poly((1+4*t+t**2)*R, t)
assert sum(D.nth(k)*s.harmonic(k) for k in range(n+1)) == 3*bound
print("Certified optimum:", bound)

low = s.Matrix([0, 0, 7, -7, 0, 5, 0, 3, -6] + [0]*7) / 2
assert constraints * low == rhs
assert min(B.inv() * low) >= 0
base = cost.dot(low) / 3
assert base == s.Rational(83, 144)
target = s.Rational(15, 26)
ratio = (target - base) / (bound - base)
assert 0 < ratio < 1
mixed = 26 * (ratio*u + (1-ratio)*low) / 3
assert constraints * mixed == 26*rhs/3 and cost.dot(mixed) == 15
assert min(B.inv() * mixed) >= 0
print("Certified linear form: 26 gamma - 15")

target = s.Rational(86, 149)
ratio = (target - base) / (bound - base)
assert 0 < ratio < 1
mixed = 149 * (ratio*u + (1-ratio)*low) / 3
assert constraints * mixed == 149*rhs/3 and cost.dot(mixed) == 86
assert min(B.inv() * mixed) >= 0

# H_n-log(n)-1/(2n) has error between -1/(12n^2) and 0.
log2_lo = 2*sum(s.Rational(1, (2*i+1)*3**(2*i+1)) for i in range(12))
log2_hi = log2_lo + s.Rational(9, 4*25*3**25)
lo = s.harmonic(4096)-12*log2_hi-s.Rational(1,8192)
hi = lo+12*(log2_hi-log2_lo)+s.Rational(1,12*4096**2)
assert 800*(lo-bound) > 149*hi-86
for q in range(1,800):
    if q != 149:
        assert q*lo-s.floor(q*bound) > 149*hi-86
assert s.floor(149*bound) == 86
print("Minimum positive integer form in this cone: 149 gamma - 86")
