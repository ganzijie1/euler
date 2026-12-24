"""Check the integer Bernstein certificates using only the standard library."""
from fractions import Fraction
from pathlib import Path
from math import comb
import json


def verify(D,S,A,raw):
    p={int(n):v for n,v in raw.items()}
    assert all(type(v) is int and 1<=n<=D+1 for n,v in p.items())
    assert S>0 and sum(n*c for n,c in p.items())==S
    assert sum(p.values())==p.get(1,0)==0
    for prime in range(2,D+2):
        if any(prime%i==0 for i in range(2,prime)):
            continue
        power=prime
        while power<=D+1:
            assert sum(n*c for n,c in p.items() if n%power==0)==0
            power*=prime
    h=Fraction()
    total=Fraction()
    for n in range(1,D+2):
        h+=Fraction(1,n)
        total+=p.get(n,0)*(n*h-Fraction(1,2))
    assert total==A
    t=[-sum(c*comb(D-n+1,j) for n,c in p.items()) for j in range(D+1)]
    assert min(t)>=0 and t[1]==S
    bound=sum(Fraction(v,comb(D,j)) for j,v in enumerate(t))/(12*(D+1))
    assert bound>0
    return bound


if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('gamma_residue_integral_certs.json').read_text())
    for d,s,a,p in data:
        print(d,s,a,verify(d,s,a,p))

def log_interval(n):
    # log(n) = k log(2) + 2 atanh((n-2^k)/(n+2^k))
    def part(z):
        v=2*sum(z**j/j for j in range(1,41,2))
        return v,v+2*z**41/(41*(1-z*z))
    k=n.bit_length()-1
    return [k*x+y for x,y in zip(part(Fraction(1,3)),part(Fraction(n-2**k,n+2**k)))]


def relaxed_lower(d):
    a,b,c=([i*x for x in log_interval(i)] for i in range(d-1,d+2))
    denominator=d*(c[0]-2*b[1]+a[0])
    assert denominator>0
    return 1+sum(Fraction(1,i) for i in range(1,d+1))-(c[1]-b[0])/denominator


if __name__=='__main__':
    assert 246*relaxed_lower(240)-142>Fraction(22,10**6)
    d,s,a,p=json.loads(Path(__file__).with_name('gamma_cert_280.json').read_text())
    assert (d,s,a)==(280,246,142)
    u=verify(d,s,a,p)
    assert u<Fraction(4949,10**6)
    print(d,s,a,u,float(u))
    d,s,a,p=json.loads(Path(__file__).with_name('gamma_cert_241.json').read_text())
    assert (d,s,a)==(241,246,142)
    u=verify(d,s,a,p)
    assert u<Fraction(494652,10**8)
    print(d,s,a,u,float(u))
