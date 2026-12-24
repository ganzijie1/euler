"""Finite levels of the rank-one test at odd primes."""
from flint import arb,ctx
from sympy import primerange


def corrected(p,m):
    n = p**m
    def h(t):
        return arb(t+1).digamma()+arb.const_euler()-arb(1)/(2*t)
    return int((n*((m+1)*h(n)-m*h(p*n))).floor().unique_fmpz())


def sums(p,n,mod):
    s = 0
    for i in range(1,n+1):
        if i%p:
            s = (s+pow(i,-1,mod))%mod
        yield s


def test(p,m):
    mod = p**m
    a = [0]+list(sums(p,2*mod,mod))
    for i in range(mod):
        assert a[i]==a[i+mod]==a[mod-1-i]
    return mod


if __name__=='__main__':
    ctx.prec = 160
    print(sum(test(p,m) for p in primerange(3,30) for m in range(1,4)))
    pairs = []
    for p in primerange(3,5000):
        x,y = corrected(p,1),corrected(p,2)
        assert x==int((p*arb.const_euler()).floor().unique_fmpz())
        assert y==int((p*p*arb.const_euler()).floor().unique_fmpz())
        a = [0]+list(sums(p,p,p))
        if a[x]==a[y%p]:
            pairs.append((p,x,y%p,(x-y)%p==0 or (x+y+1)%p==0))
    print(pairs)
    for p,x,y,reflection in pairs:
        partial = [0]+list(sums(p,p,p))
        print(p,[partial[corrected(p,m)%p] for m in range(1,6)])
