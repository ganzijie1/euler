"""Exact arithmetic checks for the paired Binet Pade approximants."""
from fractions import Fraction as Q
from math import comb, gcd, lcm, prod
from sympy import Matrix, bernoulli, primerange
from flint import arb, ctx


def exponent(x):
    d = x.denominator
    return (d & -d).bit_length()-1


def correction(m):
    r = 2**m-1
    mu = [abs(bernoulli(2*j))/(2*j) for j in range(1,2*r+2)]
    mat = Matrix(r,r,lambda i,j:mu[i+j+1])
    q = [Q(1)] + list(map(Q,mat.inv()*Matrix([-b for b in mu[:r]])))
    assert all(exponent(b) == 0 and b.numerator%2 == 0 for b in q[1:])
    assert q[2**(m-1)].numerator%4 == 2
    def value(n):
        z = -n*n
        den = sum(b*z**j for j,b in enumerate(q))
        num = sum(q[j]*sum(Q(mu[j-1-i])*z**i for i in range(j))
                  for j in range(1,r+1))
        y = -num/den
        assert exponent(y) == m
        return y
    if m >= 2:
        common = lcm(*(b.denominator for b in q))
        checked = skipped = 0
        for p in primerange(7,2*r+2):
            d = (p-1)//2
            L, rem = divmod(r,d)
            if 2*L+1 >= p:
                continue
            a = [int(common*b)%p for b in q]
            assert any(a[:d]) and not any(a[min(rem,d-1-rem)+1:d])
            for i,b in enumerate(a):
                j = i//d
                factor = (-1)**(j*(d+1))*comb(L,j)*comb(L+j,j)
                assert (b-a[i%d]*factor)%p == 0
            residue = sum(Q(2,j) for j in range(1,L+1))
            for x in (32,64,128):
                if not sum(a[j]*(-x*x)**j for j in range(d))%p:
                    den = sum(int(common*b)*(-x*x)**j for j,b in enumerate(q))
                    v = p*value(x)
                    actual = v.numerator*pow(v.denominator,-1,p)%p if v.denominator%p else None
                    print("root",r,p,x,"den/p",den//p%p,"actual",actual,"generic",residue)
                    slope = sum(-2*j*x*int(common*q[j])*(-x*x)**(j-1)
                                for j in range(1,r+1)) % p
                    base = den//p % p
                    generic = residue.numerator*pow(residue.denominator,-1,p)%p
                    assert base and actual is not None and actual != generic
                    defect = (actual-generic)*base % p
                    seen = set()
                    for t in range(p):
                        lifted = p*value(x+2*p*t)
                        linear = (base+2*t*slope)%p
                        if not linear:
                            assert lifted.denominator%p == 0
                            continue
                        observed = lifted.numerator*pow(lifted.denominator,-1,p)%p
                        assert (observed-generic)*linear%p == defect
                        seen.add(observed)
                    assert len(seen) == (p-1 if slope else 1) and generic not in seen
                    print("slope",slope,"distinct residues",len(seen))
                    skipped += 1
                    continue
                assert (p*value(x)-residue).numerator%p == 0
                checked += 1
        print("degree",r,"verified",checked,"exceptional",skipped)
    return value, Q(mu[-1])


if __name__ == "__main__":
    with ctx.workprec(1024):
        for m in range(1,6):
            f, moment = correction(m)
            for k in (5,7,9):
                n = 2**k
                def sample(x):
                    return sum(Q(1,j) for j in range(1,x+1))-Q(1,2*x)+f(x)
                y = (k+1)*sample(n)-k*sample(2*n)
                pad = (k+1)*f(n)-k*f(2*n)
                b, d = (y-pad).denominator, pad.denominator
                mismatch = b*d//gcd(b,d)**2
                assert y.denominator % mismatch == 0
                band = prod(primerange(n+1,2*n+1))
                d0,d1,d2 = (f(x).denominator for x in (n,2*n,4*n))
                overlap = gcd(band,lcm(gcd(d0,d1),gcd(d0,d2),gcd(d1,d2)))
                next_y = (k+2)*sample(2*n)-(k+1)*sample(4*n)
                assert (y.denominator*next_y.denominator*overlap) % band == 0
                shared = gcd(band,pad.denominator)
                assert y.denominator % (band//shared) == 0
                assert gcd(band,(y-pad).denominator) == band
                assert exponent(y) == k+2
                err = arb.const_euler()-arb(y.numerator)/y.denominator
                bound = (k+1)*moment/n**(4*(2**m-1)+2)
                assert 0 < err < arb(bound.numerator)/bound.denominator
                bits = (-err.log()/arb(2).log()).floor().unique_fmpz()
                print(m,k,exponent(y),y.denominator.bit_length(),bits,
                      "overlap", overlap, "mismatch bits", mismatch.bit_length(),
                      "shared", shared, "removed", band//gcd(band,y.denominator))
