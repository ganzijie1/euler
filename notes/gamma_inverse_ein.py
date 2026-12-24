"""Exact coefficients for the inverse of x exp(-Ein(x))."""
from flint import arb, fmpq, fmpq_series, fmpz_poly, ctx
from math import factorial, lcm, prod
from sympy import primerange


def vp(a, p):
    assert a
    if p == 2:
        return (a & -a).bit_length()-1
    result = 0
    while a%p == 0:
        result += 1
        a //= p
    return result


def val(x, p):
    return vp(int(x.numer()), p)-vp(int(x.denom()), p)


def run(size=130):
    ctx.cap = size+1
    x = fmpq_series([0, 1])
    ein = fmpq_series([0]+[fmpq((-1)**(k-1), k*factorial(k)) for k in range(1,size+1)])
    chi = x*(-ein).exp()
    inv = chi.reversion()
    assert inv.prec >= size+1
    assert all(inv[i] > 0 for i in range(1,size+1))
    cases = [(inv**2, [(0,inv**2)]),
             ((inv-x)**3, [(0,inv**3),(1,-3*inv**2),(2,3*inv)]),
             (inv.exp()/(1-inv), [(0,inv.exp()/(1-inv))]),
             (inv/(1-x*inv), [(k,inv**(k+1)) for k in range(12)])]
    trials = 0
    for series, parts in cases:
        for p in primerange(11, size):
            for l in range(1, size//p+1):
                for a in range(1,min(11,p//2,size-l*p+1)):
                    rhs = sum((i-a)**l*term[a-i] for i,term in parts if i<a)
                    delta = p**(2*l)*factorial(l)*series[l*p+a]-rhs
                    assert int(delta.numer()) % p == 0
                    trials += 1
    print('composite residue checks', trials)
    for p in primerange(3,size):
        for n in range(p+1,size+1):
            l, r = divmod(n-1,p)
            if r < p-1:
                diff = p**(2*l)*factorial(l)*n*inv[n]-(-n)**l*(r+1)*inv[r+1]
                assert int(diff.numer()) % p == 0
    den = 1
    for n in range(size):
        den = lcm(den, int(inv[n+1].denom()))
        expected = 2**(2*(n//2))*prod(
            p**(2*(n//p)+vp(factorial(n//p), p)) for p in primerange(3,n+1))
        assert den == expected, n
        assert val(inv[n+1],2) == -n+vp(n+1,2)
        assert (val(chi[n+1],2) == -n) == ((n+2)&(n+1) == 0)
        if n:
            ratio = ((n+1)*inv[n+1])/(n*inv[n])
            odd = n >> vp(n,2)
            assert int(ratio.denom()) % (n*n*odd) == 0
    for series in [chi, inv]:
        for p in primerange(3,size):
            for i in range(1,size+1):
                assert val(series[i],p)*p*(p-1) >= -(i-1)*(2*p-1)
            for k in range(1,(size-1)//p+1):
                order = 1+k*p
                assert val(series[order],p) == -2*k-vp(factorial(k),p), (p,k)
        binary = [i for i in range(1,size+1) if val(series[i],2)==1-i]
        assert all(val(series[i],2)>=1-i for i in range(1,size+1))
        print('binary unit indices',binary[:20])
    print('inverse', [str(inv[i]) for i in range(1,8)])
    for q in (fmpq(1,2),fmpq(3,5),fmpq(4,7),fmpq(577,1000),fmpq(228,395)):
        values = inv(x*(-q*x).exp())
        den = 1
        for n in range(size):
            den = lcm(den, int(values[n+1].denom()))
            expected = int(q.denom())**n
            for p in primerange(2,n+1):
                if int(q.denom())%p == 0:
                    exponent = vp(factorial(n),p)
                else:
                    exponent = 2*(n//p)+(vp(factorial(n//p),p) if p>2 else 0)
                expected *= p**exponent
            assert den == expected, (q,n)
        print('candidate', q, (size*arb(values[size])).str(7),den.bit_length())
    with ctx.workprec(256):
        x0 = arb.const_euler().exp()
        for k in range(1, size-1):
            b, c, d = [(k+i)*inv[k+i] for i in range(3)]
            delta = c*c-b*d
            assert delta > 0
            middle = c/b
            width = arb(delta).sqrt()/b
            assert arb(middle)-width < x0 < arb(middle)
            assert k*inv[k]*inv[k+2] > k*inv[k+1]**2
        print('last bounds', (arb(middle)-width).str(12), arb(middle).str(12))
    with ctx.workprec(640):
        y = fmpz_poly([-1,2])
        prev, current = fmpz_poly([1]), y
        logs = [arb(j*inv[j]).log() for j in range(1,size+1)]
        for n in range(1,size):
            log_r = sum(int(current[i])*logs[i] for i in range(n+1))
            for step in (2, 6, 10, 30):
                if step*n < size:
                    v = lambda p: sum(int(current[i])*val((step*i+1)*inv[step*i+1],p)
                                      for i in range(n+1))
                    assert v(2) == -2*step*n*n
                    for p in (3,5):
                        if step%p == 0:
                            assert v(p) == -4*(step//p)*n*n-sum(int(current[i])*vp(
                                factorial(step*i//p),p) for i in range(n+1))
            assert log_r/(2*n*n+2) < arb.const_euler() < log_r/(2*n*n)
            if n <= 7:
                rational = prod(((i+1)*inv[i+1])**int(current[i]) for i in range(n+1))
                assert arb(rational).log().overlaps(log_r)
                predicted = -2*n*n+2*(-1)**(n-1)*sum(
                    abs(int(current[i]))*vp(i+1,2) for i in range(1,n+1,2))
                assert val(rational,2) == predicted
                print('product bits',n,int(rational.numer()).bit_length(),int(rational.denom()).bit_length())
            if n in (8,16,32,64,128):
                print('log error',n,(log_r-(2*n*n+1)*arb.const_euler()).str(9))
            prev, current = current, 2*y*current-prev


if __name__ == '__main__':
    run()
