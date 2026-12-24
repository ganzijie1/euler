"""Bit lengths for the existing finite certificate, without computing gamma."""
from math import isqrt
from flint import fmpz


def measure(a,b):
    primes=bytearray(b'\1')*(b+1)
    primes[:2]=b'\0\0'
    for i in range(2,isqrt(b)+1):
        if primes[i]:
            primes[i*i::i]=bytes((b-i*i)//i+1)
    def product(bound):
        factors=[fmpz(2)]
        p=primes.find(1,2)
        while 0<p<=bound:
            v=p
            while v*p<=bound:
                v*=p
            factors.append(fmpz(v))
            p=primes.find(1,p+1)
        while len(factors)>1:
            if len(factors)%2:
                factors.append(fmpz(1))
            factors=[x*y for x,y in zip(factors[::2],factors[1::2])]
        return factors[0]
    x=product(a)
    y=product(b)
    print(a,b,x.bit_length(),y.bit_length(),(y//x).bit_length(),flush=True)
    assert x < 1<<48168057
    assert y > x<<48168058


if __name__=='__main__':
    measure(33380000,66790000)
