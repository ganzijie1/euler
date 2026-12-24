"""Check the extra p factor via the Fermat quotient of shifted log rows."""
from math import comb, lcm
from notes.gamma_sondow_cone import prime


def check(n):
    d = lcm(*range(1,3*n+1))
    H = [0]
    for k in range(1,3*n+1):
        H.append(H[-1]+d//k)
    a = [comb(n,k)**2 for k in range(n+1)]
    b = [2*w*(H[n-k]-H[k]) for k,w in enumerate(a)]
    count = lost = transitions = carry = 0
    for p in range(3,n+1):
        if p*p <= 3*n or not prime(p):
            continue
        def quotient(t):
            if not t%p:
                t //= p
            return (pow(t,p-1,p*p)-1)//p
        q = [0]+[quotient(t) for t in range(1,3*n+1)]
        def log_unit(t):
            if not t%p:
                t //= p
            z = pow(t,p-1,p**3)-1
            return (z-z*z*pow(2,-1,p**3))*pow(p-1,-1,p**3) % (p**3)
        logs = [0]+[log_unit(t) for t in range(1,3*n+1)]
        prev = None
        for m in range(n+1,2*n+1):
            if m%p == 0 or m%p+n%p >= p:
                prev = None
                continue
            if 2*(n%p) > p:
                base = sum(a[k]*H[m-1+k] for k in range(n+1))
                assert base % p == 0
                carry += 1
            delta = sum(a[k]*(d//(m+k))-p*b[k]*q[m+k] for k in range(n+1))
            assert delta % (p*p) == 0
            lifted = sum(a[k]*(d//(m+k))+b[k]*logs[m+k] for k in range(n+1))
            poles = sum(a[k]*(d//(m+k)) for k in range(n+1) if (m+k)%p==0)
            assert (lifted-poles) % (p**3) == 0
            l,block = n//p,m//p
            first = p-m%p
            factor = sum(comb(l-1,v)**2*pow(block+1+v,-1,p) for v in range(l))
            predicted = (d//p)*(a[first]//(p*p))*factor
            assert poles % (p**3) == (predicted % p)*p*p
            if prev is not None:
                assert ((n+m)**2*poles-(m-1)**2*prev) % (p**3) == 0
                transitions += 1
            prev = poles
            if p > 2*n//3:
                assert poles % (p**3)
            lost += bool(lifted % (p**3))
            count += 1
    return count,lost,transitions,carry


if __name__ == '__main__':
    print(list(map(sum,zip(*(check(n) for n in range(6,81))))))
