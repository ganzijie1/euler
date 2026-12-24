"""Exact lift, with simultaneous interpolation at d and 2d."""
from fractions import Fraction as F
from math import gcd, isqrt
from sympy import divisors, mobius, totient
from flint import fmpq_mat


def check(d):
    terms = [(l,int(mobius(d//l)*totient(l))) for l in divisors(d)]
    def gram(i,j):
        return sum(w*(int((i-j)%l==0)-int((i+j)%l==0))
                   for l,w in terms)
    indices = [i for i in range(1,2*isqrt(d)+1) if gcd(i,d)==1]
    targets = [(i*i+3 if i%2==0 else (2*i)**2+3-(i+1)) for i in indices]
    matrix = fmpq_mat([[gram(i,j) for j in indices] for i in indices])
    sol = matrix.solve(fmpq_mat([[v] for v in targets]))
    def g(a):
        return sum(F(str(sol[j,0]))*gram(2*a,i) for j,i in enumerate(indices))
    values = {i:g(i) for i in range(d) if gcd(i,d)==1}
    for i in range(1,isqrt(d)+1):
        if gcd(i,d)>1:
            continue
        assert values[i]==(2*i)**2+3
        if i%2:
            assert values[i]-values[i*pow(2,-1,d)%d]==i+1
    for p in (2,3,5,7):
        for a,v in values.items():
            terms_at_lifts = []
            for k in range(p):
                b = a+k*d
                if b%p==0:
                    terms_at_lifts.append(values[b//p%d])
                elif d%p==0:
                    terms_at_lifts.append(v/p)
                else:
                    terms_at_lifts.append((v-values[b*pow(p,-1,d)%d])/(p-1))
            assert sum(terms_at_lifts)==v
    print(d,len(indices),float(max(map(abs,values.values()))/max(map(abs,targets))))


if __name__=='__main__':
    for d in (127,225,315,675,945):
        check(d)
