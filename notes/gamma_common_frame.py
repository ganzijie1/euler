"""Simultaneous rational jets on the upper prime band."""
from math import comb, factorial, gcd, isqrt, lcm, prod
from fractions import Fraction as Q
from sympy import factorint, primerange
from flint import arb, ctx


def check_harmonic_tree():
    for p in primerange(2, 4096):
        counts = [0] * p
        h = 0
        counts[0] = 1
        for r in range(1, p):
            h = (h + pow(r, -1, p)) % p
            counts[h] += 1
        assert max(counts)**4 <= p**3, p

    harmonics = [Q(0)]
    for i in range(1, 2001):
        harmonics.append(harmonics[-1] + Q(1, i))
        for p in (2, 3, 5, 7, 11, 13):
            for a in (1, 2, 3):
                if (2 * harmonics[i]).denominator % p**a:
                    prefix = i // p**(a + int(p == 2))
                    assert harmonics[prefix].numerator % p == 0, (p, a, i)


def first_hit(i,y,M):
    h = sum(Q(2,j) for j in range(1,i+1))
    B = h.denominator//(h.denominator & -h.denominator)
    c = B*(h-y)
    L = B*M
    C = c.numerator*pow(c.denominator,-1,L)%L
    with ctx.workprec(5*L.bit_length()+128):
        x = (B*arb.const_euler()-C)/L
        z = x
        a,b,s,t = 0,1,1,0
        while True:
            k = int(z.floor().unique_fmpz())
            a,b,s,t = b,a+k*b,t,s+k*t
            error = abs(t*x-b)*L
            if error<1:
                assert error>0
                break
            assert error>1
            z = 1/(z-k)
        assert abs(a*t-b*s)==1
        cap = t
        while True:
            # The coefficient of (a,s) is bounded by the determinant with (b,t).
            radius = (cap+t)//L
            hits = []
            for u in range(-radius,radius+1):
                for v in range((-u*s)//t+1,(cap-u*s)//t+1):
                    j = u*s+v*t
                    k = u*a+v*b
                    if gcd(j,M)!=1 or gcd(j,k)!=1:
                        continue
                    err = abs(j*x-k)*L
                    if err>1:
                        continue
                    assert 0<err<1
                    value = Q(C*j+L*k,B*j)
                    diff = h-value-y
                    assert value.denominator==B*j
                    assert diff.numerator%M==0 and gcd(diff.denominator,M)==1
                    hits.append((B*j,value))
            if hits:
                q,value = min(hits)
                print("node, minimum bits, denominator:",i,q.bit_length(),q)
                return value
            cap *= 2


def adjacent(n, depth, primes, signed, D):
    P = prod(primes)
    L = lcm(*range(1,n+1))//P
    delta = [0]*(n+1)
    remainder = 1
    for p,e in factorint(L).items():
        j = int(p**e)
        band = prod(q for q in primes if q<=j)
        unit = band*(L//j)
        digit = pow(unit,-1,j)
        delta[j] = digit*band
        remainder -= digit*unit
    assert remainder%L==0
    delta[1] = remainder//L
    assert max(map(abs,delta))<=n*P
    moved = [x+P**depth*y for x,y in zip(signed,delta)]
    for j in range(1,n+1):
        for p in primes:
            assert (moved[j]-signed[j])%p**(depth+int(j>=p))==0
    def scalar(row):
        return sum(Q(row[j],D*j) for j in range(1,n+1))
    start = scalar(signed)
    assert D*L%start.denominator==0
    assert scalar(moved)-start==Q(P**depth,D*L)
    harmonic = sum(Q(1,j) for j in range(1,n+1))
    for p in primes:
        local = harmonic+Q(factorial(p-1)*comb(n,p),p)
        assert (start-local).numerator%p**depth==0
        wilson = (factorial(p-1)+1)//p
        assert (start-wilson).numerator%p==0
    i = isqrt(n)
    if n==i*(i+1):
        twice = sum(Q(2,j) for j in range(1,i+1))
        assert D*L%(twice-start).denominator==0
        assert abs((twice-start)-(twice-harmonic))<=harmonic*max(abs(x-D) for x in signed)/D
        return twice-start


def check(n, bits, depth=1, *, observations=None):
    assert depth>=1
    primes = list(primerange(n//2+1,n+1))
    P = prod(primes)
    D = 1 << ((P**(depth+1)).bit_length()+bits)
    defects = []
    signed = []
    for j in range(n+1):
        f = factorial(j)
        # Clear the one p-factor when the coefficient has crossed p.
        a,m = 0,1
        for p in primes:
            modulus = p**(depth+int(j>=p))
            target = (-1)**j
            if j>=p:
                target -= (-1)**(j-p)*(f//factorial(j-p)//p)
            a += m*((D*target-a)*pow(m,-1,modulus)%modulus)
            m *= modulus
        b = a+m*((D*(-1)**j-a+m//2)//m)
        v = Q(b,D*f)
        for p in primes:
            local = Q((-1)**j,f)
            if j>=p:
                local -= Q((-1)**(j-p),p*factorial(j-p))
            diff = v-local
            assert v.denominator%p and diff.numerator%(p**depth)==0 and diff.denominator%p
        defects.append(abs(b-D*(-1)**j))
        signed.append((-1)**j*b)
    assert P//primes[0]<=defects[primes[0]]
    row = [v-D for v in signed]
    for _ in range(depth):
        row = [0]+[j*(row[j]-row[j-1]) for j in range(1,n+1)]
    for j,v in enumerate(row):
        for p in primes:
            if j>=p:
                assert (v+D*p**depth)%p**(depth+1)==0
            else:
                assert v%p**depth==0
    L = 117*n//137
    jump_bound = P**depth*prod(p for p in primes if p<=L)
    constant_bound = lcm(P**depth,*range(L,n+1))
    grouped = prod(p for p in primerange(2,n//6+1))
    for d in range(2,6):
        grouped *= prod(primerange(117*n//(137*d)+1,n//d+1))
    assert constant_bound%(P**depth*grouped)==0
    assert 2*(2*n)**depth*max(defects)>=min(jump_bound,2*constant_bound)
    assert max(defects)<=P**(depth+1)//2
    assert (max(defects)<<bits)<D
    z = adjacent(n,depth,primes,signed,D)
    if observations is not None and z is not None:
        observations[isqrt(n)] = z
    return n, depth, P.bit_length(), max(defects).bit_length(),D.bit_length()-1


def full_overlap():
    values = {}
    count = 0
    for i in range(4,16):
        n = i*(i+1)
        primes = list(primerange(3,n+1))
        P = prod(primes)
        # Scalar CRT representative, with a dyadic real approximation.
        D = 1 << (P.bit_length()+32)
        target = sum(Q(1,j) for j in range(1,n+1))
        a = 0
        for p in primes:
            block = P//p
            a += D*((factorial(p-1)+1)//p)*block*pow(block,-1,p)
        y = Q(a+P*round((D*target-a)/P),D)
        h = sum(Q(2,j) for j in range(1,i+1))
        z = h-y
        for p in primes:
            assert (y-(factorial(p-1)+1)//p).numerator%p==0
        odd = h.denominator
        while odd%2==0:
            odd //= 2
        assert z.denominator%odd==0
        for j,(old,prime_product) in values.items():
            diff = y-old
            assert diff>0 and diff.numerator%prime_product==0
            count += 1
        values[i] = y,P
    return count


def factorial_overlap():
    previous = []
    count = 0
    for i in range(3,10):
        n = i*(i+1)
        modulus = factorial(n)
        modulus //= modulus & -modulus
        residues = [0]*(n+1)
        for p,h in factorint(modulus).items():
            power = int(p**h)
            block = modulus//power
            projector = block*pow(block,-1,power)
            u = [Q(1)]
            for j in range(1,n+1):
                k = 1
                v = Q(0)
                while k<=j:
                    v -= u[j-k]
                    k *= p
                u.append(v/j)
                assert u[j].denominator%p
                residues[j] += projector*u[j].numerator*pow(u[j].denominator,-1,power)
        D = 1 << ((modulus*factorial(n)).bit_length()+32)
        y = Q(0)
        for j in range(1,n+1):
            target = Q((-1)**j,factorial(j))
            b = D*residues[j]
            b += modulus*round((D*target-b)/modulus)
            assert (b-D*residues[j])%modulus==0
            assert abs(Q(b,D)-target)*factorial(j)<Q(1,1<<32)
            y += Q((-1)**j*factorial(j-1)*b,D)
        for old,divisor in previous:
            diff = y-old
            assert diff>0 and diff.numerator%divisor==0
            count += 1
        value = first_hit(i,y,modulus)
        target_y = sum(Q(2,j) for j in range(1,i+1))-value
        H = sum(Q(1,j) for j in range(1,n+1))
        drift = target_y/H-1
        lifted = [Q(0)]*(n+1)
        for j in range(2,n+1):
            ideal = (-1)**j*(1+drift)/factorial(j)
            b = D*residues[j]
            lifted[j] = Q(b+modulus*round((D*ideal-b)/modulus),D)
        lifted[1] = sum((-1)**j*factorial(j-1)*lifted[j] for j in range(2,n+1))-target_y
        for j in range(1,n+1):
            diff = lifted[j]-residues[j]
            assert diff.numerator%modulus==0 and gcd(diff.denominator,modulus)==1
            assert abs((-1)**j*factorial(j)*lifted[j]-1)<=abs(drift)+H/2**32
        previous.append((y,modulus))
    return count


def overlap(depth):
    observations = {}
    count = 0
    for j in range(4,16):
        check(j*(j+1),32,depth,observations=observations)
        for i in range(4,j):
            if j*(j+1)>=2*i*(i+1):
                continue
            shared = prod(primerange(j*(j+1)//2+1,i*(i+1)+1))
            shift = sum(Q(2,k) for k in range(i+1,j+1))
            a,b = observations[i],observations[j]
            delta = b-a-shift
            assert 0<abs(delta)<2*shift
            assert delta.numerator%shared==0
            assert shared<2*shift.numerator*lcm(a.denominator,b.denominator)
            count += 1
    return count


if __name__ == "__main__":
    check_harmonic_tree()
    print("factorial overlap checks",factorial_overlap())
    print("full overlap checks",full_overlap())
    print("overlap checks",sum(overlap(h) for h in (1,2,3)))
    for n in (20,40,42,80,90,156,160):
        for depth in (1,2,3):
            print(check(n,32,depth))
