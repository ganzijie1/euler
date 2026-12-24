from fractions import Fraction as Q
from math import comb, gcd, prod, isqrt, lcm


def divided(d,y,L,T):
    D = 2*d
    pts = [(i,a) for a in range(1,T+1) for i in range(L//2+1,L+1) if gcd(i,a)==1]
    pts = pts[:D+1]+[(1,T)]
    assert len(pts)==D+2
    den = [prod(i*b-a*j for j,b in pts if i*b!=a*j) for i,a in pts]
    mul = lcm(*den)
    w = [mul//v for v in den]
    for r in range(D+1):
        assert sum(c*i**r*a**(D-r) for (i,a),c in zip(pts,w))==0
        assert sum(c*((y*i)**r-y**D*i**r) for (i,a),c in zip(pts,w))==sum(
            c*(a**r-a**D)*(y**r-y**D)*Q(i,a)**r for (i,a),c in zip(pts,w))


def correction(d,M):
    D = 2*d
    harmonics=[Q(0)]
    for j in range(1,M+1):
        harmonics.append(harmonics[-1]+Q(1,j))
    def h(j):
        return harmonics[j]-Q(1,2*j)
    def value(i):
        return (2*i)**D*(h(2*i)-h(i))
    result = Q(0)
    count = 0
    for p in reversed(range(2*D+3,M)):
        if any(p%k==0 for k in range(2,isqrt(p)+1)):
            continue
        i=(p+1)//2
        row = [(-1)**(D+1-j)*comb(i-1,j-1)*comb(i-j-1,D+1-j)
               for j in range(1,D+2)]
        for r in range(D+1):
            assert sum(c*j**r for j,c in enumerate(row,1))==i**r
        diff = value(i)-sum(c*value(j) for j,c in enumerate(row,1))
        assert (p*diff-1).numerator%p==0 and (p*diff).denominator%p
        result += diff
        count += 1
    return count


if __name__ == "__main__":
    n=0
    for d in range(2,27):
        divided(d,14,d+3,12)
        n+=correction(d,11*d+7)
    print("25 divided differences,",n,"prime corrections")
