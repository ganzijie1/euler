from flint import fmpq as Q
from verify_gamma_quantum_bessel_bridge import logtwo


def v(q,p):
    n,d = int(q.p),int(q.q)
    if not n:
        return 1000
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    while d%p == 0:
        d //= p
        e -= 1
    return e


def test(p,levels):
    for k in range(2,levels+1):
        n = p**k
        s = sum(Q(1,j) for j in range(1,n//2+1) if j%p)
        f = sum(Q(1,j*j) for j in range(1,n) if j%p)
        z = (s+Q(2*(p-1),p)*logtwo(p,4*k+5))/(n*n)
        e = v(8*z+7*f/n,p)
        assert e>=k
        print(p,k,e)


if __name__ == "__main__":
    for p,k in [(3,8),(5,5),(7,4),(11,3)]:
        test(p,k)
