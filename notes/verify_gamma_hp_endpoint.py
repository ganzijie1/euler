"""Exact congruence and reduced-height checks for endpoint-corrected powers."""
from fractions import Fraction as F
from math import comb, factorial, log, ceil
from sympy import primerange
def pair(p,a):
    H=[F(0)]
    for i in range(1,p+1):
        H.append(H[-1]+F(1,i))
    M=factorial(p)*H[p]
    def vals(a):
        den=Y=0
        for j in range(p+1):
            w=comb(p,j)**a*factorial(j)
            den+=w
            Y+=w*(a*(H[p]-H[p-j])+(a-1)*H[j])
        assert Y.denominator==1
        return den,Y-(2*a-1)*M
    Q,Y=vals(a)
    R,Z=vals(a+1)
    return (a+1)*Y/Q-a*Z/R, (1+factorial(p))*(F(a+1,Q)-F(a,R)), Q*R
count=0
for p in primerange(5,400):
    a=ceil(3*log(p))
    A,B,height=pair(p,a)
    for l in (2,3,5,7):
        if (p-1)%(l*l): continue
        for v in (l,l*l):
            c=F(v-1,v)
            w=A-c*B+c
            assert w and w.numerator%p**(a-1)==0
            assert w.denominator%((2 if l==2 else 1)*v)==0
            count+=1
    if p in (37,109,181,307,397):
        w=A-F(1,3)*B+F(1,3)
        print(p,a,round(log(w.denominator)/log(height),5),round((a-1)*log(p)/log(height),5))
print(count,"nonzero checks")
