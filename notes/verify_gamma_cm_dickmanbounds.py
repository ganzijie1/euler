from fractions import Fraction as Q
import mpmath as mp

mp.mp.dps = 145
a = [Q(0),Q(1)]
e = [Q(1)]
for i in range(1,84):
    e.append(sum(j*a[j]*e[i-j] for j in range(1,i+1))/i)
    a.append(sum(a[j]*e[i+1-j] for j in range(1,i+1))/i)
c = [j*v for j,v in enumerate(a)]
beta = mp.exp(mp.euler)

def mat(x,m,k):
    return mp.matrix([[mp.mpf(x[i+j+k].numerator)/x[i+j+k].denominator
        for i in range(m+1)] for j in range(m+1)])

def largest(A,B):
    L = mp.cholesky(B)**-1
    return max(mp.eigsy(L*A*L.T,eigvals_only=True))

lo,hi = 0,10
for m in [1,2,4,8,16,24,32,40]:
    l = largest(mat(a,m,2),mat(a,m,1))
    C = mat(c,m,0)
    u = beta+1/largest(C,mat(c,m,1)-beta*C)
    assert lo<l<beta<u<hi
    lo,hi = l,u
    print(m,*[mp.nstr(x,15) for x in (l,u,(beta-l)*m**2,(u-beta)*(m*mp.log(m))**2)])

