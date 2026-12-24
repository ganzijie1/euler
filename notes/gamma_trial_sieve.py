"""Integer-only sufficient exclusion test for the shared trial."""
from sympy import primerange
from flint import fmpq, fmpz_poly
from math import lcm


def scan(k):
    n = 1 << k
    primes = list(primerange(3,24*n))
    harmonic = []
    for p in primes:
        if p > 2*n:
            break
        if p*p > 2*n and sum((1 if i<=n//p else -k)*pow(i,-1,p)
                              for i in range(1,2*n//p+1)) % p:
            harmonic.append(p)
    old,c = 0,1
    survivors = []
    for j in range(1,12*n):
        for h in (2*j-1,2*j):
            assert (4*n*c)%h == 0
            old,c = c,old+4*n*c//h
        if j <= n//16:
            continue
        threshold = 2*c*c*(8*n*n+(2*j+1)**2)
        product = (k+1)*(2*j+1)
        for p in harmonic:
            if p > 4*j+1 and c%p:
                product *= p
        if product > threshold:
            continue
        for p in primes:
            if p > 2*j:
                break
            a = 2*j//p
            if p*p<=2*n or p<=2*a+1 or 4*j >= (2*a+1)*(p-1):
                continue
            if c%p:
                product *= p**(2*a+1)
                if product > threshold:
                    break
        if product <= threshold:
            survivors.append(j)
    print(n,12*n-1-n//16,len(survivors),survivors[:8])
    return survivors


def verify(k, survivors):
    n = 1 << k
    top = max(survivors)
    moments = [(k+1-fmpq(k,4**h))*abs(fmpq.bernoulli(2*h))/(2*h)
               for h in range(1,2*top+1)]
    common = lcm(*(int(v.denom()) for v in moments))
    weights = [int(v*common) for v in moments]
    harmonic = sum(fmpq(1 if i<=n else -k,i) for i in range(1,2*n+1))-fmpq(k+2,4*n)
    t = fmpz_poly([0,1])
    prev,poly = fmpz_poly(),fmpz_poly([1])
    old,c = 0,1
    best = None
    for i in range(top):
        prev,poly = poly,(16*t-2*(2*i+1)**2)*poly-(2*i)**2*(2*i-1)*(2*i+1)*prev
        j = i+1
        for h in (2*j-1,2*j):
            old,c = c,old+4*n*c//h
        if j not in survivors:
            continue
        den = poly(-n*n)**2
        quotient,rem = divmod(den-poly*poly,t+n*n)
        assert not rem
        z = harmonic + fmpq(sum(x*w for x,w in zip(quotient.coeffs(),weights)),common*den)
        if j == survivors[0]:
            from notes.gamma_pade_trial import trial
            assert z == harmonic+(k+1)*trial(j,n)[0]-k*trial(j,2*n,2)[0]
        score = fmpq(z.denom()*(k+1)*(2*j+1),2*c*c*(8*n*n+(2*j+1)**2))
        assert score > 1, (k,j)
        if best is None or score < best[0]:
            best = score,j
    print("verified",len(survivors),"smallest bound at",best[1],"floor bits",int(best[0].floor()).bit_length())


if __name__ == "__main__":
    for k in range(4,9):
        verify(k,scan(k))
