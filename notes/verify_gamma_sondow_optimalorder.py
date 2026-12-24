"""Exact checks of the two-order construction, including reduced denominators."""
from fractions import Fraction as Q
from math import comb, prod, lcm
from sympy import primerange
from flint import arb, ctx


def realize(N,r):
    divisors = [N*comb(N-1,i-1) for i in range((N+2)//3,2*N//3+1)]
    multiples = [1]
    for d in divisors:
        multiples.append(lcm(multiples[-1],d))
    assert multiples[-1] == lcm(*range(1,N+1))
    rem = r
    terms = []
    for j in range(len(divisors)-1,0,-1):
        d = divisors[j]
        ratio = multiples[j+1]//multiples[j]
        x = rem*multiples[j+1]
        assert x.denominator == 1
        w = (x.numerator*pow(multiples[j+1]//d,-1,ratio))%ratio
        terms.append((w,d))
        rem -= Q(w,d)
    assert rem >= 0 and (rem*divisors[0]).denominator == 1
    terms.append((int(rem*divisors[0]), divisors[0]))
    assert sum(Q(w,d) for w,d in terms) == r
    return terms


def correct(N, mass, R, bound, s):
    q = lcm(*range(1,s+1))
    a = (q*(R-bound))//1
    r = R-Q(a,q)
    assert bound <= r < bound+Q(1,q)
    realize(N,r)
    result = q*mass*arb.const_euler()-a
    assert result > 0 and result < 1+2*q*arb(bound.numerator)/bound.denominator
    test = q*(R-bound)-a < 1-2*q*bound
    assert not test or result < 1
    print('  s, q, scaled, certificate:',s,q,result.str(8),test)


def check(h, k, b, scale=1):
    m = 2**b
    assert h < k < m
    mass = scale*prod(int(p)**((h-1)//(p-1)) for p in primerange(2, h+1))
    c = [Q(1)]
    for i in range(1, k):
        c.append(-sum(c[i-j]/(j+1) for j in range(1, i+1)))
    assert all((mass*x).denominator == 1 for x in c[:h])
    # Rows indexed by total degree in u,v, columns by degree in u.
    rows = [[Q(0)]*(n+1) for n in range(k+1)]
    rows[h] = [mass]+[mass*c[h-a] for a in range(1, h+1)]
    raw = [r.copy() for r in rows]
    E = 4*k**3
    for n in range(h, k+1):
        z = mass*((c[n] if n < k else 1)-int(n == h))
        rows[n][0] += round(z)
        raw[n][0] += z
    for n in range(h+1, k+1):
        for a in range(2, n+1):
            z = mass*c[n-a]/a
            for table, w in ((raw, z), (rows, round(z))):
                table[n-1][a-1] -= a*w
                table[n][a] += a*w
                table[n-1][0] += w
                table[n][1] -= w
    assert not any(any(row) for row in raw[:k])
    assert raw[k] == [mass]+[mass*c[k-a] for a in range(1, k+1)]
    assert sum(abs(x-y) for r,s in zip(rows,raw) for x,y in zip(r,s)) <= E
    rows[h][0] += E
    # Expand in x,t independently and recover the fiber identity.
    diagonal = [0]*(k+1)
    fiber = [Q(0)]*(k+1)
    for n, row in enumerate(rows):
        for a, value in enumerate(row):
            assert value.denominator == 1
            for i in range(a+1):
                for j in range(n-a+1):
                    coeff = int(value)*(-1)**(i+j)*comb(a,i)*comb(n-a,j)
                    if i:
                        fiber[j] += Q(coeff,i)
                        fiber[j+i] -= Q(coeff,i)
                    else:
                        diagonal[j] += coeff
    assert sum(diagonal) == mass and fiber == [-mass,mass]+[0]*(k-1)
    harmonic = [Q(0)]
    for j in range(1, 2*m+k):
        harmonic.append(harmonic[-1]+Q(1,j))
    R = sum(x*((b+1)*harmonic[m-1+j]-b*harmonic[2*m-1+j])
            for j,x in enumerate(diagonal))
    assert lcm(*range(1,2*m+k)) % R.denominator == 0
    forced = prod(p for p in primerange(m+k,2*m) if mass%p)
    assert R.denominator % forced == 0
    ctx.prec = mass.bit_length()+4*m+64
    I = mass*arb.const_euler()-arb(R.numerator)/R.denominator
    bound = 2*(b+1)*(Q(mass,k*comb(m+k-1,k))+Q(E,h*comb(m+h-1,h)))
    assert I > 0 and I < arb(bound.numerator)/bound.denominator
    print(h,k,m,I.str(6),R.denominator.bit_length(),forced.bit_length())
    if scale == 1 and h >= 10:
        for s in (1,h):
            correct(2*m+k, mass, R, bound, s)
    return R, I


def uniform(h,k,b,L):
    m = 2**b
    B = prod(int(p)**((h-1)//(p-1)) for p in primerange(2,h+1))
    c = [Q(1)]
    for i in range(1,k):
        c.append(-sum(c[i-j]/(j+1) for j in range(1,i+1)))
    c.append(Q(1))
    def shifted(n):
        return sum(Q(1,i) for i in range(1,n))-sum(
            c[j]/(j*comb(n+j-1,j)) for j in range(1,k+1))
    X = B*((b+1)*shifted(m)-b*shifted(2*m))
    err = 2*(b+1)*Q(B,k*comb(m+k-1,k))
    V = L*err+2*(b+1)*Q(4*k**3,h*comb(m+h-1,h))
    approx = X.limit_denominator(L)
    p,q = approx.numerator,approx.denominator
    assert abs(q*X-p)*L <= 1 and q*V >= 1
    j = -((-3*q*V)//1)
    ell = (j*pow(p,-1,q))%q
    a = (ell*p-j)//q
    assert 1 <= ell <= L
    R,I = check(h,k,b,ell)
    assert 2*V <= R-a and R-a+V <= 6*V
    assert Q(1,L)+L*err < V
    terms = realize(2*m+k,R-a)
    print('  M, a, nonzero terms:',ell*B,a,sum(w>0 for w,d in terms))
    assert I+arb((R-a).numerator)/(R-a).denominator > 0
    print('  scale, V, corrected:',ell,float(V),float(R-a)+float(I))


if __name__ == "__main__":
    for args in [(1,2,2),(2,4,3),(4,8,4),(6,16,5),(10,24,6),(14,32,7),(20,48,8)]:
        check(*args)
    uniform(14,32,7,10**17)
    uniform(20,48,8,10**28)
