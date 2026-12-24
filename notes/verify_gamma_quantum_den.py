from math import factorial
from fractions import Fraction as F
from sympy import primerange

def check(p,N):
    nmax=p*N
    h=[F(0)]
    for i in range(1,nmax+1):
        h.append(h[-1]+F(1,i))
    q=[]
    a=[]
    for n in range(nmax+1):
        v=0
        t=0
        for j in range(n//p+1):
            m=n-p*j
            w=(factorial(n)//(factorial(j)*factorial(m)))**2
            t+=w*(h[m]-h[j]/p)
            v+=w
        q.append(v)
        a.append(p*t/((p-1)*v))
    count=0
    missed=0
    for n in range(2*p,N+1):
        b=(p*a[p*n]-a[n])/(p-1)
        for l in primerange(max(p+1,n//4+1,int((p*n)**0.5)+1),p*n):
            k,r=divmod(p*n,l)
            assert (q[p*n]-q[r])%l==0
            assert (q[n]-q[n%l])%l==0
            v=p*(p*h[k]-h[n//l])/(p-1)**2
            if not q[n]*q[r]%l or not v.numerator%l:
                missed+=1
                continue
            z=l*b-v
            assert z.numerator%l==0 and b.denominator%l==0
            count+=1
    print(p,count,missed)

for p in [3,5,7]: check(p,80)
