from verify_gamma_pollaczek_optimal import polynomial, integral, poly
from math import factorial
from sympy import primerange


def check():
    count = 0
    for p in primerange(3,44):
        n,a = p,1
        while n <= 400:
            q = polynomial(n)
            for m in (1,2,4,n-1,n+2,2*n+1):
                w,r = divmod(q(-m*m)**2-q*q,poly([m*m,1]))
                assert not r
                z = integral(w,False)*factorial(n)**2*p**a
                assert z.q%p and (z.p+2*z.q)%p == 0,(m,n,p)
                count += 1
            n,a = n*p,a+1
    print(count)


if __name__ == "__main__":
    check()
