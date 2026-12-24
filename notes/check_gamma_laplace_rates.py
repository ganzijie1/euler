"""Check denominator bounds by exact reversion and exponentiation."""
from fractions import Fraction as Q
from math import lcm
from sympy import primerange

def series(c):
    m=len(c)-1
    F=[[Q(0)]*(m+1) for _ in range(m+1)]
    G=[[Q(0)]*(m+1) for _ in range(m+1)]
    G[0][0]=Q(1)
    F[0][0]=Q(1)
    for n in range(1,m+1):
        G[1][n]=(c[n]+sum(c[i]*G[1][n-i] for i in range(1,n)))/n
        for j in range(2,n+1):
            for R in [F,G]:
                R[j][n]=sum(R[1][i]*R[j-1][n-i] for i in range(1,n-j+2))
        F[1][n]=Q(n==1)-sum(c[j]*F[j][n]/j for j in range(2,n+1))
    for R in (F,G):
        yield lcm(*(v.denominator for row in R for v in row))

def check(c):
    m=len(c)-1
    result=list(series(c))
    count=0
    for p in primerange(5,m+1):
        if any(x.denominator%p==0 for x in c):
            continue
        for i,d in enumerate(result):
            v=0
            while d%p==0:
                v+=1
                d//=p
            for k in range(1,(p-1)//2):
                if k*p>m:
                    break
                assert v<=m//(k*(p-1) if i else k*p-1)
                count+=1
                if (c[k*p]-i*c[k]).numerator%p:
                    assert v>=m//(k*p)
                    break
    return count

def example(K,m):
    chi=lambda n: (0,1,0,-1)[n%4]
    z={}
    for j in range(1,K+1):
        z[j]=int(j<K)-sum(t*chi(j//d) for d,t in z.items() if j%d==0)
    return [Q(0)]+[Q(1+sum(t*chi(i//d) for d,t in z.items() if i%d==0),2)
                   for i in range(1,m+1)]

if __name__=="__main__":
    print(sum(check(example(k,56)) for k in [2,3,4,5,6,7]),"prime and order checks passed")
