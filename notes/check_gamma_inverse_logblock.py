from fractions import Fraction as F
from math import comb,factorial


def test(r,n):
    coeff=[]
    for j in range(1,r+1):
        a=[F(1)]+[F()]*n
        for i in range(1,r+1):
            if i!=j:
                b=[F((-1)**l*comb(n+l,l),(j-i)**(n+1+l)) for l in range(n+1)]
                a=[sum(a[v]*b[l-v] for v in range(l+1)) for l in range(n+1)]
        coeff.append([F((-1)**l*comb(n,l),j**(l+1))*sum(F((-1)**h*comb(l+h,h),j**h)*a[n-h] for h in range(n+1)) for l in range(n+1)])
    N=r*(n+1)
    for k in range(N+1):
        v=sum(x*F(j**(k+l+1),k+l+1) for j,row in enumerate(coeff,1) for l,x in enumerate(row))
        t=0 if k<N-1 else 1 if k==N-1 else (n+1)*r*(r+1)//2
        assert v==F(t*factorial(n)*factorial(k),factorial(n+k+1))
    return N+1


if __name__=='__main__':
    print(sum(test(r,n) for r in range(1,8) for n in range(1,13)),'moments passed')
