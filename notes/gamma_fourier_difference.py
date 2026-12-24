"""Check signed differences at the last nonzero degree."""
from math import comb, factorial, lcm
from flint import fmpq, fmpq_poly, arb, ctx
from gamma_pade_trial import comparison
from sympy import primerange


def check(k, shift=0, drop=0):
    n = 2**k
    h = 2*n-1-drop
    z = -n*n
    x = fmpq_poly([0,1])
    a = sum(fmpq(1 if i <= n else -k,i) for i in range(1,2*n+1))-fmpq(k+2,4*n)
    poly = fmpq_poly([])
    for i in range(h+1):
        j = h+i+shift
        poly += comparison(j)*fmpq((-1)**(h+shift)*comb(h,i)*16**j,factorial(2*j+1))
    c = poly(z)
    m = 2*n+h
    coeff = sum(comb(m,i)*2**(m-i)*comb(2*(h+shift),drop-i)
                for i in range(drop+1))
    assert 4*n*c == (-1)**h*coeff
    quotient, rem = divmod(c-poly,x-z)
    assert not rem
    b = c*a
    for i,v in enumerate(quotient.coeffs(),1):
        b += v*(k+1-fmpq(k,4**i))*abs(fmpq.bernoulli(2*i))/(2*i)
    t = 4*h+1+2*shift
    start = h+shift
    ell = 2*h+1
    small_factor = sum(2**i*comb(drop,i)*comb(t,2*start-i)
                       for i in range(2*start+1))
    assert coeff*comb(t,2*start) == 2**ell*comb(m,ell)*small_factor
    assert small_factor <= 2**(2*start)*comb(t+drop,2*start)
    if 43*n < 100*t and 2*t <= n:
        counts = [0,0]
        for p in primerange(max(53,t//50+1),2*n+1):
            block,u = divmod(t,p)
            if u >= p-block or coeff%p == 0 or comb(t,2*h+1)%p == 0:
                continue
            if not block:
                assert int((p*a).numer())%p
            else:
                partial = sum(comb(m,i)*comb(u+drop-i,drop) for i in range(u+1))
                assert partial%p
            assert int(b.denom())%p**(block+1) == 0
            assert int(b.denom())%p**(block+2) != 0
            counts[bool(block)] += 1
        return counts
    if 100*t <= 43*n:
        kept = lost = 0
        for p in primerange(43*n//100+1,2*n+1):
            if int((p*a).numer())%p == 0:
                continue
            assert int(b.denom())%(p*p) != 0
            assert (int(b.denom())%p == 0) == (coeff%p != 0)
            kept += coeff%p != 0
            lost += coeff%p == 0
        return kept,lost
    if drop:
        if start*4 <= n and h in (n,n//2):
            hits = 0
            for p in primerange(t//2+2,t+1):
                if ell//p != 1 or m//p != 1+drop//p or small_factor%p == 0:
                    continue
                assert int(b.denom())%p**2 == 0 and int(b.denom())%p**3 != 0
                hits += 1
            assert hits
            print("small start",n,h,start,hits)
        tested = 0
        for p in primerange(max(53,t//50+1,drop+1),t+1):
            block,u = divmod(t,p)
            if u >= p-block:
                continue
            partial = sum(comb(m,i)*comb(u+drop-i,drop) for i in range(u+1))
            rhs = (-1)**(h+1)*(4*n)**(block-1)*partial
            assert int((factorial(block)*block*p**(block+1)*b-rhs).numer())%p == 0
            if comb(t+drop,m)%p:
                assert (coeff-2**(m-m%p)*partial)%p == 0
                if coeff%p:
                    assert int(b.denom())%p**(block+1) == 0
                    assert int(b.denom())%p**(block+2) != 0
                    tested += 1
        return tested
    bands = set()
    for p in primerange(max(12,t//10+1),t+1):
        block,u = divmod(t,p)
        if u >= p-block or m%p > u:
            continue
        factor = factorial(block)*block
        expected = (4*n)**(block-1)*2**(m%p)
        assert int((factor*p**(block+1)*b-expected).numer())%p == 0
        assert int(b.denom())%p**(block+1) == 0
        assert int(b.denom())%p**(block+2) != 0
        bands.add(block)
    for p in primerange((t+3)//3+1,min(2*h+1,2*(h+shift))+1):
        if p < 5:
            continue
        residue = n*2**(2*h+1-p)
        assert int((p**3*b-residue).numer())%p == 0, (k,shift,p)
        assert int(b.denom())%p**3 == 0 and int(b.denom())%p**4 != 0
    if shift:
        return bands
    for p in primerange(2*h+2,4*h+2):
        partial = sum(comb(2*h+1,i) for i in range(4*h+2-p))
        assert int((p*p*b-partial).numer())%p == 0
    with ctx.workprec(20*n+128):
        err = arb.const_euler()*c-b
        assert 0 < err < arb(k+2)/(16*n*n*4**h)
        pi = arb.pi()
        t = 4*(1/arb(2).sqrt()).atanh()
        leading = (2*pi).sqrt()/(4*(4*pi*pi+t*t))
        ratio = err*4**h*n*n*arb(h).sqrt()/leading
        if n >= 16:
            assert abs(ratio-1) < 1/arb(n)
        print(n,int(b.denom()).bit_length(),float(-err.log()/arb(2).log()),float(ratio))
    return bands


def check_gaps():
    cases = 0
    for h in (127,255,511):
        m = 2*h+1
        radius = 15*h//1000
        primes = list(primerange(204*h//100+1,396*h//100+1))
        for j in range(h-radius,h+radius):
            t = 2*(j+h)+1
            for g in range(2,2*(h+radius-j)+1,2):
                r = sum(fmpq((-1)**i*comb(t-m+i-1,i),comb(t+i,i))
                        for i in range(1,g+1))
                bound = comb(t+g,g)*lcm(*range(1,g+1))
                assert -1 < r < 0 and (bound*r).denom() == 1
                for p in primes:
                    u = t-p
                    diff = sum(comb(m,u+i) for i in range(1,g+1))
                    assert int((diff-comb(m,u)*r).numer())%p == 0
                    cases += 1
    print("gap comparisons",cases)


def check_transfer():
    zeros = steps = 0
    for n in (16,32,64):
        for h in range(1,2*n,3):
            ell = 2*h+1
            m = 2*n+h
            r = 2*n-1-h
            f = [sum(comb(m,i)*comb(r+u-i,r) for i in range(u+1))
                 for u in range(101)]
            for p in primerange(11,101):
                for u in range(1,ell%p):
                    if f[u]%p:
                        continue
                    assert f[u+1]%p
                    zeros += 1
                    t = u+p
                    while t < ell or t%2 == 0:
                        t += p
                    prev,cur = fmpq(0),fmpq(1)
                    for g in range(2,min(13,p-u)):
                        i = t+g-1
                        prev,cur = cur,(4*n*cur+(i-ell)*prev)/(i+1)
                        assert cur > 0 and lcm(*range(t+1,t+g+1))%int(cur.denom()) == 0
                        assert int((f[u+g]-f[u+1]*cur).numer())%p == 0
                        steps += 1
    assert zeros and steps
    print("transfer zeros and steps",zeros,steps)


def check_mixed():
    count = 0
    for n in (16,32,64):
        for h in (3,7,12):
            for j in (16,25,40):
                ell = 2*h+1
                t = ell+2*j
                y = {t:fmpq(0),t+1:fmpq(1)}
                for i in range(t+1,t+24):
                    y[i+1] = (4*n*y[i]+(i-ell)*y[i-1])/(i+1)
                for i in range(t,t-24,-1):
                    y[i-1] = ((i+1)*y[i+1]-4*n*y[i])/(i-ell)
                for a in range(-7,8):
                    for b in (1,3,5):
                        g = 2*(abs(a)+b)
                        den = lcm(*range(t+1,t+g+1))*lcm(*range(2*j-g+1,2*j+1))
                        z = sum((-1)**i*comb(b,i)*y[t+2*(a+b-i)] for i in range(b+1))
                        assert z > 0 and (den*z).denom() == 1
                        count += 1
    print("mixed transfers",count)


def check_gap_two():
    for s in range(1,21):
        n = 4**s
        h = (2*n-5)//3
        ell = 2*h+1
        for shift in (-1,0,1):
            j = (7*n+2)//3+shift
            t = 2*j+ell
            y = [fmpq(0),fmpq(1)]
            for i in range(t+1,t+4):
                y.append((4*n*y[-1]+(i-ell)*y[-2])/(i+1))
            z = y[4]-2*y[2]
            gap = 16*n*n-1-(2*t+5)*(ell+2)
            assert z == fmpq(4*n*gap,(t+2)*(t+3)*(t+4))
            assert (z == 0) == (shift == 0)
    print("gap-two resonances and neighbors",60)


def check_triples():
    pairs = hits = 0
    for n in (4,8,16,32):
        for j in range(1,3*n+1):
            used = set()
            coeff = []
            for h in range(2*n):
                r = 2*n-1-h
                coeff.append(sum(comb(2*n+h,i)*2**(2*n+h-i)*comb(2*j,r-i)
                                 for i in range(r+1)))
                if h >= 2:
                    assert coeff[-2]**2 >= coeff[-1]*coeff[-3]
                ell = 2*h+1
                t = ell+2*j
                y = [fmpq(0),fmpq(1)]
                for gap in range(1,2*n-h):
                    for i in range(t+len(y)-1,t+2*gap):
                        y.append((4*n*y[-1]+(i-ell)*y[-2])/(i+1))
                    z = sum((-1)**i*comb(gap,i)*y[2*(gap-i)] for i in range(gap+1))
                    pairs += 1
                    if not z:
                        assert gap%2 == 0 and used.isdisjoint((h,h+gap))
                        used.update((h,h+gap))
                        hits += 1
    assert hits
    print("order pairs and resonances",pairs,hits)


def check_small_starts():
    for n in (32,64):
        for h in (n,n//2):
            for j in (0,1,int(n**0.5)):
                check(n.bit_length()-1,j-h,2*n-1-h)


def check_small_orders():
    cases = zeros = 0
    for n in (32,64,128):
        for h in (0,1,2,4,8):
            ell = 2*h+1
            m,r = 2*n+h,2*n-1-h
            f = [sum(comb(m,i)*comb(r+u-i,r) for i in range(u+1))
                 for u in range(2*n+1)]
            assert f[ell] == 2**ell*comb(m,ell)
            for p in primerange(ell+2,2*n):
                if f[ell]%p:
                    for u in range(ell+1,p-1):
                        cases += 1
                        if f[u]%p == 0:
                            assert f[u+1]%p
                            zeros += 1
    assert zeros
    print("small order checks and isolated zeros",cases,zeros)


def check_three_forms():
    def polynomial(j,h):
        return sum(comparison(j+i)*fmpq((-1)**j*comb(h,i)*16**(j+i),
                                        factorial(2*(j+i)+1)) for i in range(h+1))
    cases = poles = 0
    for h in (1,3,7,15):
        for j in range(1,21):
            t = 2*(j+h)+1
            ell = 2*h+1
            a = (t+1)*(t+2)
            b = (t+1)*(t+1-ell)+t*(t-ell)
            c = (t-ell)*(t-1-ell)
            poly = polynomial(j,h)
            assert a*polynomial(j+1,h)+c*polynomial(j-1,h) == fmpq_poly([b,-16])*poly
            moment = sum(v*abs(fmpq.bernoulli(2*i))/(2*i)
                         for i,v in enumerate(poly.coeffs(),1))
            assert moment > 0
            cases += 1
            for p in primerange(max(12,t//10+1),t+1):
                block,u = divmod(t,p)
                if u+block < p-2 and comb(t,ell)%p:
                    assert int(moment.denom())%p**(block+1) != 0
                    poles += 1
    print("three-form identities, moment bounds",cases,poles)


def check_filters():
    tests = cancellations = 0
    for k in (3,4):
        n = 2**k
        h = 2*n-1
        z = -n*n
        harmonic = sum(fmpq(1 if i<=n else -k,i) for i in range(1,2*n+1))-fmpq(k+2,4*n)
        for j in (h,2*h):
            t = 2*(j+h)+1
            values = []
            for start in range(j,j+5):
                poly = sum(comparison(start+i)*fmpq((-1)**start*comb(h,i)*16**(start+i),
                                                     factorial(2*(start+i)+1)) for i in range(h+1))
                c = poly(z)
                assert c == -fmpq(2**(4*n-3),n)
                quot,rem = divmod(c-poly,fmpq_poly([-z,1]))
                assert not rem
                values.append(c*harmonic+sum(v*(k+1-fmpq(k,4**i))*abs(fmpq.bernoulli(2*i))/(2*i)
                                              for i,v in enumerate(quot.coeffs(),1)))
            odd = ([1,-2],[1,-6,12,-8])
            if j == h:
                with ctx.workprec(20*n+128):
                    for weights in odd:
                        b = sum(v*w for v,w in zip(values,weights))
                        assert arb.const_euler()*c*sum(weights)-b > 0
            for p in primerange(max(12,t//10+1),t+1):
                a,u = divmod(t,p)
                if u+8 >= p-a or u < (2*h+1)%p:
                    continue
                for weights in ([1,-1],[1,-4,4],[1,-8,24,-32,16],[p+1,-2,1],*odd):
                    b = sum(v*w for v,w in zip(values,weights))
                    expected = sum(weights)*(4*n)**(a-1)*2**((2*h+1)%p)
                    assert int((factorial(a)*a*p**(a+1)*b-expected).numer())%p == 0
                    assert (int(b.denom())%p**(a+1) == 0) == (sum(weights)%p != 0)
                    tests += 1
                    cancellations += sum(weights)%p == 0
    assert tests
    print("filter tests and leading cancellations",tests,cancellations)


def scan(k):
    h = 2**(k+1)-1
    row = 2*h+1
    value = total = 1
    sums = [1]
    for i in range(1,row+1):
        value = value*(row+1-i)//i
        total += value
        sums.append(total)
    primes = list(primerange(row+1,4*h+2))
    bad = [p for p in primes if sums[4*h+1-p]%p == 0]
    print("N, primes, exceptions",2**k,len(primes),bad)


if __name__ == "__main__":
    check_transfer()
    check_mixed()
    check_gap_two()
    check_triples()
    check_small_starts()
    check_small_orders()
    check_three_forms()
    check_filters()
    bound = 2-2*(arb(11)/9).log()-(arb(1)/50+arb(15).log()+arb(2).log()/2)/2
    assert bound > arb(6)/100
    print("joint harmonic and correction tests",
          [check(8,j-h,511-h) for j,h in [(55,0),(42,16),(31,32),(0,63)]])
    small = [check(8,j-h,511-h) for j,h in [(0,0),(1,1),(54,0),(0,54),(27,27)]]
    print("small degree: retained, cancelled",small)
    print("lower-order poles",sum(check(5,s,r) for s,r in [(0,1),(0,2),(-62,1),(32,3)]))
    covered = set()
    for shift in (-63,-62,-28,63,189):
        covered.update(check(5,shift))
    assert covered == set(range(1,10)), covered
    check_gaps()
    for k in range(7):
        check(k)
        if k >= 3:
            h = 2**(k+1)-1
            check(k,-(h//10))
            check(k,h//5)
    for k in range(13):
        scan(k)
