from functools import cache
from math import comb, factorial, gcd, prod
from sympy import Matrix


def reduce_rows(M):
    n = 11*M
    @cache
    def moment(a,b):
        if b>=2:
            return 4*sum((comb(a,i)*(-1)**(a-i)*comb(b-2,j)*moment(i+2,j)
                          for i in range(a+1) for j in range(b-1)),Matrix.zeros(8,1))
        if a>=4:
            v = 2*moment(a-1,b)-moment(a-2,b)
            for i in range(a-3):
                r = n*n*moment(i,b)+moment(i+2,b)+moment(i,b+2)
                r += 2*moment(i+1,b+1)-2*n*(moment(i+1,b)+moment(i,b+1))
                v += (M*M//64)*comb(a-4,i)*2**(a-4-i)*r
            return v
        return Matrix.eye(8)[:,2*a+b]
    coeffs = [1]
    rows = []
    for s in range(8):
        rows.append(sum((v*moment(i,0) for i,v in enumerate(coeffs)),Matrix.zeros(8,1)))
        for _ in range(2):
            coeffs = [0]+coeffs
            for j in range(len(coeffs)-1):
                coeffs[j] -= s*coeffs[j+1]
    return Matrix.hstack(*rows).T


def direct(M,n):
    total = [0]*8
    f = [factorial(i) for i in range(n+1)]
    for h in range(n//2+1):
        d = n-2*h
        for j in range(d+1):
            i = d-j
            w = (f[n]//(f[i]*f[j]*f[h]))**2 * 4**j*(M//4)**d
            for a in range(4):
                total[2*a] += w*i**a
                total[2*a+1] += w*i**a*j
    return Matrix(total)


for M in [16,32]:
    n = 11*M
    R = reduce_rows(M)
    v = direct(M,n)
    g = gcd(*v)
    P = sum(comb(n,j)**2*4**j for j in range(n+1))
    assert g & -g == 2**n and P**2%(g>>n)==0
    assert R.det()
    for s,t in enumerate(R*v):
        assert t == direct(M,n-s)[0]*prod(range(n-s+1,n+1))**2*(M//4)**s
    print(M,R.det()%1009,g>>n)
