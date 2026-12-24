from math import comb,lcm
from sympy import primerange


def check(limit):
    D=lcm(*range(1,limit+1))
    H=[0]
    for i in range(1,limit+1):
        H.append(H[-1]+D//i)
    cases=boundary=equal=0
    for n in range(1,limit+1):
        w=[0]*(n+1)
        c=1
        for i in range(n):
            w[i+1]=w[i]+2*c*c*(H[n-i]-H[i])
            c=c*(n-i)//(i+1)
        C=comb(2*n,n)
        for p in primerange(3,2*n+1):
            if p*p<=2*n:
                continue
            t=n//p
            step=min(2*t+1,p-1)
            b=C*D-p*sum(w[p-n%p::p])
            e=D
            while e%p==0:
                e//=p
            assert b%(D//e*p**step)==0
            exact=b%(D//e*p**(step+1))!=0
            equal+=exact
            cases+=1
            if 2*t==p-1:
                boundary+=1
                assert exact
                assert (b//(D//e*p**step)*pow(e,-1,p)-comb(2*(n%p),n%p)*pow(factorial_mod(t,p),2,p))%p==0
    print(limit,cases,equal,boundary)


def factorial_mod(k,p):
    r=1
    for i in range(1,k+1):
        r=r*i%p
    return r


if __name__=='__main__':
    check(500)
