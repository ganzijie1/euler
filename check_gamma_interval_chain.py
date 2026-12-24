"""Check prime support and adjacent-window asymptotics."""
from math import comb,gcd,log,lgamma
from flint import fmpz


def numer(a,n):
    p,s = fmpz(1),fmpz(0)
    for j in range(a+1,a+n+1):
        p,s = p*j,s*j+p
    d = p//p.gcd(s)
    return int(d//d.gcd(fmpz(comb(a+n,n))))


def check(n):
    primes = [p for p in range(2,n+1) if fmpz(p).is_prime()]
    common = None
    for m in range(1,5):
        a = n*n+(m-1)*n
        value = numer(a,n)
        common = value if common is None else gcd(common,value)
        rest = value
        for p in primes:
            h = p
            while h<=n:
                if (a%h+n%h)<h:
                    rest //= gcd(rest,p)
                h *= p
        assert rest==1
        s = sum(log(p) for p in primes if p*p>n and n*n%p+m*(n%p)<p)
        if n>=1000:
            print(n,m,round(log(common)/n,6),round(s/n,6),round(0.5772156649015329+m*lgamma(1+1/m),6))


if __name__=='__main__':
    for n in (10,31,100,1000,5000,20000):
        check(n)
