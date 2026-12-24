"""Use comparison polynomials with the original Binet moments."""
from flint import fmpq, fmpq_poly, arb, ctx
from math import comb, lcm
from sympy import primerange


def comparison(j):
    if j == 0:
        return fmpq_poly([1])
    x = fmpq_poly([0,1])
    prev, poly = fmpq_poly([1]), x
    for h in range(1,2*j):
        prev, poly = poly, x*poly-fmpq(h*(h+1),16)*prev
    return fmpq_poly(poly.coeffs()[::2])


def resultant(j):
    r = comparison(j)
    square = r*r
    moments = [abs(fmpq.bernoulli(2*i+2))/(2*i+2) for i in range(2*j)]
    b = fmpq_poly([-sum(square[h]*moments[h-i-1] for h in range(i+1,2*j+1))
                   for i in range(2*j)])
    value = r.resultant(b)
    assert value > 0
    return value


def trial(j, n, dilation=1, *, check_primes=True):
    x = fmpq_poly([0,1])
    r = comparison(j)(x/(dilation**2))
    base = n//dilation
    c = sum(comb(2*base-1,i)*comb(2*base+2*j-i,2*j-i)
            for i in range(min(2*j,2*base-1)+1))
    den = r(-n*n)**2
    if dilation == 1 and check_primes:
        assert all(int(den.numer())%p for p in primerange(4*j+2,2*n+1) if c%p)
    quotient, rest = divmod(den-r*r, x+n*n)
    assert not rest
    value = sum(b*abs(fmpq.bernoulli(2*i+2))/(2*i+2)
                for i,b in enumerate(quotient.coeffs()))/den
    return value, fmpq(2*j+1,8*c*c*n*n)


def check_pole_band():
    forced = exceptional = 0
    multi = 0
    for j in range(2,33):
        r = comparison(j)
        for k in range(4,9):
            n = 2**k
            coeff = sum(comb(2*n-1,i)*comb(2*n+2*j-i,2*j-i)
                        for i in range(min(2*j,2*n-1)+1))
            z = -n*n
            f = trial(j,n)[0]
            g = trial(j,2*n,2)[0]
            y = f+k*(f-g)+sum(fmpq(1 if i<=n else -k,i)
                                for i in range(1,2*n+1))-fmpq(k+2,4*n)
            for p in primerange(3,2*j+2):
                if p*p <= 2*n:
                    continue
                d = (p-1)//2
                blocks = 2*j//p
                if not blocks or p <= 2*blocks+1 or 2*j >= (2*blocks+1)*d:
                    continue
                x = fmpq_poly([0,1])
                a, rem = divmod(r*r,(x**d-(-1)**d)**(2*blocks))
                assert all(int(v.numer())%p == 0 for v in rem.coeffs())
                assert int((2*blocks*p*r(z)**2*(f+k*(f-g))+a(z)).numer())%p == 0
                if not int(a(z).numer())%p:
                    assert coeff%p == 0
                    exceptional += 1
                    continue
                power = p
                while not int(r(z).numer())%(power*p):
                    power *= p
                assert power >= p**blocks
                multi += blocks >= 2
                assert int(y.denom())%(p*power**2) == 0
                assert int(y.denom())%(p*p*power**2) != 0
                forced += 1
    print("forced poles",forced,"exceptional",exceptional,"multiple blocks",multi)


def check_prime_powers():
    def valuation(m, p):
        assert m
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        return e

    checked = drops = extra = 0
    for p, a in [(3,2),(3,3),(3,4),(3,5),(5,2),(5,3),(7,2),(11,2)]:
        power = p**a
        h = (p-1)//2 * power
        for r in range(h % 2, p, 2):
            j = (h+r)//2
            for k in range(2,9):
                n = 2**k
                def coefficient(m):
                    return sum(comb(2*n-1,i)*comb(2*n+m-i,m-i)
                               for i in range(min(m,2*n-1)+1))
                harmonic = sum(fmpq(1 if i<=n else -k,i) for i in range(1,2*n+1))
                y = harmonic - fmpq(k+2,4*n) + (k+1)*trial(j,n)[0] - k*trial(j,2*n,2)[0]
                e = valuation(coefficient(2*j), p)
                loss = power+a+2*e - valuation(int(y.denom()), p)
                if coefficient(r) % p == 0:
                    assert loss >= 1, (p,a,r,k)
                    drops += 1
                    continue
                assert loss == 0, (p,a,r,k)
                checked += 1
                extra += e > 0
    print("prime powers", checked, "strict drops", drops, "extra factors", extra)


def check_ternary_coverage():
    for a in range(1,11):
        power = 3**a
        hits = 0
        for m in range(power+1,3*power,2):
            l,b = divmod(m,3)
            u,v = l+(b==1),2*l+2*(b==2)
            hit = all(u//3**i%3+(v-1)//3**i%3 >= 2 for i in range(a))
            if a <= 6:
                raw = sum(comb(v-1,h-1-u) for h in range(power,m+1,power))
                assert hit == bool(raw%3), (a,m)
            hits += hit
        assert hits == comb(a+2,2), (a,hits)
    print("ternary coverage verified through a=10")


def check_ternary():
    hits = drops = 0
    fixed = simple = deep = 0
    for m in range(4,244,2):
        a, power = 1, 3
        while 3*power <= m:
            a, power = a+1, 3*power
        l,b = divmod(m,3)
        u,v = l+(b==1), 2*l+2*(b==2)
        residue = sum(comb(v-1,h-1-u) for h in range(power,m+1,power)
                      if h > u) % 3
        slope = sum(comb(v-2,h-1-u) for h in range(power,m+1,power)
                    if h > u) % 3
        r = comparison(m//2)
        base = trial(m//2,1)[0]*r(-1)**2*3**(a+1)
        if not residue:
            if slope:
                simple += 1
            elif int(base.numer())%9:
                fixed += 1
            else:
                deep += 1
        for k in (2,4,5):
            n,j = 2**k,m//2
            y = (k+1)*trial(j,n)[0] - k*trial(j,2*n,2)[0]
            scaled = y*comparison(j)(-n*n)**2*3**(a+1)
            assert int(scaled.denom())%3
            assert (int(scaled.numer())+residue*int(scaled.denom()))%3 == 0, (m,k)
            assert int((scaled-base-3*k*slope).numer())%9 == 0, (m,k)
            hits += bool(residue)
            drops += not residue
    print("ternary sharp", hits, "strict drops", drops)
    print("one lost for all k", fixed, "simple lifts", simple, "at least two", deep)


def check_comparable_losses():
    def v3(x):
        assert x
        e = 0
        while x%3 == 0:
            x //= 3
            e += 1
        return e

    for a in range(4,8):
        w = a | 1
        l = 3**(a-1)+w
        j = 3*l//2
        k = j.bit_length()-1
        n = 2**k
        g = sum(3**s > 3*w+2*a for s in range(1,a))
        y = (k+1)*trial(j,n)[0]-k*trial(j,2*n,2)[0]
        r = comparison(j)(-n*n)
        scaled = 3**(a+1)*r*r*y
        assert int(scaled.denom())%3
        loss = v3(int(scaled.numer()))
        z = y+sum(fmpq(1 if i<=n else -k,i) for i in range(1,2*n+1))-fmpq(k+2,4*n)
        pole = v3(int(z.denom()))
        assert loss >= g and pole == 2*v3(int(r.numer()))+a+1-loss
        print("j, N, bound, loss, pole", j,n,g,loss,pole)


def check_beta_loss():
    def v3(x):
        assert x
        e = 0
        while x%3 == 0:
            x //= 3
            e += 1
        return e

    for l in (90,108,162,216,270,324):
        m = 3*l
        j = m//2
        a = 0
        while 3**(a+1) <= m:
            a += 1
        d = v3(l)
        digits = [(l//3**i)%3 for i in range(a)]
        assert 3**d >= (3*a if 2 in digits else a)
        k = j.bit_length()-1
        n = 2**k
        y = (k+1)*trial(j,n)[0]-k*trial(j,2*n,2)[0]
        scaled = 3**(a+1)*comparison(j)(-n*n)**2*y
        beta = fmpq(3**a,4*l*comb(m,l))
        delta = scaled/beta-1
        assert int(delta.numer())%3 == 0
        z = y+sum(fmpq(1 if i<=n else -k,i) for i in range(1,2*n+1))-fmpq(k+2,4*n)
        c = sum(comb(2*n-1,i)*comb(2*n+m-i,m-i) for i in range(min(m,2*n-1)+1))
        assert v3(int(z.denom())) == m-sum(digits)+1+d+v3(comb(m,l))+2*v3(c)
        print("l, loss, pole",l,a-d-v3(comb(m,l)),v3(int(z.denom())))


def check_odd_beta():
    for p,l in [(5,25),(5,50),(5,150),(7,14),(7,28),(11,22),(5,225)]:
        d = (p-1)//2
        m = p*d*l
        j = m//2
        a = 0
        while p**(a+1) <= p*l:
            a += 1
        t = 0
        while l%p**(t+1) == 0:
            t += 1
        assert m == 2*j and p**t >= 2*a+2
        k = j.bit_length()-1
        n = 2**k
        y = (k+1)*trial(j,n)[0]-k*trial(j,2*n,2)[0]
        r = comparison(j)(-n*n)
        beta = fmpq(p**a,2*d*(p-1)*l*comb(p*l,l))
        ratio = p**(a+1)*r*r*y/beta
        assert int((ratio-1).numer())%p == 0
        z = y+sum(fmpq(1 if i<=n else -k,i) for i in range(1,2*n+1))-fmpq(k+2,4*n)
        pole = p**(a+1)*r*r*z/beta
        assert int(pole.numer())%p and int(pole.denom())%p
        loss = 0
        while int(beta.numer())%p**(loss+1) == 0:
            loss += 1
        print("p, L, loss",p,l,loss)


def check_beta_shift():
    for p,l,r,k in [(7,14,2,7),(11,22,2,1),(11,22,4,9)]:
        d = (p-1)//2
        j = (p*d*l+r)//2
        n = 2**k
        assert r < d and p**2 <= p*l < p**3 and l%p == 0
        y = (k+1)*trial(j,n)[0]-k*trial(j,2*n,2)[0]
        beta = fmpq(p**2,2*d*(p-1)*l*comb(p*l,l))
        ratio = p**3*comparison(j)(-n*n)**2*y/beta
        tail = comparison(r//2)(-n*n)**2
        assert int((ratio-tail).numer())%p == 0
        print("p, shift, unit",p,r,bool(int(tail.numer())%p))


def check_negative_shifts():
    totals = {r: arb(0) for r in range(2,11,2)}
    for p in primerange(11,1601):
        inv = pow(16,-1,p)
        c0,c1,b0,b1 = 1,0,0,1
        for i in range(1,p):
            if p-i in totals and b1:
                totals[p-i] += 2*arb(p).log()/(p-1)
            w = i*(i+1)*inv
            c0,c1,b0,b1 = c1,(-w*c0)%p,b1,(c1-w*b0)%p
    assert min(totals.values()) > arb(91)/10
    assert 2*(arb(32).log()+16*(arb(33)/31).log()) < 9
    print(totals)


def check_shift_pairs():
    tested = pairs = 0
    for p in primerange(11,1601):
        inv = pow(16,-1,p)
        c0,c1,b0,b1 = 1,0,0,1
        odd = 0
        bad = []
        for i in range(1,p):
            if i%2:
                odd = (odd+pow(i,-1,p))%p
                assert bool(odd) == bool(b1)
                tested += 1
                if not b1:
                    bad.append(p-i)
            w = i*(i+1)*inv
            c0,c1,b0,b1 = c1,(-w*c0)%p,b1,(c1-w*b0)%p
        for s,r in zip(bad,bad[1:]):
            diff = sum(fmpq(1,i) for i in range(r//2,s//2))
            assert int(diff.numer())%p == 0
            pairs += 1
    assert pairs and 2*arb(20000).log()-arb(1)/10 > arb(182)/10
    print("linear coefficients",tested,"jointly bad pairs",pairs)


def check_second_interval():
    def f(y):
        return (1+1/y).log()+(2*y+1).log()/y
    assert 2*f(arb(11)/2)+5*f(arb(11))-arb(18261)/10000 < arb(128)/100 < 2*arb(2).log()
    tests = zeros = 0
    for p in primerange(11,100):
        for t in range(2,p,2):
            poly = comparison(t//2)**2
            assert int(poly[0].numer())%p
            for k in range(p-1):
                z = -pow(4,k,p)
                tests += 1
                if int((poly[0]+z*poly[1]).numer())%p == 0:
                    zeros += 1
                    assert int((poly[0]+4*z*poly[1]).numer())%p
    assert zeros
    print("sample pairs", tests, "first sample zeros", zeros)


def check_simple_lift():
    j = 7
    r = comparison(j)
    classes = [[],[],[],[]]
    for k in range(81):
        n = 2**k
        y = (k+1)*trial(j,n,check_primes=False)[0]-k*trial(j,2*n,2)[0]
        scaled = 27*r(-n*n)**2*y
        assert int(scaled.denom())%3 and not int(scaled.numer())%3
        for h,group in enumerate(classes,1):
            if not int(scaled.numer())%3**(h+1):
                group.append(k)
    for h,group in enumerate(classes,1):
        assert group and group == list(range(group[0]%3**h,81,3**h))
    print("m=14 successive residues", [group[0] for group in classes])


def check_high_degrees():
    for n in (16,32,64,128):
        j = 12*n
        c = sum(comb(2*n-1,i)*comb(2*n+2*j-i,2*j-i) for i in range(2*n))
        forced = 1
        for a in range(1,101):
            for p in primerange(4*j//(2*a+1)+2,2*j//a+1):
                if p > 2*a+1 and p*p > 2*n and c%p:
                    forced *= p**3
        lower = fmpq(n.bit_length()*(2*j+1),2*c*c*(8*n*n+(2*j+1)**2))
        print("combined",j,"certified product above one",forced*lower > 1)
    for n in (2,4,8,16,32,64):
        j = 32*n
        c = sum(comb(2*n-1,i)*comb(2*n+2*j-i,2*j-i) for i in range(2*n))
        forced = 1
        for p in primerange(4*j//3+2,2*j+1):
            if c%p:
                forced *= p**3
        lower = fmpq((n.bit_length())*(2*j+1),2*c*c*(8*n*n+(2*j+1)**2))
        print("high degree",j,"certified product above one",forced*lower > 1)


def check_middle_band():
    tested = cancelled = 0
    for j in range(1,33):
        square = comparison(j)**2
        for k in range(4,9):
            n = 2**k
            f = trial(j,n)[0]
            g = trial(j,2*n,2)[0]
            y = f+k*(f-g)+sum(fmpq(1 if i<=n else -k,i)
                                for i in range(1,2*n+1))-fmpq(k+2,4*n)
            for p in primerange(2*j+2,4*j+2):
                if p*p <= 2*n:
                    continue
                d = (p-1)//2
                z = -n*n
                if not int(square(z).numer())%p:
                    continue
                tail = sum(square[h]*z**(h-d) for h in range(d,2*j+1))
                residue = (-1)**d*tail/square(z)
                assert int((p*f-residue).numer())%p == 0
                assert int((f-g).denom())%p
                harmonic = sum((fmpq(1 if i <= n//p else -k,i)
                                for i in range(1,2*n//p+1)), fmpq(0))
                hit = int((residue+harmonic).numer())%p == 0
                assert hit == (int(y.denom())%p != 0)
                tested += 1
                cancelled += hit and int(harmonic.numer())%p != 0
    print("middle band",tested,"active cancellations",cancelled)


def check_separation():
    pairs = 0
    for n in (128,256,512,1024):
        values = [1]
        def step(i,a,b):
            return -(16*n*n+2*(2*i+1)**2)*a-(2*i)**2*(2*i-1)*(2*i+1)*b
        for i in range(n//12):
            values.append(step(i,values[-1],values[i-1]))
        primes = list(primerange(n//3+2,2*n+1))
        for j in range(1,len(values)-1):
            a,b = 1,0
            y,old = fmpq(1),fmpq(0)
            common = 2*j+1
            for l in range(j+1,len(values)):
                for i in range(max(2*j+2,2*l-1),2*l+1):
                    y,old = 4*n*y/i+old,y
                    common = lcm(common,i)
                gap = 2*(l-j)
                assert (common*y).denom() == 1
                assert comb(2*l,gap)*lcm(*range(1,gap+1)) % common == 0
                assert all(int(y.numer())%p == 0 for p in primes
                           if values[j]%p == values[l]%p == 0)
                assert 0 < abs(a) <= (32*n*n)**(l-j-1)
                assert all(a%p == 0 for p in primes if values[j]%p == values[l]%p == 0)
                pairs += 1
                a,b = step(l,a,b),a
    print("degree pairs",pairs)


def check_band():
    full = 0
    for k in range(4,10):
        n = 2**k
        for j in range(1,min(75,n//2)):
            c = sum(comb(2*n-1,i)*comb(2*n+2*j-i,2*j-i)
                    for i in range(2*j+1))
            for p in primerange(max(n+1,4*j+2),2*n+1):
                if c%p:
                    continue
                f = trial(j,n)[0]
                g = trial(j,2*n,2)[0]
                assert int((c*(f-g)).denom())%p
                z = f+k*(f-g)-fmpq(k,p)
                e, power = 0, 1
                while c%(power*p) == 0:
                    e += 1
                    power *= p
                prev = sum(comb(2*n-1,i)*comb(2*n+2*j-2-i,2*j-2-i)
                           for i in range(2*j-1))
                inv = pow(2*j*prev,-1,power)
                assert int((c*(f-g)-inv).numer())%power == 0
                assert int((f-g).denom())%power == 0
                defect = c*f-k*(c//p-inv)
                assert (int(defect.numer())%power == 0) == (int(z.denom())%p != 0)
                if int((c*c*f).numer())%p:
                    assert int(z.denom())%power**2 == 0 and int((power**2*z).denom())%p
                    full += 1
                else:
                    assert int(resultant(j).numer())%p == 0
                    print("exception",n,j,p,e,int(z.denom())%p == 0)
    print("full double exponents",full)


if __name__ == "__main__":
    check_high_degrees()
    check_pole_band()
    check_prime_powers()
    check_ternary()
    check_ternary_coverage()
    check_simple_lift()
    check_comparable_losses()
    check_beta_loss()
    check_odd_beta()
    check_beta_shift()
    check_negative_shifts()
    check_shift_pairs()
    check_second_interval()
    check_middle_band()
    check_separation()
    check_band()
    with ctx.workprec(1024):
        for j in (1,3,7,15,31):
            for k in (5,7,9):
                n = 2**k
                a, w = trial(j,n)
                b, _ = trial(j,2*n)
                y = sum(fmpq(1 if i<=n else -k,i) for i in range(1,2*n+1))
                y += (k+1)*a-k*b-fmpq(k+2,4*n)
                error = arb.const_euler()-arb(y)
                upper = (k+1)*w
                assert arb(4*upper/(9*(1+fmpq((2*j+1)**2,8*n*n)))) < error < arb(upper)
                scaled, _ = trial(j,2*n,2)
                shared = y+k*(b-scaled)
                coeffs = [sum(comb(2*n-1,i)*comb(2*n+2*h-i,2*h-i)
                              for i in range(2*h+1)) for h in range(j+1)]
                assert a-scaled == sum(fmpq(1,2*h*coeffs[h-1]*coeffs[h])
                                       for h in range(1,j+1))
                assert int(a.denom())%2 == 1
                for v, power in ((scaled,j.bit_length()),(shared,k+2)):
                    den = int(v.denom())
                    assert den & -den == 1 << power
                if 16*j <= n:
                    for p in primerange(n//4+2,2*n+1):
                        if int(a.denom())%p and int(scaled.denom())%p:
                            residue = sum(
                                (1 if i <= n//p else -k)*pow(i,-1,p)
                                for i in range(1,2*n//p+1))%p
                            assert (int(shared.denom())%p == 0) == bool(residue)
                            if not residue:
                                print("harmonic cancellation",n,p)
                residual = arb.const_euler()-arb(shared)
                assert arb(upper/(2*(1+fmpq((2*j+1)**2,8*n*n)))) < residual < arb((k+2)*w/2)
                print(j,n,int(y.denom()).bit_length(),int(shared.denom()).bit_length(),
                      (-residual.log()/arb(2).log()).floor().unique_fmpz())
