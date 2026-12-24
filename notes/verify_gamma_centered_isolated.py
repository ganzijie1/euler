"""Check the block difference and the unique top direction by direct differences."""
from fractions import Fraction


def check(p,e,unit):
    q = p**e
    A = q//p
    modulus = q*p
    def f(j):
        if j%q == 0:
            return 0
        a = j
        while a%p == 0:
            a //= p
        z = pow(a*pow(unit,-1,modulus**2),p-1,modulus**2)-1
        log = sum(Fraction((-1)**(k-1)*z**k,k) for k in range(1,2*e+4))/(p-1)
        return (j*(1-log.numerator*pow(log.denominator,-1,modulus)))%modulus

    g = [f(i) for i in range(q)]
    lo = (q-A)//2
    hi = (q+A)//2
    for k in range(q+A+1):
        if k == q-A:
            for j,v in enumerate(g):
                expected = q*((p+1)//2-j//A) if j%A == 0 else 0
                assert v == expected%modulus,(p,e,j,v,expected)
        if k%2 and k>2*lo:
            m = (k+1)//2
            assert g[(1-m)%q] == (-q if m == hi else 0)%modulus
        g = [(b-a)%modulus for a,b in zip(g,g[1:]+g[:1])]
    assert not any(g)
    return q


if __name__ == "__main__":
    print(sum(check(p,e,u) for p,e in [(5,2),(5,3),(5,4),(7,2),(7,3),
                                        (11,2),(13,2),(17,2),(19,2)]
              for u in [1,2,23]), "residue classes")
