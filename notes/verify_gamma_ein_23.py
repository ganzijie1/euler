"""Check the three coefficient classes with exact harmonic weights."""
from math import factorial, lcm, log
from fractions import Fraction
import mpmath as mp


def check(n):
    m = (3*n+2)//2
    L = lcm(*range(1,m+1))
    harmonics = [0]
    for i in range(1,m+1):
        harmonics.append(harmonics[-1]+L//i)
    weights = [factorial(i) for i in range(m+1)]
    mp.mp.dps = n//2+75
    vals = []
    for r in range(3):
        k = 3*n+r
        s = t = 0
        for i in range((-r)%3,k//2+1,3):
            j = (k-2*i)//3
            w = weights[m]//(weights[i]*weights[j])
            s += w
            t += w*(3*harmonics[i]-2*harmonics[j])
        f = Fraction(t,s*L)
        z = (mp.mpf(t)/L-mp.euler*s)/weights[m]
        u = r or 3
        lead = 3*(-1)**(u-1)*factorial(u-1)/mp.mpf(weights[(k+2*u)//3])
        vals.append((round(float(z/lead),6),round(log(f.denominator)/(n*log(n)),4)))
    print(n,vals)


if __name__=='__main__':
    for n in (50,100,200,400,800):
        check(n)
