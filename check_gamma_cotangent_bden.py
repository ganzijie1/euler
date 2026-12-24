"""Check the leading prime denominator of the harmonic eta functional."""
from math import factorial, isqrt
from flint import fmpq, fmpq_poly
from sympy import primerange


def eta(d):
    return (2**(d+1)-1)*fmpq.bernoulli(d+1)/(d+1)


def mod(x, p):
    return int(x.p)*pow(int(x.q), -1, p) % p


def run(n):
    moments = [eta(d) for d in range(n+1)]
    X = fmpq_poly([0,1])
    P = X
    tests = sharp = 0
    for k in range(1,n+1,2):
        if k>1:
            P = P*(X**2-((k-1)//2)**2)/((k-1)*k)
        B = sum(P[d]*moments[d]*fmpq.harmonic(d) for d in range(1,k+1,2))
        for p in primerange(isqrt(k)+1,k+1):
            p = int(p)
            t,r = divmod(k,p)
            if t+r>=p:
                continue
            low = sum(P[d]*moments[d] for d in range(1,t+r+1,2))
            assert mod((p*B*t+low)*p**t,p)==0
            tests += 1
            if r<=1:
                assert mod(p**(t+1)*B,p)==mod(
                    (-1)**(t-1)*p**t*moments[t+r]/(factorial(k)*t),p)
                sharp += int(mod(moments[t+r],p)!=0)
    print(n,tests,sharp)


if __name__ == '__main__':
    run(301)
