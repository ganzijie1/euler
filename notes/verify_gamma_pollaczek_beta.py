from verify_gamma_pollaczek_reflection import square, polynomial, integral, poly, factorial, primerange
from math import comb


def check():
    count = hits = carries = 0
    for n in [*range(103,430,12),513,687,801,1001,1237,1611,2001]:
        q = polynomial(n)
        for m in (n-1,5):
            w,rem = divmod(q(-m*m)**2-q*q,poly([m*m,1]))
            assert not rem
            z = integral(w,False)*factorial(n)**2
            for p in primerange(7,int(n**0.5)+1):
                h = (p-1)//2
                k,r = divmod(n,p)
                t,v = divmod(k,h)
                a = 1
                while p**a <= n:
                    a += 1
                if not (v>a and m%p and (2*k)%p>2*a and 2*v+2*a<p):
                    continue
                c = m*m%p
                val = 0
                for i,x in enumerate(square(r) if r else [poly([1])[0]]):
                    u = (v+i-1)//h
                    b = int(x.p)*pow(int(x.q),-1,p)*pow(c,k+i-1,p)
                    for j in range(1,u+1):
                        b = b*(t+j)*pow(2*v+j,-1,p)%p
                    val += b
                exp = -pow(4,2*k,p)*factorial(r)**2*val*pow(4,-1,p)
                d = 2*k*comb(2*k+t,t)
                y = z*d*p
                assert y.q%p and (y.p-y.q*exp)%p==0,(n,p,m,k,t,v)
                count += 1
                hits += bool(exp%p)
                carries += d%p==0
    print(count,hits,carries)


if __name__ == "__main__":
    check()
