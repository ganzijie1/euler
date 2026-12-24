"""Exact dyadic Binet test; no stored digits of Euler's constant."""
from fractions import Fraction as Q
from math import ceil, isqrt, lcm, prod

from sympy import bernoulli, factorint, primerange


def certificate(k):
    assert k >= 3
    n = 1 << k
    L = lcm(*range(1, n + 1))
    h = sum(Q(1, j) for j in range(1, n + 1))
    log_lower = sum(Q(2, j * 3**j) for j in range(1, 4*n, 2))
    correction = sum(Q(bernoulli(2*j)) / (2*j*n**(2*j))
                     for j in range(1, n + 1))
    lower = h - k*log_lower - Q(1, 2*n) + correction - Q(k, 81**n)
    width = Q(k, 81**n) + Q(4, 5**(2*n+2))
    assert L*width < Q(1, 2)
    assert lcm(*range(1, 2*n + 1))*width < Q(1, 2)
    residue = (L*lower) % 1
    return L, residue, L*width, lower


def jumps(k):
    assert k >= 7
    n = 1 << k
    L = lcm(*range(1, n+1))
    R = L // lcm(*range(1, n//2+1))
    h = sum(Q(1,j) for j in range(1,n+1))
    log_lower = sum(Q(2, j*d**j) for d in range(33,64,2)
                    for j in range(1,n//2,2))
    c = (-k*log_lower - Q(1,2*n) - Q(48*k,33**(n//2+1))
         + sum(Q(bernoulli(2*j))/(2*j*n**(2*j)) for j in range(1,n//4-1)))
    slack = Q(48*k,33**(n//2+1)) + Q(4,20**(n//2-2))
    c -= slack
    width = 2*slack
    assert L*width < Q(1,8)
    carry = ceil(L*c)
    u = int(L*h) + carry
    missed = []
    for p, exponent in factorint(R).items():
        assert exponent == 1
        power = p
        while power*p <= n:
            power *= p
        assert n//2 < power <= n
        if power == p:
            assert c.denominator % p and (L*c).numerator % p == 0
        assert (u-carry-L//power) % p == 0
        if u % p == 0:
            missed.append(p)
    return u, R, missed, h+c, width


def check_local_controls(k, L, lo, width):
    n = 1 << k
    N, D = lo.as_integer_ratio()
    assert (D & -D).bit_length()-1 == k*(n//2-4)+3
    M = L**max(1, k//8)
    assert Q(M,D) < width/2
    for x in (Q(4,7), Q(3,5)):
        shift = ceil((D*(x-width/2)-N)/M)-1
        alt = Q(N + shift*M, D)
        assert alt.denominator == D and (alt.numerator-N) % M == 0
        assert width/2 < x-alt < width
        assert ceil(L*alt) == L*x
    base = N + D*width/2
    b = base.denominator
    shift = (isqrt(2*(D*b)**2)-base.numerator)//(M*b)
    alt = Q(N + shift*M, D)
    assert alt.denominator == D and (alt.numerator-N) % M == 0
    assert 0 < alt and (alt+width/2)**2 < 2 < (alt+width)**2


def paired_bits(k):
    n = 1 << k
    L = lcm(*range(1, 2*n+1))
    R = L // lcm(*range(1, n+1))
    def correction(x):
        return -Q(1, 2*x) + sum(Q(bernoulli(j))/(j*x**j)
                                for j in range(2, n, 2))
    h = sum(Q(1 if j <= n else -k, j) for j in range(1, 2*n+1))
    c = (k+1)*correction(n) - k*correction(2*n)
    D = (L*c).denominator
    assert D == 1 << ((k+1)*(n-3)+2-((k & -k).bit_length()-1))
    C = int(D*L*c)
    J = C % D
    u = int(L*h) + C//D
    P = prod(primerange(n+1, 2*n+1))
    next_ratio = lcm(*range(1, 4*n+1)) // L
    M = next_ratio // prod(primerange(2*n+1, 4*n+1))
    assert 2 <= M < P
    scaled = (M*L*(h+c)) // 1
    assert scaled - M*u == M*J//D
    assert (scaled % P == M*u % P) == (M*J < D)
    # Bound the full positive tail after its first term by a geometric sum.
    tail_upper = Q(1,M) + Q(1,next_ratio)
    assert tail_upper < 1 and M*tail_upper//1 == 1
    for p in factorint(R):
        power = p
        while power*p <= 2*n:
            power *= p
        assert (u+k*(L//power)-C//D) % p == 0
        if p > n:
            assert C % p == 0
            assert (J+D*(u+k*(L//p))) % p == 0
            assert (M*J % D + D*(scaled+M*k*(L//p))) % p == 0
    return u, R, h+c, J, D


def check_transition(k, previous, current, control_v):
    n = 1 << k
    v, _, y, j, d = previous
    w, ratio, yy, _, _ = current
    band = list(primerange(2*n+1, 4*n+1))
    good = [p for p in band if w % p == 0]
    g = prod(good)
    delta = w - ratio*v
    scale = lcm(*range(1, 2*n+1))
    err = scale*(k+1)*abs(Q(bernoulli(n)))/(n*n**n)
    assert 0 < scale*(y-yy) < err
    assert delta % g == 0
    assert -1-ratio*err < delta <= ratio*Q(j,d)
    assert not delta or g <= abs(delta)
    print("transition", n, "failed congruences", len(band)-len(good), "of", len(band))
    # A transition saturating the product bound, below every fixed
    # inverse-polynomial fraction of the Binet error asymptotically.
    budget = ratio*err/n**k
    digit = 1
    for p in band:
        if digit*p > budget:
            break
        digit *= p
    assert digit <= budget < digit*p
    P = prod(primerange(n+1,2*n+1))
    step = Q(P, 1 << (6*n))
    assert d > 1 << (6*n)
    for t in (0, digit):
        base = control_v if t else 0
        target = base + scale*(y-yy) + Q(t,ratio)
        alt = scale*y + step*((target-scale*y)//step)
        assert base < alt < base+1 and target-step < alt <= target
        assert alt.denominator == d
        assert (alt.numerator-j) % (d >> (6*n)) == 0
        assert ((alt-scale*y)*d) % P == 0
    print("control failures", sum(digit % p != 0 for p in band), "of", len(band))
    return ratio*control_v + digit


def check_shared_orders():
    shifts = {}
    for k in range(5, 10):
        n = 1 << k
        def weight(j):
            return Q((k+1)*2**j-k, (2*n)**j)
        inherited = sum(c*weight(j) for j,c in shifts.items())
        shifts[n//2] = (1-inherited)/weight(n//2)
        assert inherited != 1
        shift = inherited
        for r in range(n//2, n, 2):
            shift += shifts.get(r, 0)*weight(r)
            assert shift == 1
            ratio = Q(k+2, (k+1)*2**r-k) * 2**r
            assert weight(r) > 0 and ratio <= 2


def check_shifted_window(k, previous_right, shift=None):
    n = 1 << k
    scale = 15015*lcm(*range(1, 2*n+1))
    finer = 15015*lcm(*range(1, 4*n+1))
    left, right = 15*n//16-2, 15*n//8-2
    y = sum(Q(1 if j <= n else -k,j) for j in range(1,2*n+1))
    y -= Q(k+2,4*n)
    for j in range(2,right+3,2):
        term = Q(bernoulli(j))*Q((k+1)*2**j-k,j*(2*n)**j)
        if j >= left+2:
            bound = (k+1)*abs(Q(bernoulli(j)))/(j*n**j)
            assert scale*bound < Q(1,4)
            if j == right+2:
                assert finer*bound < Q(1,4)
                break
        y += term
        if j == left and previous_right is not None:
            assert scale*abs(y-previous_right) < Q(1,2)
        if j >= left:
            if shift is not None:
                assert scale*abs(y+shift) < Q(1,4)
            den = (scale*y).denominator
            assert den & (den-1) == 0
    dist = abs(scale*y-round(scale*y))
    assert dist > scale*bound
    assert 4*finer*dist > scale
    if shift is None:
        print("window", n, "distance millionths", int(dist*10**6), "no center")
        check_optimal_pair(n,k,right,y)
    else:
        assert finer*abs(y+shift) < Q(1,4)
    return y


def check_finite_fit(last):
    def poly(x):
        return -last*(1-prod(1-4**i*x for i in range(7,11)))
    previous = None
    for k in range(7,10):
        x = Q(1,4**k)
        shift = (k+1)*poly(x)-k*poly(x/4)
        assert shift == -last
        previous = check_shifted_window(k,previous,shift)
    print("four modified coefficients: all three windows fit zero")


def check_width_chain():
    prior = None
    changes = hits = count = 0
    for k in range(4, 7):
        n = 1 << k
        y = sum(Q(1 if j <= n else -k,j) for j in range(1,2*n+1))
        y -= Q(k+2,4*n)
        for j in range(2,6*n+1,2):
            left = y
            y += Q(bernoulli(j))*Q((k+1)*2**j-k,j*(2*n)**j)
            width = abs(y-left)
            if j < n or (prior and width >= old):
                continue
            lo, hi = sorted((left,y))
            x = minimum_denominator(lo,hi)
            score = width*x.denominator**2
            assert lo <= x <= hi
            mid = (lo+hi)/2
            assert abs(mid-mid.limit_denominator(x.denominator-1)) > width/2
            if prior:
                assert old < 64*width
                if x != prior:
                    assert 65*max(score,last_score) >= 8
                    changes += 1
            hits += 65*score >= 8
            count += 1
            prior, old, last_score = x, width, score
    print("width chain", count, "changes", changes, "hits", hits)


def check_optimal_pair(n,k,right,y):
    for j in range(right+2, 2*isqrt(10*n*n)+1, 2):
        term = Q(bernoulli(j))*Q((k+1)*2**j-k,j*(2*n)**j)
        if j > 6*n and abs(term) > abs(previous):
            break
        if j > 6*n-2:
            previous = term
        left = y
        y += term
    else:
        raise AssertionError("minimum not bracketed")
    lo, hi = sorted((left,y))
    x = minimum_denominator(lo,hi)
    mid = (lo+hi)/2
    assert lo <= x <= hi
    assert abs(mid-mid.limit_denominator(x.denominator-1)) > (hi-lo)/2
    print("minimum term",j-2,"denominator digits",len(str(x.denominator)))


def minimum_denominator(lo, hi):
    # Invert the fractional parts until an integer enters the interval.
    stack = []
    while -(-lo // 1) > hi:
        a = lo // 1
        stack.append(a)
        lo, hi = 1/(hi-a), 1/(lo-a)
    x = Q(-(-lo // 1))
    for a in reversed(stack):
        x = a + 1/x
    return x


if __name__ == "__main__":
    from flint import arb, ctx

    check_shared_orders()
    check_width_chain()
    control_v = 0
    previous_right = None
    for k in range(3, 10):
        L, r, w, lower = certificate(k)
        assert 0 < r and r + w < 1
        with ctx.workprec(8*(1 << k) + 100):
            delta = (arb.const_euler() - arb(lower.numerator)/lower.denominator)*L
            assert 0 < delta < arb(w.numerator)/w.denominator
        upper = lower + w/L
        if k >= 7:
            previous_right = check_shifted_window(k, previous_right)
            current = paired_bits(k)
            v, ratio, paired, J, D = current
            assert lower < paired < upper + Q(12*(k+1),17**(1 << k))
            if k > 7:
                control_v = check_transition(k-1, prior, current, control_v)
                assert (v % ratio == 0) == (v == last_v*ratio)
            prior = current
            last_v = v
            print("paired", 1 << k, "leading zeros", D.bit_length()-1-J.bit_length())
            u, R, missed, lo, width = jumps(k)
            check_local_controls(k, L, lo, width)
            assert lo < upper and lower < lo+width
            assert u == ceil(L*lower) == ceil(L*upper)
            if k > 7:
                assert (u % R == 0) == (u == previous*R)
            previous = u
            print("jump", 1 << k, "zero residues:", missed)
        x = minimum_denominator(lower, upper)
        assert lower <= x <= upper
        mid = (lower + upper)/2
        assert abs(mid - mid.limit_denominator(x.denominator-1)) > w/(2*L)
        print(1 << k, int(r*10**6), int((r+w)*10**6), len(str(x.denominator))-1)
    check_finite_fit(previous_right)
