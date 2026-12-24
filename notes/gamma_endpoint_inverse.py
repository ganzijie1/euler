"""Exact inverse for the modified second-scale endpoint family."""
from fractions import Fraction as F


def valuation(x):
    if not x:
        return float("inf")
    u, v = abs(x.numerator), x.denominator
    return (u & -u).bit_length() - (v & -v).bit_length()


def integral(y, n, upper):
    q, p, Q, P = 1, 0, y+1, 1
    for i in range(1, n+1):
        q, Q = Q, (2*i+1+y)*Q-i*i*q
        p, P = P, (2*i+1+y)*P-i*i*p
    lo = F(P,Q)
    if upper:  # Upper series endpoint uses the lower integral.
        return lo
    hi = F(P-(n+1)*p,Q-(n+1)*q)
    return hi+(hi-lo)/(2*y*(n+1)-1)


def series(y):
    A, B, H, term = F(), F(1), F(), F(1)
    i = 0
    while True:
        i += 1
        term *= F(y,i)
        H += F(1,i)
        A += term*H
        B += term
        if i >= 6*y:
            yield i, A, B, 2*(H+F(1,i+1)+1)*term*y/(i+1)


def odd_sum(count, bits):
    """Sum reciprocals of the first count odd integers modulo 2**bits."""
    mod = 1 << bits
    result, choose, delta = 0, 1, 1
    for k in range(min(count, bits)):
        choose = choose*(count-k)//(k+1)
        result += choose*delta
        delta = -2*(k+1)*delta*pow(2*k+3,-1,mod) % mod
    return result % mod


def harmonic_index(w, b, upper, y=None):
    """Recover the order and check the first-order correction when y is given."""
    scale = 1 << b
    bits = 2 if y is None else 2*y.bit_length()-4
    mod = scale << bits
    target = -w.numerator*pow(w.denominator//scale,-1,mod)
    m, value = 1, 1
    for k in range(1,b+1):
        m *= 2
        value += odd_sum(m//2,b+bits-k) << k
        if (target-value) & (1 << k):
            m += 1
            value += pow(m,-1,mod) << k
        value %= mod
    correction = 0 if upper else 2
    if y is not None:
        correction += (2*m+1)*y if upper else 3*m*y
    target += scale*correction
    return m-1 if (target-value) % mod == 0 else None


def harmonic_scaled(m, bits):
    """Return 2**floor(log2(m)) H_m modulo 2**bits."""
    value, k = 0, m.bit_length()-1
    while m:
        value += odd_sum((m+1)//2, bits-k) << k
        m //= 2
        k -= 1
    return value % (1 << bits)


def residue(x, mod):
    return x.numerator*pow(x.denominator,-1,mod) % mod


def scaled_jet(y, n, upper):
    """Return the scaled residue with 7*y bits (6*y for y=8)."""
    m, bits = n+1, (6 if y == 8 else 7)*y
    b = m.bit_length()-1
    if y < 8 or y & (y-1) or b >= 6*y:
        raise ValueError("requires dyadic y >= 8 and b < 6*y")
    mod = 1 << bits
    _, A, B, T = next(series(y))
    shift = (A+(T if upper else 0))/B
    inv = residue(1/B,mod)
    q,p,Q,P = 1,0,y+1,1
    row = []
    H = F()
    for i in range(min(m,bits)):
        H += F(1,i+1)
        l = F(P,Q)
        if not upper:
            r = F(P-(i+1)*p,Q-(i+1)*q)
            l = r+(r-l)/(2*y*(i+1)-1)
        row.append((residue(shift,mod)+residue(B*H-l,mod)*inv) % mod)
        q,p,Q,P = Q,P,(2*i+3+y)*Q-(i+1)**2*q,(2*i+3+y)*P-(i+1)**2*p
    total, choose = 0, 1
    for k in range(len(row)):
        total = (total+choose*row[0]) % mod
        row = [(v-u) % mod for u,v in zip(row,row[1:])]
        choose = choose*(m-1-k)//(k+1)
    return ((total << b)-harmonic_scaled(m,bits+b)) % (mod << b)


def jet_matches(y, w, n, upper):
    b = (n+1).bit_length()-1
    bits = (6 if y == 8 else 7)*y
    return residue(w*(1 << b),1 << (bits+b)) == scaled_jet(y,n,upper)


def reconstruct(value, modulus, scale, limit):
    """Find z in [0,1] with denominator <= limit and scale*z = value mod modulus."""
    if 2*scale*limit**2 >= modulus:
        raise ValueError("insufficient precision")
    u, v, a, b = modulus, value % modulus, 0, 1
    while v > scale*limit:
        q = u//v
        u, v, a, b = v, u-q*v, b, a-q*b
    if b <= 0 or b > limit or b % 2 == 0:
        return None
    z = F(v,b*scale)
    if z <= 1 and z.denominator <= limit and residue(z*scale,modulus) == value % modulus:
        return z
    return None


def combined_candidate(y, n, upper, first):
    """Candidate for (j+1)*first - j*second; upper refers to the second endpoint."""
    if y < 16 or n < y:
        raise ValueError("requires y >= 16 and n >= y")
    j = y.bit_length()-2
    scale = 1 << ((n+1).bit_length()-1)
    modulus = scale << (7*y)
    value = (j+1)*residue(scale*first,modulus)-j*scaled_jet(y,n,upper)
    return reconstruct(value,modulus,scale,1 << (13*y//4))


def recover(y, w, upper):
    """Return (n,N) or None, for -v2(w) < 6*y and y a power of two >= 8."""
    if y < 8 or y & (y-1):
        raise ValueError("expected a power of two >= 8")
    if not w:
        return None
    b = -valuation(w)
    if b >= 6*y:
        raise ValueError("outside the binary inversion range")
    if b < y.bit_length()-1:
        return None
    n = harmonic_index(w,b,upper,y)
    if n is None or n < y or not jet_matches(y,w,n,upper):
        return None
    h = integral(y,n,upper)
    for N,A,B,T in series(y):
        residual = A-h-w*B
        if residual == (-T if upper else 0):
            return n,N
        if abs(residual) > (2+abs(w))*T:
            return None
