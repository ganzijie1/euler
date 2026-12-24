"""Enclose gamma using two mixed moment signs and check Farey neighbors."""
from flint import arb, arb_series, ctx, fmpq
from contextlib import contextmanager
from math import lcm
from random import Random


@contextmanager
def series_precision(n):
    old = ctx.cap
    try:
        ctx.cap = n
        yield
    finally:
        ctx.cap = old


def finite_part(j, bits):
    total = arb(0)
    fact = 1
    for n in range(1, bits+1):
        fact *= n
        t = arb(1)/(fact*n**j)
        total += t if n%2 else -t
        if t < arb(2)**(-bits):
            return total+arb(0, t)
    raise ArithmeticError("tail")


def neighbors(a, b, high):
    # Last consecutive convergents bracketing both endpoints.
    x, y = a, b
    prev, cur = (0,1), (1,0)
    result = None
    while y:
        h, rem = divmod(x,y)
        x, y = y, rem
        prev, cur = cur, (prev[0]+h*cur[0], prev[1]+h*cur[1])
        if not prev[1]:
            continue
        left, right = sorted((prev, cur), key=lambda z:fmpq(*z))
        l, d = left
        r, e = right
        if l*b < a*d and high*e < r*b:
            assert r*d-l*e == 1
            result = (l,d,r,e)
        else:
            break
    assert result
    return result


def recurrence(n, terms, x):
    """Differentiate the exponential generating expression formally."""
    scaled = [0,x]+[i*terms[i] for i in range(2,n+1)]
    values = [arb(1)]
    for k in range(1,n+1):
        values.append(sum(scaled[i]*values[k-i] for i in range(1,k+1))/k)
    return values[n]


def rational_check(a, high, b, bits):
    # Check the same interval via the finite Binet expansion and atanh(1/3).
    exponent = ((bits+64)//5).bit_length()
    n = 1 << exponent
    h = sum(fmpq(1,i) for i in range(1,n+1))
    k = bits//3+32
    log_lo = sum(fmpq(2,(2*i+1)*3**(2*i+1)) for i in range(k))
    log_hi = log_lo+fmpq(9,4*(2*k+1)*3**(2*k+1))
    shift = h-fmpq(1,2*n)+sum(fmpq.bernoulli(2*i)/(2*i*n**(2*i))
                                for i in range(1,n))
    error = abs(fmpq.bernoulli(2*n))/(2*n*n**(2*n))
    assert fmpq(a,b) < shift-exponent*log_hi-error
    assert shift-exponent*log_lo+error < fmpq(high,b)


def certify(j=1024, bits=5000):
    assert j%2 == 0 and j>=4
    with ctx.workprec(bits+160), series_precision(j+2):
        even = finite_part(j,bits+80)
        odd = finite_part(j+1,bits+80)
        terms = [0,0]+[arb(i).zeta()/i for i in range(2,j+2)]
        def coefficients(q):
            terms[1] = q
            values = arb_series(terms, prec=j+2).exp()
            assert values.prec >= j+2
            return values
        q = arb(1)/2
        for _ in range(bits.bit_length()+2):
            t = coefficients(q)
            q = (q-(t[j]-even)/t[j-1]).mid()
        b = 1 << bits
        mid = int((b*q).floor().unique_fmpz())
        a, high = mid-2,mid+2
        assert 0 < a < high < b
        assert coefficients(arb(a)/b)[j] < even
        assert coefficients(arb(high)/b)[j+1] > odd
        assert recurrence(j,terms,arb(a)/b) < even
        assert recurrence(j+1,terms,arb(high)/b) > odd
        rational_check(a,high,b,bits)
        l,d,r,e = neighbors(a,b,high)
        print("orders",j,j+1,"width power",2-bits,"denominator lower bound bits",(d+e).bit_length()-1)
        return a,high,b,l,d,r,e


def check_three_orders():
    with ctx.workprec(1450), series_precision(99):
        terms = [0,0]+[arb(i).zeta()/i for i in range(2,99)]
        lower = [0]+[finite_part(j,1400) for j in range(1,99)]
        for q, first in [(arb.const_euler(),None),(arb(1)/2,1),(arb(3)/5,2),
                         (arb(577)/1000,3),(arb(228)/395,7)]:
            terms[1] = q
            values = arb_series(terms,prec=99).exp()
            assert values.prec == 99
            h = [values[i]-lower[i] for i in range(99)]
            tests = [(3*j+6)*h[j]*h[j+2]-(3*j+5)*h[j+1]**2 for j in range(1,97)]
            assert all(x<0 or x>0 for x in tests)
            assert next((i for i,x in enumerate(tests,1) if x>0),None) == first
        print("three-order signs checked",5*len(tests))


def check_cancellation():
    from math import factorial
    from sympy import primerange
    E = [fmpq(1)]
    for k in range(1,53):
        E.append(E[-1]+fmpq((-1)**k,factorial(k)))
    primes = list(primerange(130,258))
    count = 0
    for n in range(6,49):
        weights = [n*(3*n*n-n-1),-(n-1)*(4*n-1)*(n+1),
                   (n+2)*(n*n-3*n-1),(n+1)*(n+3)]
        assert not sum(w*E[n-i]*E[n+i] for i,w in enumerate(weights))
        value = sum(w*(E[n-i-1]*E[n+i]+E[n-i]*E[n+i-1])
                    for i,w in enumerate(weights))
        num = n**5+7*n**4+11*n**3-3*n*n-15*n-1
        mul = n**6+9*n**5+24*n**4+15*n**3-22*n*n-25*n-1
        assert value*factorial(n)**2*(n+1)*(n+2) == num-mul*(-1)**n*factorial(n)*E[n]
        assert value
        count += sum(int(value.numer())%p != 0 for p in primes)
    print("nonzero second residues",count,"of",43*len(primes))


def check_depth(n=32, cutoff=257, depth=3, bands=2, symmetric=False):
    from flint import fmpz_mat
    from sympy import primerange
    from math import factorial, gcd
    d = ((depth+1)**2//4 if symmetric else depth*(depth+1)//2)*bands
    assert n-d >= depth and cutoff//(bands+1) > n+d
    def sequence(h,q):
        t = [0,q]+[sum(fmpq(1,l**k) for l in range(1,h+1)) for k in range(2,n+d+1)]
        f = [fmpq(1)]
        for k in range(1,n+d+1):
            f.append(sum(t[i]*f[k-i] for i in range(1,k+1))/k)
        return f
    rows = []
    for h in range(1,bands+1):
        f = sequence(h,0)
        for a in range(depth):
            for b in range(a if symmetric else 0,depth-a):
                row = [f[n-i-a]*f[n+i-b] for i in range(d+1)]
                if symmetric and a != b:
                    row = [x+f[n-i-b]*f[n+i-a] for i,x in enumerate(row)]
                scale = lcm(*(int(x.denom()) for x in row))
                rows.append([int(x*scale) for x in row])
    kernel,dim = fmpz_mat(rows).nullspace()
    assert dim > 0
    weights = [int(kernel[i,0]) for i in range(d+1)]
    scale = gcd(*weights)
    weights = [x//scale for x in weights]
    assert all(sum(x*y for x,y in zip(row,weights)) == 0 for row in rows)
    v = sequence(cutoff,fmpq(3,5))
    for k in range(n-d,n+d+1):
        v[k] -= sum(fmpq((-1)**(l-1),factorial(l)*l**k) for l in range(1,n+d+1))
    result = sum(w*v[n-i]*v[n+i] for i,w in enumerate(weights))
    assert result
    losses = []
    den = int(result.denom())
    for p in primerange(cutoff//(bands+1)+1,cutoff+1):
        loss = 2*n
        while den%p == 0:
            den //= p
            loss -= 1
        assert loss >= depth
        losses.append(loss)
    print("depth certificate",dim,len(losses),min(losses),max(losses),
          max(abs(x).bit_length() for x in weights),int(result.denom()).bit_length())
    return weights


def check_residue_rows():
    from flint import nmod_mat
    p = 1000003
    for d, indices in [(1,[2,16]),(2,[4,64,1024])]:
        rows = []
        for h in indices:
            # f_h coefficients from the logarithmic derivative.
            terms = [0]*35
            for k in range(1,h+1):
                inv = pow(k,-1,p)
                power = inv
                for i in range(2,35):
                    power = power*inv % p
                    terms[i] = (terms[i]+power) % p
            f = [1]
            for n in range(1,35):
                f.append(sum(f[n-i]*terms[i] for i in range(1,n+1))*pow(n,-1,p)%p)
            rows.append(f)
        for n in range(6,33):
            matrix = nmod_mat([[f[n-i]*f[n+i]%p for i in range(d+1)] for f in rows],p)
            assert matrix.det(), (d,n)
    print("residue determinants checked",54)


def check_denominators():
    rng = Random(617)
    total = 0
    for j in range(2,26):
        for _ in range(10):
            t = [fmpq(0)]+[fmpq(rng.randrange(-20,21),rng.randrange(1,121))
                            for _ in range(j)]
            values = [fmpq(1)]
            for n in range(1,j+1):
                values.append(sum(t[k]*values[n-k] for k in range(1,n+1))/n)
            u = lcm(*(int(x.denom()) for x in t))
            v = lcm(*(int(x.denom()) for x in values))
            for k in range(1,j+1):
                den = int(t[k].denom())
                assert (u*v)**k % den**(j+1) == 0
                for length in (1,2,j//2,j):
                    tail = lcm(*(int(x.denom()) for x in values[-length:]))
                    power = j-length+1
                    assert tail**(k*(length+1))*u**(k*power) >= den**((length+1)*power)
                    total += 1
    print("joint and window bounds checked",total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    check_three_orders()
    check_cancellation()
    check_depth()
    check_depth(symmetric=True)
    check_residue_rows()
    check_denominators()
    certify(64,130)
    certify()
