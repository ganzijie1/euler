"""Exact certificate for the rational target c=1. LLL only finds a witness."""
from flint import fmpz_mat
from fractions import Fraction as F

n = 14
m = 9*25*49
unit = 1 << 165
scale = 1 << 2340

def residue(j):
    a = [-3, 1][j] if j < 2 else 0
    b = [-7, 1][j] if j < 2 else 0
    c = 5 if j == 0 else int(j == n)
    return sum(x*(m//p)*pow(m//p, -1, p)
               for x,p in [(a,9),(b,49),(c,25)]) % m

def find():
    t = F(1)
    for j in range(410,0,-1):
        t = 1+t/(2*j)
    powers = [round(scale*t**j) for j in range(n+1)]
    rows = [[m*int(i==j) for i in range(n+1)]+[m*powers[j],0]
            for j in range(n+1)]
    base = [residue(j) for j in range(n+1)]
    rows.append(base+[sum(x*y for x,y in zip(base,powers)),unit])
    for row in fmpz_mat(rows).lll().tolist():
        if abs(row[-1]) == unit:
            return [int(x)*(int(row[-1])//unit) for x in row[:-2]]
    raise ArithmeticError("No witness found")

def verify(g):
    assert len(g)==n+1 and g[-1]
    for p in (3,7):
        assert [x%(p*p) for x in g]==[p*p-p,1]+[0]*(n-1)
    assert [x%25 for x in g]==[5]+[0]*(n-1)+[1]
    loglo = sum(F(2,(2*i+1)*3**(2*i+1)) for i in range(5))
    assert F(693,1000)<loglo<loglo+F(3,3**11)<F(7,10)
    # Independent enclosure of exp(1/2) by the positive Taylor series.
    term = lo = F(1)
    for j in range(1,401):
        term /= 2*j
        lo += term
    hi = lo + term
    radius = F(1,2**2100)
    assert hi-lo < radius and lo-radius>1
    def value(y):
        a,b = y.numerator,y.denominator
        return sum(x*a**j*b**(n-j) for j,x in enumerate(g))
    assert value(lo-radius)*value(hi+radius)<0
    # 2 log is 2-Lipschitz on [1,2]. 2098 log(2)>4096^(7/8).
    assert (2098*693)**8 > 1000**8 * 4096**7
    assert sum(map(abs,g)) < 2**220
    # n*(1+log(k))+log M(G) < 14*(1+12*.7)+220*.7 < 4096^.7
    assert (n*(10+12*7)+220*7)**10 < 10**10 * 4096**7
    print("PASS",n,sum(map(abs,g)).bit_length())

if __name__=="__main__":
    verify(find())

