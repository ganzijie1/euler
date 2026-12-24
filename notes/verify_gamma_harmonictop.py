from math import comb
from fractions import Fraction as F
from sympy import primerange

H = [F(0)]
for i in range(1, 6401):
    H.append(H[-1]+F(1,i))

def val(b, i):
    return 2*H[b*i]-H[b*b*i]-F(2*b-1,b*b)*H[i]

cases = 0
for step in (1,2):
    for n in range(3,33):
        for a in (1,n//2,n-1):
            for b in range(2,11):
                c = 17
                M = b*b*step*n
                z = val(b,step*n//2)+c*sum((-1)**i*comb(n-a,i)*val(b,step*(a+i)) for i in range(n-a+1))
                for p in primerange(max(M//2,b*b*step*a)+1,M+1):
                    j = (p-1)//(step*b*b)+1
                    t = p*z
                    assert t.numerator*pow(t.denominator,-1,p)%p == -c*(-1)**(j-a)*comb(n-a-1,j-a-1)%p
                    assert (z.denominator%p==0)==(c%p!=0)
                    cases += 1
print(cases, 'verified')

