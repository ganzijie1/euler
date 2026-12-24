"""Check the central p-adic plateau for shifted Sondow rows."""
from math import comb, lcm
from fractions import Fraction as F
from notes.gamma_sondow_cone import prime


def check(n):
    d = lcm(*range(1,n+1))
    H = [0]
    for i in range(1,n+1):
        H.append(H[-1]+d//i)
    W = [0]
    for k in range(n):
        W.append(W[-1]+2*comb(n,k)**2*(H[n-k]-H[k]))
    count = 0
    for p in range(2*n//3+1,n+1):
        if not prime(p):
            continue
        a = n-p
        base = W[a+1]
        assert base % p == (2*(d//p)*comb(2*a,a)) % p != 0
        assert all((v-base) % (p**3) == 0 for v in W[a+1:p+1])
        count += 1
    extra = [0,0]
    for p in range(2*n//7+1,n//2+1):
        if not prime(p) or p*p <= n or p <= 19:
            continue
        l,a = divmod(n,p)
        if 2*a >= p:
            continue
        start = a+1 if l == 2 else p+a+1
        end = p if l == 2 else 2*p
        factor = 3 if l == 2 else 38*pow(3,-1,p)
        base = W[start]
        assert base % p == factor*(d//p)*comb(2*a,a) % p != 0
        assert all((v-base) % (p**l) == 0 for v in W[start:end+1])
        extra[l-2] += 1
    carry = 0
    for p in range(3,n+1):
        if p*p <= n or not prime(p):
            continue
        l,a = divmod(n,p)
        if 2*a < p:
            continue
        i = (l-1)//2 if l%2 else 0
        start,end = i*p+a+1,(i+1)*p
        factor = sum(2*comb(l,v)**2 * sum(F(1,k) for k in range(v+1,l-v+1))
                     for v in range(i+1))
        expected = factor*(d//p)*comb(2*a,a)*(1+2*l)
        assert (W[start]*expected.denominator-expected.numerator) % (p*p) == 0
        assert all((v-W[start]) % (p**(2+l%2)) == 0 for v in W[start:end+1])
        carry += 1
    return count,*extra,carry


def check_reduction(n):
    r = n//2
    M = 2*n+r
    d = lcm(*range(1,M+1))
    a = [comb(n,k)**2 for k in range(n+1)]
    diff = [sum(v*(d//(n+h+k)) for k,v in enumerate(a))
            for h in range(1,r+1)]
    counts = [0,0]
    general = [0,0]
    for p in range(2,M+1):
        if not prime(p) or p*p <= M:
            continue
        for h,delta in enumerate(diff,1):
            if (n+h)%p == 0 or (n+h)%p+n%p >= p:
                continue
            if p <= n:
                assert delta % p == 0
                general[0] += 1
            elif n+h > p and 2*n+h < 2*p:
                assert sum(v*(d//p) for v in a) % p == 0
                general[1] += 1
    for p in range(2*n//3+1,n+1):
        if not prime(p):
            continue
        for h in range(1,r+1):
            if 3*p > M:
                group = 0
            elif 2*p < n+h:
                group = 1
            else:
                continue
            assert diff[h-1] % p == 0
            counts[group] += 1
    return counts+general


if __name__ == '__main__':
    print(list(map(sum,zip(*(check(n) for n in range(6,401))))))
    print(list(map(sum,zip(*(check_reduction(n) for n in range(12,201))))))
