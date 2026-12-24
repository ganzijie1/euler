from math import comb, gcd, lcm
from sympy import primerange
from verify_gamma_million_bessel import source


def check(s,bits,lo):
    m = 1<<s
    top = m//2-1
    mod = 2*lcm(*range(1,2*m))
    g = gcd(1+s,2*s)
    def near(t):
        return (t*(mod//g)+(1<<(bits-1)))>>bits
    index = int(near(lo))
    assert index==near(lo+1)
    coeff = {}
    z = {}
    for p in reversed(list(primerange(m//2,m))):
        h = (p-1)//2
        b = 2*h*p*comb(2*h,h)
        z[h] = (mod//b)*(1+s*p)
        k = 1
        residue = (s-1)*(-1)**(h+1)
        for i in range(1,top-h+1):
            k = k*(2*i-3)*pow(8*i,-1,p)%p
            residue -= k*(1+2*s*i)*coeff.get(h+i,0)
        coeff[h] = residue%p
    total = sum(z[j]*u for j,u in coeff.items())
    misses = 0
    for p in primerange(m//2,m):
        assert (total-(s-1)*(mod//p))%p==0
        misses += index%p!=0
    print(s,len(coeff),misses,max(coeff)*2+1,coeff[max(coeff)])


if __name__=="__main__":
    bits = 25000
    lo = source(bits)
    for s in range(5,14):
        check(s,bits,lo)
