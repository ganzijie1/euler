from verify_gamma_pollaczek_prime import polynomial, integral, poly, primerange, factorial, rr
from functools import lru_cache


@lru_cache(None)
def square(j):
    b,c = poly([1]),poly([0,4])
    for i in range(1,j):
        b,c = c,(poly([0,4])*c+(i-1)*b)/(i+1)
    f = c*c
    return [f[2*i] for i in range(j+1)]


def check():
    hits = count = 0
    for n in range(3,104,2):
        q = polynomial(n)
        for m in (*range(1,12),n-1):
            w,rem = divmod(q(-m*m)**2-q*q,poly([m*m,1]))
            assert not rem
            z = integral(w,False)
            for p in primerange(5,n):
                k,r = divmod(n,p)
                h = (p-1)//2
                s = p-r
                if not (k+s <= h and k+r <= 2*h and m%p and 2*k+1<p):
                    continue
                c = m*m%p
                v = sum(int(x.p)*pow(int(x.q),-1,p)*pow(c,i-h,p)
                        for i,x in enumerate(square(r)) if i>h)%p
                value = ((2*k+1)*rr(s,2*m,p)**2-2*k*v)%p
                exp = (-pow(2,4*k-2,p)*pow(c,k-1,p)*value*
                       pow(2*k*(2*k+1)*factorial(k)**2,-1,p))%p
                y = z*p**(2*k+1)
                assert y.q%p and (y.p-y.q*exp)%p == 0,(n,m,p)
                count += 1
                hits += bool(value)
    print(count,hits)


if __name__ == "__main__":
    check()
