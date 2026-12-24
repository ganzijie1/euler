from fractions import Fraction as Q
from math import ceil, comb, factorial, gcd


def mod(x, m):
    return x.numerator * pow(x.denominator, -1, m) % m


def morita(p):
    # Average log of the signed unit product, using Bernoulli numbers.
    M = p**(p-1)
    bern = [Q(1)]
    for i in range(1, p):
        bern.append(-sum(comb(i+1,k)*bern[k] for k in range(i))/(i+1))
    z = 1+factorial(p-1)
    a = -sum(pow(z,k,M)*pow(k,-1,M) for k in range(1,p))
    for k in range(1,p):
        h = sum(pow(i,-k,M) for i in range(1,p))
        a += mod((-1)**(k-1)*p**k*bern[k]/k, M)*h
    return 2*a*pow(p-1,-1,M) % M


def verify_lift(p, M, u, X, A):
    a, b = X.numerator, X.denominator
    eps = X-A
    assert eps > 0
    g = gcd(a-b*u, M)
    step = b*M//g
    residue = pow((a-b*u)//g, -1, step)
    start = g/(b*eps*(1+Q(1,p)))
    end = g/(b*eps*(1-Q(1,p)))
    best = None
    k = 1
    while best is None or k*start < best[0]:
        r = k*residue % step
        q = r + step*ceil((k*start-r)/step)
        if q%p == 0:
            if step%p == 0:
                k += 1
                continue
            q += step
        assert q%p and k*start <= q
        assert q-step < k*start or (q-step)%p == 0 and q-2*step < k*start
        if q <= k*end and (best is None or q < best[0]):
            best = (q,k)
        k += 1
    q,k = best
    n, rem = divmod(a*q-k*g,b)
    assert rem == 0 and gcd(n,q) == 1 and (n-q*u)%M == 0
    assert abs(Q(n,q)-A) <= eps/p
    return g, k, q.bit_length()


def check(p):
    d = (p-1)//2
    h = [Q(0)]
    fac = [1]
    for k in range(1,p*(d+1)):
        h.append(h[-1]+Q(1,k))
        fac.append(k*fac[-1])
    M = p**(p-1)
    a = morita(p)
    digits = set()
    j0 = (p-1).bit_length()-1
    exact = {}
    for r in range(p):
        n = p*d+r
        s = t = 0
        for j in range(d+1):
            m = n-p*j
            w = (fac[n]//(p**j*fac[j]*fac[m]))**2 % M
            s += w
            t += w*mod(p*h[m]-h[j], M)
        delta = (-2*t*pow((p-1)*s,-1,M)-a) % M
        assert delta % (M//p) == 0
        digits.add(delta//(M//p))
        if r in (2**j0, 2*d, d):
            weights = [(fac[n]//(p**l*fac[l]*fac[n-p*l]))**2 for l in range(d+1)]
            exact[r] = -2*sum(w*(p*h[n-p*l]-h[l]) for l,w in enumerate(weights))/((p-1)*sum(weights))
            assert mod(exact[r]-a, M) == 2*(M//p)
    assert digits == {2}, (p,digits)
    # Round the two real targets in the common progression.
    j = (p-1).bit_length()-1
    T = lambda r: -2*(p*h[r]-h[d])/(p-1)
    targets = [T(2**j)-j*(T(2*d)-T(d)), T(0)]
    q = p*M-1
    out = []
    for x in targets:
        n = -a+M*round((q*x+a)/M)
        assert (n-q*a) % M == 0
        assert abs(Q(n,q)-x) <= Q(M,2*q)
        out.append(Q(n,q))
    assert out[0] != out[1]
    assert mod(out[0]-out[1], M) == 0
    A = exact[2**j]-j*(exact[2*d]-exact[d])
    print(p, digits, [verify_lift(p,M,u,targets[0],A) for u in [a,a+2*(M//p)]])


for p in [5,7,11,13,17,19,23,29,31,37,41,43,47,53]:
    check(p)
