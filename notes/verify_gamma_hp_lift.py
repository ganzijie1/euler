"""Linear maps on the binomial basis, evaluated with exact rational arithmetic."""
from fractions import Fraction as Q
from math import factorial, comb

def test(limit):
    der = [1]
    for k in range(1,limit+1):
        der.append(k*der[-1]+(-1)**k)
    def image(coeff):
        val = [sum(comb(n,k)*v for k,v in coeff.items()) for n in range(3)]
        c = sum(der[k]*v for k,v in coeff.items())
        b = sum(Q(der[k]**2,factorial(k))*v for k,v in coeff.items())
        return 2*c-val[1]-2*val[2], 2*val[0]+4*val[1]+7*val[2], b
    for x,y,z,target in [(-7,22,-2,(1,0,0)),(7,-21,2,(0,1,0)),(80,-244,23,(0,0,0))]:
        assert image({0:-y-4*z,1:x,2:2*y,3:6*z}) == target
    for k in range(6,limit+1):
        w = {}
        for j,h in [(k,k*(k-2)),(k-1,1-k)]:
            for i,v in [(j,-1),(j-1,j-1),(j-2,j-1)]:
                w[i] = w.get(i,0)+h*v
        assert w[k] != 0 and image(w) == (0,0,0)
    print('3 initial vectors and',limit-5,'higher kernel vectors verified')

if __name__ == '__main__':
    test(500)
