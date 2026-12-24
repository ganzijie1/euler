from math import lcm
from sympy import primerange
from flint import fmpz_mat
from fractions import Fraction as F
from math import prod


def certificate():
    units=[476,2,3,4,6,7,8,9,11,12]
    a=units+[5*j for j in range(1,7)]
    e2=sum(x*x*y*y for x in a for y in a if x<y)
    c=1+F(1,625*e2)
    def v5(m):
        t=0
        while m%5==0:
            m//=5
            t+=1
        return t
    for m in range(1,175):
        z=F(25,m*m)
        y=c+(1-c)*prod(1-i*i*z for i in a)
        for i in a[10:]:
            y+=c*v5(i)*i*i*z*prod((1-j*j*z)/(1-F(j*j,i*i)) for j in a if j!=i)
        assert (y-c*v5(m)).numerator%5==0


def threshold(d):
    result=d+1
    for p in primerange(2,2*d+3):
        q=p
        while q<=2*d+1:
            result=max(result,q*(d+1-q//2))
            q*=p
    return result


def feasible(d,n):
    row=list(range(1,n+1))
    m=lcm(*row)
    a=fmpz_mat([[(m//j)**(2*i) for i in range(d,0,-1)]+[1] for j in row])
    return a.hnf()[d,d]==1


def logmass(d,n):
    m=lcm(*range(1,n+1))
    rows=[[m**(2*i) for i in range(d,0,-1)]+[1]]
    for a in primerange(2,int(n**0.5)+1):
        for b in range(a,n//a+1):
            if any(b%p==0 for p in primerange(2,a)):
                continue
            rows.append([((m//(a*b))**(2*i))*(1-a**(2*i))*(1-b**(2*i))
                         for i in range(d,0,-1)]+[0])
    h=fmpz_mat(rows).hnf()
    return h[d,d] if h.nrows()>d else 0


if __name__=='__main__':
    certificate()
    for d in range(1,10):
        n=threshold(d)
        print(d,n,flush=True)
        assert not feasible(d,n-1) and feasible(d,n)
    for d in range(1,21):
        n=threshold(d+1) if d<=15 else 25*(d-9)
        assert logmass(d,n-1)!=1 and logmass(d,n)==1
        print('log',d,n)
