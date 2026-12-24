from math import comb
from sympy import primerange


def check():
    count = 0
    for p in primerange(5,150):
        x,y = 3,1
        scaled = sum((p if i%p else 1)*pow((i if i%p else i//p)*2**i,-1,p*p)
                     for i in range(1,2*p+1))
        for n in range(2*p,3*p-1):
            if n==2*p:
                x = sum(comb(n,j) for j in range(p,n+1))
            a,b = comb(n,p-1),comb(n,2*p-1)
            assert (a*(n+1)-2*p)%(p*p)==0
            assert (b*(n+1)-2*p)%(p*p)==0
            assert (x*pow(2,2*p-n,p)-3)%p==0
            assert (y*pow(2,2*p-n,p)-1)%p==0
            ratio = (x-y)*pow(x-2*y,-1,p*p)
            assert (ratio-16*scaled+8+16*(2**(p-1)-1))%(p*p)==0
            scaled += p*pow((n+1)*2**(n+1),-1,p*p)
            x,y = 2*x+a,2*y+b
            count += 1
    print(count)


if __name__ == '__main__':
    check()
