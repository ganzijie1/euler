from math import gcd,isqrt,lcm
from sympy import isprime,nextprime


def check(M):
    m=isqrt(49*M//100)
    k=int(nextprime(isqrt(M)))-1
    a=1<<((M//16).bit_length()-1)
    b=min(isqrt(4*M//25),M//m-k+1)
    assert b>=1
    special=0
    for i in range(1,k):
        z=2**i-1
        for g in range(3,min(m,k)+1):
            z=gcd(z,pow(g,i,z)-1)
            if z==1:
                break
        q=i+1
        expected=q if q>m and isprime(q) else 1
        assert z==expected and m*(b+k-1)<=M,(M,i,z,expected)
        if z>1:
            u=min(3,M//q-q+1)
            assert u>=1 and q*(u+i)<=M
            special+=1
    L=lcm(*range(1,M+1))
    row=[L//((2*j+1)*(2*j+2)) for j in range(a,M//2)]
    for _ in range(k-1):
        row=[c-d for c,d in zip(row,row[1:])]
    assert gcd(*row)==1
    return special


if __name__=='__main__':
    for q in [29,37,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107]:
        print(q,[check(q*q+i) for i in (-1,1,3)],flush=True)
