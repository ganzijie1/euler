"""Exact residue witnesses based only on rational Binet enclosures."""
from math import gcd,prod
from random import Random
from sympy import primerange
from gamma_dyadic_binet import certificate


def witness(Y):
    primes=list(map(int,primerange(Y//2,Y)))
    k=3
    while True:
        L,_,w,a=certificate(k)
        if (Y**10+1)*w<L:
            break
        k+=1
    A,D=a.numerator,a.denominator
    rnd=Random(Y)
    for step in range(1,30*Y+1):
        seq=rnd.sample(primes,8)
        q=prod(seq[:7])
        m,z=divmod(A*q,D)
        if D<Y*z and Y*z<2*D and gcd(q,m)==1:
            assert 1<Y*(a*q-m)<Y*((a+w/L)*q-m)<3
            Q=q*seq[7]
            assert m*seq[7]%seq[7]==0
            assert 0<a*Q-m*seq[7]<(a+w/L)*Q-m*seq[7]<3
            return k,step,seq,q,m
    raise ValueError(Y)

if __name__=='__main__':
    for k in range(7,19):
        print(2**k,witness(2**k),flush=True)
