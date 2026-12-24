from fractions import Fraction as F
from math import lcm, factorial
from sympy import bernoulli
import mpmath as mp


def coefficients(limit):
    # z/atanh(z) = sum q[i] z^(2i).
    q = [F(1)]
    c, last = F(1,2),F(0)
    for j in range(limit+1):
        q.append(-sum(q[j+1-i]/(2*i+1) for i in range(1,j+2)))
        moment = ((j==0)-(2*j+1)*q[-1])/16
        yield c/(2*j+1), moment
        last,c = c,((4*j+2+F(16,2*j+1))*c-2*j*last+16*moment/(2*j+1))/(2*j+2)


def verify(limit):
    moments = [abs(F(bernoulli(2*j+2)))/(2*j+2) for j in range(limit+1)]
    old,poly = [],[F(1)]
    den = 1
    diffs = []
    for j,(b,mu) in enumerate(coefficients(limit)):
        diffs.append(b)
        assert sum(a*m for a,m in zip(poly,moments))==mu
        tmp,w = F(0),F(0)
        for k in range(j,0,-1):
            tmp = -poly[k]-tmp
            w += tmp*moments[k-1]
        assert b==F(2*j+1,2)+w/(2*j+1)
        den = lcm(den,b.denominator)
        if j in (1,2,4,8,16,32,64,128):
            delta = (2*j+1)*mp.euler-mp.mpf(b.numerator)/b.denominator
            print(j,b.denominator.bit_length(),den.bit_length(),float(delta),float(delta*j*mp.log(4*j)**2))
        a = 2*j+1
        nxt = []
        for k in range(j+2):
            term = 2*a*(poly[k] if k<=j else 0)-2*j*(old[k] if k<len(old) else 0)
            if k:
                term -= 16*poly[k-1]/a
            nxt.append(term/(a+1))
        old,poly = poly,nxt
    central=[F(1)]
    for k in range(1,limit+1):
        diffs=[y-x for x,y in zip(diffs,diffs[1:])]
        central = [k*k*a+4*b for a,b in zip(central+[0],[0]+central)]
        if k<2:
            continue
        tmp,total = F(0),F(0)
        for l in range(k,0,-1):
            tmp=central[l]-tmp
            total += tmp*moments[l-1]
        assert tmp == central[0]
        assert diffs[0] == -F((-4)**k,factorial(2*k+1))*total
        assert (diffs[0]>0)==(k%2==1)
        m=k//2
        v=lambda t: (t & -t).bit_length()-1
        assert v(diffs[0].numerator)-v(diffs[0].denominator)==k-1-v(m)
    print('verified central products and valuations',limit-1)


if __name__=='__main__':
    mp.mp.dps=80
    verify(128)
