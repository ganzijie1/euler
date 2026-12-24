"""Check the local interpolation permutation by direct rational arithmetic."""
from fractions import Fraction as F
from math import prod


def residue(x, mod):
    return x.numerator*pow(x.denominator, -1, mod) % mod


def test(p, k):
    # B=p^(k+2), so B contributes zero log and inverse powers vanish.
    mod = p**(k+2)
    count = p**k
    h = (p-1)//2
    vals = []
    for t in range(1, count+1):
        nodes = [*range(1, h+1), 1+p*t]
        total = F(1)
        for a in nodes:
            weight = prod(F(b*b, b*b-a*a) for b in nodes if b != a)
            precision = p**(2*k+5)
            z = pow(a, p-1, precision)-1
            log = sum(F((-1)**(i-1)*pow(z, i, precision), i)
                      for i in range(1, 3*k+9))/(p-1)
            total -= weight*log
        u = residue(total, mod)
        assert (2*u+p*(2+t))%(p*p) == 0
        vals.append((u//p)%count)
    assert len(set(vals)) == count
    return count


if __name__ == "__main__":
    print(sum(test(p,k) for p,k in [(5,4),(7,3),(11,2),(13,2),(17,2)]),
          "interpolations")
