"""Check the sign reversal for a single prime row using integers."""
from math import comb, isqrt, lcm, log


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p)+1))


def check(n, p):
    r = n//2
    d = lcm(*range(1, n+1))
    H = [0]
    for i in range(1, n+1):
        H.append(H[-1]+d//i)
    q = next(q for q in range(13*n//10+1, 14*n//10) if prime(q))
    W = [0]
    a = 1
    for i in range(q-n):
        W.append(W[-1]+2*a*(H[n-i]-H[i]))
        a = a*(n-i)**2//(i+1)**2

    def base(m):
        return W[m]-r*W[m-1]+comb(r,2)*W[m-2]

    t = 2*n+r-2*p
    X,Y = base(p-n), W[t+1]-W[t]
    assert X > 0 and Y > 0 and base(q-n) > 0
    assert (Y << (n//3)) < X < (Y << (3*n//8))
    print(n,p,q,round((log(X)-log(Y))/n,6))


if __name__ == '__main__':
    for start in (1000, 2000, 4000):
        n,p = next((n,p) for n in range(start,start+100)
                   for p in range(11905*n//10000+1,(11908*n+9999)//10000)
                   if prime(p))
        check(n,p)
