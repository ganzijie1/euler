from verify_gamma_orbit_q_rational import term
from flint import fmpq
from sympy import primerange
from math import isqrt,log


def check(k):
    d = 2**(k-4)
    total = (k+2)*term(k)[0]-(k+1)*term(k+1)[0]
    odd = int(total.q)
    odd //= odd & -odd
    count=miss=0
    for p in primerange(isqrt(2*d)+1,2*d+1):
        value=total*p
        assert int(value.q)%p
        r=2*d//p
        h = sum((fmpq(1,j) for j in range(1,r+1)),fmpq(0))
        half = sum((fmpq(1,j) for j in range(1,r//2+1)),fmpq(0))
        delta=value-(k+2)*half+(k+1)*h
        assert int(delta.p)%p==0
        count+=1
        miss+=int(odd%p!=0)
    print(k,count,miss,round(log(odd)/(2*d),5))


if __name__=='__main__':
    for k in range(8,17):
        check(k)
