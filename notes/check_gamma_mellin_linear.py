"""Exact Stirling check of the cancellation formula for exp(-log(1+T)^2)."""
from math import factorial, comb
from sympy import primerange
from check_gamma_mellin_logradius import val


def check(N):
    cases = {}
    for p in primerange(5,N//2+1):
        for h in range(1,min(N//(2*p),p*p-3*p-1)+1):
            cases.setdefault(2*p*h,[]).append((p,h))
    fact = [1]
    row = [1]
    f = [1]
    count = 0
    cancellations=[]
    for n in range(1,N+1):
        fact.append(fact[-1]*n)
        f.append(0 if n%2 else (-1)**(n//2)*(fact[n]//fact[n//2]))
        row = [0]+[row[j-1]-(n-1)*row[j] for j in range(1,n)]+[1]
        if n not in cases:
            continue
        a = sum(i*j for i,j in zip(f,row))
        for p,h in cases[n]:
            d = (p-1)//2
            r = 0
            if h%p>d:
                x = fact[h+d]//fact[h]//p
                r = (-1)**d*comb(2*h+p-1,p)*pow(x,-1,p)%p
            z = 2*h+val(fact[h],p)
            v = val(fact[n],p)
            left = (a//p**(v-z))*pow(fact[n]//p**v,-1,p)%p
            expected = (-1)**h*(1+r)*pow(fact[h]//p**(z-2*h),-1,p)%p
            assert left==expected,(p,h,left,expected)
            if not left:
                assert (p,h-1) not in cancellations
                cancellations.append((p,h))
            count+=1
    print(count,len(cancellations),cancellations[:8])


if __name__=="__main__":
    check(900)
