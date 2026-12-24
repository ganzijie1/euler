from verify_gamma_pollaczek_optimal import polynomial, integral, poly
from sympy import primerange
from math import factorial


def rr(r, x, p):
    if r == 0:
        return 1
    u,v = 1, 2*x % p
    for j in range(1,r):
        u,v = v, (2*x*v+(j-1)*u)*pow(j+1,-1,p)%p
    return v


def check():
    count = hits = 0
    for n in range(3,94,2):
        q = polynomial(n)
        for m in range(1,33):
            a = q(-m*m)
            w, rem = divmod(a*a-q*q, poly([m*m,1]))
            assert not rem
            z = integral(w,False)
            for p in primerange(3,n+1):
                k,r = divmod(n,p)
                if k+r > (p-1)//2 or m%p == 0:
                    continue
                expect = (-pow(2,4*k-2,p)*pow(m,2*k-2,p)*rr(r,2*m,p)**2*
                          pow(2*k*factorial(k)**2,-1,p))%p
                y = p**(2*k+1)*z
                assert (int(y.p)*pow(int(y.q),-1,p))%p == expect, (m,n,p)
                if expect:
                    assert int((z/(a*a)).q) % p**(2*k+1) == 0
                    hits += 1
                count += 1
    print(count, hits)


if __name__=='__main__':
    check()
