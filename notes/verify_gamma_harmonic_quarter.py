"""Check the short harmonic formula with a rational comparison at both ends."""
from flint import fmpq
from functools import cache
from verify_gamma_harmonic_reciprocal_short import coefficients


@cache
def quarter(d):
    M=(d+3)//4
    l=M.bit_length()-1
    def L(x):
        y=fmpq(0)
        for j in reversed(range(3*M)):
            y=x*x*y+fmpq(2,2*j+1)
        return x*y
    a=L(fmpq(1,3))
    g=fmpq.harmonic(M)-fmpq(1,2*M)+sum(
        fmpq.bernoulli(2*j)/(2*j*M**(2*j)) for j in range(1,3*M))
    return a,g-l*a-L(fmpq(M-2**l,M+2**l))


cases=list(range(4,81))+[100,128,256,512,1024,1312]
exceptions=[]
for d in cases:
    a,g=quarter(d)
    A,G=coefficients(d)
    error=max(abs(a-A),abs(g-G))
    if error**4*2**(9*d)>=1:
        exceptions.append(d)
    assert error**4*2**(9*d)<16,(d,float(error))
print(len(cases),'comparisons, exceptions to unit prefactor',exceptions)
