from collections import defaultdict
from fractions import Fraction as Q
from math import comb, isqrt
from sympy import factorint, Matrix
from verify_gamma_quantum_bessel_unit import build


def primes(M):
    return [p for p in range(2,M) if all(p%j for j in range(2,isqrt(p)+1))]


def verify(D,M):
    chosen=[p for p in primes(M) if p*3>M and p*2<M and p%3==2]
    assert len(chosen)>=2 and min(chosen)>12*(D+1)+3
    weights=defaultdict(int)
    harmonics=[Q(0)]
    for i in range(1,M+1):
        harmonics.append(harmonics[-1]+Q(1,i))
    def h(i):
        return harmonics[i]-Q(1,2*i)
    def value():
        return sum(w*h(i) for i,w in weights.items())
    def pair(i,c):
        weights[2*i]+=c*(2*i)**D
        weights[i]-=c*(2*i)**D
    def insert(i,c):
        pair(i,c)
        for j in range(1,D+2):
            pair(j,-c*(-1)**(D+1-j)*comb(i-1,j-1)*comb(i-j-1,D+1-j))
    for p in chosen:
        insert(p,1)
    cutoff=max(2*(D+1),isqrt(M))
    for p in reversed(primes(M)):
        if p<=cutoff:
            break
        frac=p*value()
        assert frac.denominator%p
        insert((p+1)//2,(-frac.numerator*pow(frac.denominator,-1,p))%p)
        assert value().denominator%p
    B=value().denominator
    assert all(p<=cutoff for p in factorint(B))
    for i in weights:
        weights[i]*=B
    change=value()
    assert change.denominator==1
    first,u=build(2,D)
    second,v=build(3,D)
    x=pow(u,-1,v)
    y=(1-x*u)//v
    for i in set(first)|set(second):
        weights[i]-=change.numerator*(x*first[i]+y*second[i])
    assert value()==0
    for k in range(D+1):
        assert sum(Q(w,i**k) for i,w in weights.items())==0
    logs=defaultdict(int)
    for i,w in weights.items():
        for p,k in factorint(i).items():
            logs[p]+=k*w
    assert not any(logs.values())
    for p in chosen:
        assert weights[p]==-B*(2*p)**D and weights[2*p]==B*(2*p)**D
    rset=[1,3,6,8,12][:len(chosen)]
    mat=Matrix([[sum(weights[i]*i**(2*r) for i in [p,2*p])
                 for p in chosen[:len(rset)]] for r in rset])
    assert mat.det()
    print(D,M,len(chosen),len(rset))


if __name__=="__main__":
    for D in [2,4,6,8,10]:
        verify(D,60*(D+1))
