"""Check prime valuations of the two scaled terms and their convex combination."""
from math import comb, factorial
from flint import fmpq, arb, ctx
from verify_gamma_quantum_dense import val

def vp(x, p):
    return val(x.p,p)-val(x.q,p)

def scale(n,p):
    d = n - int(n%p == 0)
    k, power = 0, 1
    while power < 2*n**3:
        power *= p
        k += 1
    return (power+d*d-1)//(d*d), k

def check(n):
    primes = (2,3)
    data = {p:scale(n,p) for p in primes}
    indices = set(range(1,n+1))
    for a,_ in data.values():
        indices.update(a*i*j for i in range(1,n+1) for j in range(1,n+1))
    h = {}
    total = fmpq(0)
    for i in range(1,max(indices)+1):
        total += fmpq(1,i)
        if i in indices:
            h[i] = total-fmpq(1,2*i)
    c = factorial(2*n)//2
    w = {i:fmpq((-1)**(n-i)*comb(2*n,n-i)*i**(2*n),c) for i in range(1,n+1)}
    s = {}
    for p,(a,k) in data.items():
        s[p] = sum(w[i]*(h[i]+h[a*i]-sum(w[j]*h[a*i*j] for j in w)) for i in w)
        assert arb(s[p]) < arb.const_euler()
        expected = -k-2*val(c,p)+2*(val(2*n,p) if n%p==0 else 0)
        assert vp(s[p],p) == expected
    t = {p:(5-p)**(20*n.bit_length()) for p in primes}
    g = sum(t[p]*s[p] for p in primes)/sum(t.values())
    assert all(vp(g,p)==vp(s[p],p) for p in primes)
    print(n, vp(g,2),vp(g,3),flush=True)

ctx.prec=180
for n in range(6,16):
    check(n)
