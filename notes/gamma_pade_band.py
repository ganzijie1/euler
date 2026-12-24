"""Exact paired residues across consecutive Pade degrees."""
from math import comb
from flint import arb, ctx, fmpq, fmpq_poly
from sympy import primerange


def check_lifts(q,num,p,n,k,generic):
    def mod(v):
        return int(v.numer())*pow(int(v.denom()),-1,p)%p
    def row(mult):
        z = -(mult*n)**2
        den = q.numer()(z)
        if int(den)%p:
            return (1,0,0)
        slope = int(q.numer().derivative()(z))*(-2*mult**2*n)%p
        defect = -p*num(z)*q.denom()-generic*den
        return (int(den)//p%p,slope,mod(defect/p))
    a,b,c = row(1)
    d,e,f = row(2)
    g = mod(generic-k)
    candidates = hits = 0
    for t in range(p):
        u,v = (a+b*t)%p,(d+e*t)%p
        test = (g*u*v+(k+1)*c*v-k*f*u)%p == 0
        x = n+p*t
        pair = -(k+1)*num(-x*x)/q(-x*x)+k*num(-4*x*x)/q(-4*x*x)
        hit = int((pair-fmpq(k,p)).denom())%p != 0
        assert not hit or test
        if u*v:
            assert hit == test
        candidates += test
        hits += hit
    if g and (b or a == 1 and c == 0) and (e or d == 1 and f == 0):
        assert candidates <= bool(b)+bool(e)
    return candidates,hits


def valuation(x,p):
    a,b = abs(int(x.numer())),int(x.denom())
    assert a
    v = 0
    while a%p == 0:
        v += 1
        a //= p
    while b%p == 0:
        v -= 1
        b //= p
    return v


def scan(limit):
    moments = [abs(fmpq.bernoulli(2*j))/(2*j) for j in range(1,2*limit+2)]
    def integral(poly):
        return sum(a*b for a,b in zip(poly.coeffs(), moments))
    t = fmpq_poly([0,1])
    prev, q = fmpq_poly(), fmpq_poly([1])
    old, num = fmpq_poly(), fmpq_poly()
    norm0 = 1
    total = roots = removed = 0
    adjacent = blocked = tested = 0
    bounds = []
    for r in range(1,limit+1):
        norm = integral(q*q)
        j = r-1
        if j:
            # exp(2*pi) < 536 gives a rational relaxation of the norm bound.
            assert norm * 536**j * (2*j+1)*comb(2*j,j)**2 >= j**(4*j+2)
            assert norm <= moments[2*j]
        shift = t-integral(t*q*q)/norm
        beta = norm/norm0
        prev,q = q,shift*q-beta*prev
        old,num = num,shift*num-beta*old+integral(prev)
        norm0 = norm
        assert integral(q) == 0
        assert num*prev-old*q == norm
        next_norm = integral(q*q)
        assert 81*next_norm <= norm*(2*r-1)*(2*r)**2*(2*r+1)
        for k in range(3, (2*r+1).bit_length()):
            n = 1 << k
            f,g = [-num(z)/q(z) for z in (-n*n,-4*n*n)]
            pair = (k+1)*f-k*g
            a,b = (q(z)*prev(z) for z in (-n*n,-4*n*n))
            last = -(k+1)*old(-n*n)/prev(-n*n)+k*old(-4*n*n)/prev(-4*n*n)
            assert last-pair == norm*((k+1)/a-k/b)
            y = pair + sum(fmpq(1 if i<=n else -k,i) for i in range(1,2*n+1))-fmpq(k+2,4*n)
            if r > 1:
                prior = y + last-pair
                lower = pair-last
                upper = (k+1)*norm/(n*n*prev(-n*n)**2)
                assert 0 < lower < upper
                assert upper/lower <= (k+1)*(1-shift[0]/(n*n))
                coeff = sum(comb(2*n-1,i)*comb(2*n+2*j-i,2*j-i)
                            for i in range(min(2*j,2*n-1)+1))
                weight = fmpq((k+1)*(2*j+1),8*coeff**2*n*n)
                floor_bound = 4*weight/(9*(1+fmpq((2*j+1)**2,8*n*n)))
                assert lower < weight and floor_bound < upper
                with ctx.workprec(1024):
                    error = arb.const_euler()-arb(prior)
                    assert arb(floor_bound) < error < arb(weight)
                step = -norm/a
                assert 3*lower >= 2*(k+1)*step
                assert abs(q(-n*n)) >= n*n*abs(prev(-n*n))
                assert abs(q(-n*n)) <= (n*n-shift[0])*abs(prev(-n*n))
                assert 2*(k+1)*next_norm/(n*n*q(-n*n)**2) <= 3*lower*next_norm/(norm*n**4)
                assert -9*shift[0] <= 2*(2*r-1)**2
                assert upper-(k+1)*step <= -3*shift[0]*lower/(2*n*n)
                bounds.append((prior.denom()*lower,r-1,n))
            for p in primerange(n+1,min(2*n,2*r+1)+1):
                L = 2*r//(p-1)
                if 2*L+1 >= p:
                    continue
                total += 1
                generic = sum(fmpq(2,j) for j in range(1,L+1))
                exceptional = any(int(q.numer()(z))%p == 0 for z in (-n*n,-4*n*n))
                if not exceptional:
                    assert int((p*pair-generic).numer())%p == 0
                lost = int((pair-fmpq(k,p)).denom())%p != 0
                both = lost and int((last-fmpq(k,p)).denom())%p != 0
                adjacent += both
                if both:
                    print("both removed at",r-1,r,n,p)
                tested += 1
                u,v,h = valuation(a,p),valuation(b,p),valuation(norm,p)
                if max(u,v)>h:
                    obstructed = u != v or valuation((k+1)*b-k*a,p) < u+v-h
                    assert obstructed == (int((last-pair).denom())%p == 0)
                    assert not (both and obstructed)
                    blocked += obstructed
                assert lost == (int(y.denom())%p != 0)
                if not exceptional:
                    assert lost == (int((generic-k).numer())%p == 0)
                    if k >= 4:
                        assert generic != k
                if lost and exceptional:
                    def mod(v):
                        return int(v.numer())*pow(int(v.denom()),-1,p)%p
                    print("exceptional cancellation",r,n,p,mod(p*f),mod(p*g),mod(p*pair))
                if exceptional:
                    print("lift counts",r,n,p,*check_lifts(q,num,p,n,k,generic))
                roots += exceptional
                removed += lost
                if lost or exceptional:
                    print(r,n,p,L,exceptional,lost)
    print("total, roots, removed",total,roots,removed)
    print("adjacent pairs, blocked, both removed",tested,blocked,adjacent)
    if bounds:
        least,degree,scale = min(bounds)
        print("bounds",len(bounds),"minimum at",degree,scale,"floor",least.floor())


if __name__ == "__main__":
    scan(32)
