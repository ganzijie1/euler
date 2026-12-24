from math import factorial as fac
from sympy import primerange


def m(k):
    return fac(k-1)+2*fac(2*k+1)-2*fac(2*k-1)


def check(p):
    e=(-1)**((p-1)//2)
    h=fac((p-1)//2)%p
    a,b=[1],[0,1]
    for j in range(1,4*p):
        a,b=b,[((b[i-1] if i else 0)-j*j*(a[i] if i<len(a) else 0))%p
               for i in range(j+2)]
        if j+1==p:
            assert b==[0,(-e)%p]+[0]*(p-2)+[1]
        if j+1 in (2*p,4*p):
            val=sum(b[2*k]*m(k) for k in range(1,len(b)//2+1) if b[2*k])%p
            assert val==(10-2*e*h if j+1==2*p else 229-2*e*h)%p


if __name__=='__main__':
    for p in primerange(7,300):
        check(p)
    print('ok')
