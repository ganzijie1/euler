from math import gcd,factorial
from flint import fmpz_mat

def reduction(b):
    m=6*b
    a,c=b,(2+b)*b
    for j in range(2,m+1):
        a,c=c,(2*j+b)*c-j*(j-1)*a
    g=gcd(a,c)
    assert g & (g-1)==0
    A,C=a//g,c//g
    D=factorial(m+b-1)
    D//=gcd(D,g)
    # D divides A P + C Q
    x=pow(A,-1,C)*D%C
    y=(D-x*A)//C
    basis=fmpz_mat([[C,-A],[x,y]]).lll()
    p,q,r,s=map(int,basis.entries())
    assert abs(p*s-q*r)==D and (A*p+C*q)%D==(A*r+C*s)%D==0
    l=p*p+q*q
    assert l<=r*r+s*s and abs(2*(p*r+q*s))<=l
    u,v=(1,0),(0,1)
    factors=[1]
    for d in range(m+b-1,m-1,-1):
        factors.append(factors[-1]*d)
    limit=factors[-1]
    for i in range(1,b+1):
        limit+=factors[b-i]*(abs(v[0])+abs(v[1]))
        j=m+i
        u,v=v,tuple((2*j+b)*x-j*(j-1)*y for x,y in zip(v,u))
    assert l>(limit*2**b)**2
    print(b,l.bit_length(),limit.bit_length(),(l.bit_length()-1)//2-limit.bit_length())

for k in range(2,10):
    reduction(2**k)
