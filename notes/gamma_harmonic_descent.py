"""Remove large prime powers without increasing the harmonic cutoff."""
from fractions import Fraction as F
from math import comb, isqrt, lcm
from notes.gamma_sondow_cone import prime


def correction(delta, M):
    """Represent delta by integer multiples of H_i - H_(i-1)."""
    D = lcm(*range(1,M+1))
    a = delta*D
    assert a.denominator == 1 and abs(delta) <= 1
    a = int(a)
    terms = {}
    for p in range(2,M+1):
        if not prime(p):
            continue
        q = p
        while q*p <= M:
            q *= p
        c = a*pow(D//q,-1,q) % q
        if 2*c > q:
            c -= q
        terms[q] = c
    rem = a-sum(c*(D//q) for q,c in terms.items())
    assert rem % D == 0
    terms[1] = rem//D
    assert sum(F(c,q) for q,c in terms.items()) == delta
    assert abs(terms[1])*2 <= 2+len(terms)-1
    return terms


def exceptional(value, K):
    """At most one grid point of denominator <= limit can be this close."""
    grid = lcm(*range(1,K+1))
    radius = F(K+2,2**K)
    limit = isqrt((2**K-1)//(2*(K+2)))
    assert 2*radius*limit**2 < 1
    if not limit:
        return limit,None
    best = value.limit_denominator(limit)
    if abs(best-value) <= radius and grid % best.denominator == 0:
        return limit,best
    return limit,None


def descend(value, M, K, tight=False):
    assert 2 <= K < M and lcm(*range(1,M+1)) % value.denominator == 0
    steps = []
    for p in range(2,M+1):
        if prime(p):
            q = p
            while q <= M:
                if q > K:
                    steps.append((q,p))
                q *= p
    result = value
    grid = lcm(*range(1,M+1))
    changed = 0
    for q,p in sorted(steps,reverse=True):
        if tight:
            grid //= p
            target = round(value*grid)
            delta = (result*grid-target)*p
            assert delta.denominator == 1 and abs(delta) <= (p+1)//2
            changed += bool(delta)
            result = F(target,grid)
            continue
        if result.denominator % q:
            continue
        k = (q+1)//2
        D = q*comb(q-1,k-1)
        assert D%q == 0 and (D//q)%p
        unit = result.denominator//q
        c = (-result.numerator*(D//q)*pow(unit,-1,p))%p
        if c > p//2:
            c -= p
        result += F(c,D)
        assert result.denominator % q != 0
        changed += 1
    assert lcm(*range(1,K+1)) % result.denominator == 0
    if tight:
        assert abs(result-value)*2*grid <= 1
    assert abs(value-result) <= F(K+2,2**K)
    return result,changed


if __name__ == '__main__':
    for j in range(4,14):
        M = 2**j
        H = sum((F(1,i) for i in range(1,M//2+1)),F())
        y = H-(j-1)*sum((F(1,i) for i in range(M//2+1,M+1)),F())
        limit,candidate = exceptional(y,M//4)
        print('uniform',M,limit.bit_length(),candidate is not None)
        if j >= 6:
            assert candidate is None
        if j == 13:
            from notes.gamma_laguerre_interval import minimum, dyadic
            radius = F(2050,2**2048)
            assert minimum(y-2*radius,y+2*radius).denominator.bit_length() == 1018
            assert y-radius-dyadic(4)[1] > F(1,2048)
        if j > 10:
            continue
        z,count = descend(y,M,M//4)
        w,_ = descend(y,M,M//4,True)
        terms = correction(w-y,M)
        print(M,count,y.denominator.bit_length(),z.denominator.bit_length(),
              w.denominator.bit_length(),max(map(abs,terms.values())))
