"""Trace pairs for sqrt(5)+2H_F-H_(F^2)-gamma, first two ranges."""
from flint import arb,ctx


def fib(n):
    if n<0:
        return (-1 if n%2==0 else 1)*fib(-n)
    a,b = 0,1
    for _ in range(n):
        a,b = b,a+b
    return a


def lucas(n):
    return fib(n-1)+fib(n+1)


def pair(t,n,j):
    if t==0:
        return 5*fib(j),lucas(j)
    return 5*(2*fib(n+j)+fib(j)),2*lucas(n+j)-lucas(j)


def verify():
    ctx.prec = 512
    root = arb(5).sqrt()
    phi = (1+root)/2
    count = 0
    maxsize = maxerr = 0
    for n in range(5,202,2):
        f = fib(n)
        x = root + 2*arb(f+1).digamma()-arb(f*f+1).digamma()
        for i in range(n):
            t = 2*i//n
            D = phi**i
            j = i-n*t
            a,b = pair(t,n,j)
            c,d = pair(t,n,j+1)
            assert abs(a*d-b*c)==(10 if t==0 else 50)
            for A,B in ((a,b),(c,d)):
                size = abs(B)/D
                err = abs(A-B*x)*D
                assert size<10 and err<50
                maxsize = max(maxsize,float(size.upper()))
                maxerr = max(maxerr,float(err.upper()))
            count += 1
    print(count,maxsize,maxerr)


if __name__=='__main__':
    verify()
