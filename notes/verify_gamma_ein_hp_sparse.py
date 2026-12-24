"""Check the exact unscaled backward transfer on rational jets."""
from math import factorial as fac, comb
from fractions import Fraction as F
from sympy import Matrix,eye

def jets(n,a,c):
    H=[F(0)]
    for i in range(1,n+1):
        H.append(H[-1]+F(1,i))
    y=[0]*a
    for i in range(n+1):
        p=F(comb(n,i)**(a-1),fac(i))
        b=a*H[i]-(a-1)*H[n-i]-c
        for j in range(a):
            y[j]+=p*(b*i**j-(j*i**(j-1) if j else 0))
    return Matrix(y)

def transfer(n,a):
    T=[eye(a)[i,:] for i in range(a)]
    for j in range(a-1):
        T.append(sum((comb(a-1,l)*(-1)**l*n**(a-1-l)*comb(j,k)*T[l+k]
                      for l in range(a) for k in range(j+1)),0*T[0]))
    return Matrix.vstack(*(sum((comb(a-1,l)*F(-1,n)**l*T[j+l] for l in range(a)),0*T[0])
                           for j in range(a)))

for a in range(3,8):
    for n in range(1,17):
        B=transfer(n,a)
        for c in (F(0),F(3,5)):
            assert B*jets(n,a,c)==jets(n-1,a,c)
    print(a,"OK")
