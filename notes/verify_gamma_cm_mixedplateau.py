from fractions import Fraction as Q
from math import comb
from sympy import primerange

def weights(n):
    w = [Q(0)]
    for k in range(n):
        w.append(w[-1]+2*comb(n,k)**2*(H[n-k]-H[k]))
    return w

H = [Q(0)]
for k in range(1, 501):
    H.append(H[-1]+Q(1,k))
count = [0,0,0,0]
for p in primerange(7, 48):
    for l in range(1,min(9,(p-1)//2)):
        m = l*p
        base = weights(m)
        for a in range(p):
            n = m+a
            w = weights(n)
            for i in range(l):
                central = 2*i+1 == l
                c = p*base[(i+1)*p]*comb(2*n,n)/comb(2*m,m)
                for j in range(i*p+a+1,(i+1)*p+1):
                    z = p*w[j]-c
                    assert z.denominator%p and z.numerator%p**(2+central)==0
                    count[2*central+(2*a>p)] += 1
print('ordinary / central, no carry / carry',count)

B = [Q(1)]
for i in range(1,100):
    B.append(-sum(B[i-j]/(j+1) for j in range(1,i+1)))
for n in range(1,51):
    w = weights(n)
    d = [sum((-1)**r*comb(j-1,r)*w[j] for j in range(r+1,n+1)) for r in range(n)]
    for i in range(2*n):
        assert sum(B[i-r]*d[r] for r in range(min(n,i+1))) == (-1)**i*comb(n,i)*comb(2*n-i,n)
print('Pade OK through n=50')
