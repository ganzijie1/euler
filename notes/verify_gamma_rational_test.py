"""Verify both signs using rational Gregory coefficients only."""
from fractions import Fraction as F
from math import comb

def interval(k,r):
    b=2**k
    g=[F(0)]
    for j in range(1,r+2):
        g.append(F(1,j+1)-sum(g[i]/(j+1-i) for i in range(1,j)))
    def beta(n,j):
        return F(1,j*comb(n+j-1,j))
    def value(n):
        return sum(F(1,j) for j in range(1,n))+sum(g[j]*beta(n,j) for j in range(1,r+1))
    left=(k+1)*value(b)-k*value(2*b)
    return left,left+(k+1)*g[r+1]*beta(b-1,r+1)

if __name__=="__main__":
    low,high=interval(8,64)
    pairs=[(63927682588921527755566,36900059811178485243659),
           (64087534716916141042081,36992328963524820886483)]
    for s,a in pairs:
        x,y=s*low-a,s*high-a
        assert x*y>0 and max(abs(x),abs(y))<F(3,10**23)
        print(s,a,float(x),float(y),float(y-x))
    (s,a),(t,b)=pairs
    assert abs(s*b-t*a)==1 and F(b,t)<low<high<F(a,s)
    print("lower limit for denominator",s+t)

