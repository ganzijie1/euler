from sympy import primerange


def values(n, m):
    q0, q1 = 1, 2
    v = [1, 1]
    for j in range(2, n+1):
        q0, q1 = q1, (2*j*q1 - (j-1)**2*q0) % m
        v.append((q1 + j*j*v[-1]-2*j*q0) % m)
    return v


singular = []
tests = 0
for p in primerange(2, 10000):
    w = values(2*p-1, p*p)
    for r in range(p):
        if w[r] % p:
            continue
        b = (w[r+p]-w[r])//p % p
        if b == 0:
            singular.append((p, r, w[r]//p))
        for k in range(1, 10):
            if p**k > 10000:
                break
            m = p**k
            a = values(3*m, m*p)
            for x in range(r, 2*m, p):
                assert (a[x+m]-a[x]-b*m) % (p*m) == 0
                tests += 1

assert singular == [(19, 10, 11)]
print('singular', singular, 'lift checks', tests)
