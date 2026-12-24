from math import factorial, gcd, log, lcm
from flint import fmpq


def verify(N=512):
    p,q,s = [fmpq(0),fmpq(1)], [1,2], [0,1]
    x,y,d,L = 1,0,1,1
    alt = sum((-1)**i*factorial(i) for i in range(2*N+1))
    for n in range(1,N+1):
        p.append(2*(n+1)*p[-1]-n*n*p[-2]-1+fmpq(2,n+1))
        for v in (q,s):
            v.append(2*(n+1)*v[-1]-n*n*v[-2])
        d *= n*(n+1)
        L = lcm(L,n+1)
        x = n*(n+1)*x+(1-n)*q[n]
        y = n*(n+1)*y+(1-n)*s[n]
        assert (n+1)*(p[n+1]*q[n]-p[n]*q[n+1])==x
        assert (n+1)*(p[n+1]*s[n]-p[n]*s[n+1])==y
        assert L*(y-alt*x)%d==0
        assert L*(d//gcd(x,d))*y%d==0
        if n>=16 and not n&(n-1):
            print(n,round(log(d//gcd(x,d))/(n*log(n)),6))


if __name__=="__main__":
    verify()
