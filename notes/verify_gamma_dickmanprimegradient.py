"""Compare differentiation of finite sums to the prime-power formula."""
from math import log, fsum
from sympy import primerange


def val(n, r):
    a = 0
    while n % r == 0:
        a += 1
        n //= r
    return a


def check(p, l, n):
    signs = [(1,1), (p,-1), (l,-1), (p*l,1)]
    bound = p*l*n
    H, B = [0.], [0.]
    for i in range(1,bound+1):
        H.append(H[-1]+1/i)
        B.append(B[-1]+log(i)/i)
    def delta(d):
        v = fsum(c*H[b*n//d] for b,c in signs)
        u = fsum(c*(log(b)*H[b*n//d]-B[b*n//d]) for b,c in signs)
        return u,v
    J = fsum(c*(log(b/j)**2-log(n)**2)/(2*j) for b,c in signs for j in range(1,b*n+1))
    gradient = []
    loss = []
    err = []
    for r in primerange(2,bound+1):
        a = fsum(c*val(b,r)*(log(b)*H[b*n]-B[b*n]) for b,c in signs)
        a -= val(n,r)*log(n)*delta(1)[1]
        d = r
        while d<=bound:
            u,v = delta(d)
            a -= (u-log(d)*v)/d
            loss.append(log(r)*log(d)*v/d)
            d *= r
        gradient.append(log(r)*a)
        if r<12 or r>bound-10:
            direct = fsum(c*(log(b/j)*(val(b,r)-val(j,r))-log(n)*val(n,r))/j for b,c in signs for j in range(1,b*n+1))
            err.append(abs(a-direct))
    assert max(err)<1e-9
    assert abs(fsum(gradient)-2*J)<1e-8
    print(p,l,n,max(err),fsum(gradient)-2*J,fsum(loss))


if __name__ == '__main__':
    for p,l in [(2,3),(3,5),(5,7)]:
        for n in [1,6,31,100,500]:
            check(p,l,n)
