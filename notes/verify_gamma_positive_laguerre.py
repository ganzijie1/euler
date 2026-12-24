from fractions import Fraction as F
from math import comb, factorial as f
from mpmath import mp
H=[F(0)]
for j in range(1,104):
    H.append(H[-1]+F(1,j))
p=[]
Q=[]
A=[]
for n in range(101):
    N=n+1
    p.append((1+sum(k*comb(N,k)**2*f(k)*(2*H[N-k]-H[k]+F(1,k)) for k in range(1,N+1)))/N**2)
    Q.append(sum(comb(n,k)**2*f(k) for k in range(n+1)))
    A.append(0 if n==0 else 1 if n==1 else 2*n*A[-1]-(n-1)**2*A[-2])
    if n>=2:
        assert p[n]-2*n*p[n-1]+(n-1)**2*p[n-2]==F(1,N*N)
        assert Q[n]==2*n*Q[n-1]-(n-1)**2*Q[n-2]
    if n in (0,1,2,10,25,50,100):
        mp.dps=len(str(Q[n]))+90
        C=mp.mpf(1)/((n+1)*(n+2))**2
        term=C
        for j in range(1,100):
            term*=mp.mpf(-j-1)/(n+j+2)**2
            C+=term
        err=mp.mpf(p[n].numerator)/p[n].denominator-(mp.euler+mp.e1(1))*Q[n]+A[n]/mp.e-C
        assert abs(err)<mp.mpf('1e-70')
print(p[:5], 'recurrence verified through 100')
