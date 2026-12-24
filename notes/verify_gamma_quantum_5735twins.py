from fractions import Fraction as Q
from math import comb, factorial


def residue(q, modulus):
    return q.numerator*pow(q.denominator,-1,modulus)%modulus


def check(p,h):
    n = p**h
    c = Q(14,5)
    a = 36
    fac = [factorial(i) for i in range(n+1)]
    H = [Q(0)]
    for i in range(1,n+1):
        H.append(H[-1]+Q(1,i))
    B = [Q(1)]*(n+1)
    A = [Q(0)]*(n+1)
    for m,u,r in [(5,c,7),(5,c*a**5,-7),(7,1/c,5),(7,1/(c*a**7),-5),(35,c*c,0)]:
        for i in range(n,m-1,-1):
            for j in range(1,i//m+1):
                k = i-m*j
                v = (u**j*(fac[i]//(fac[k]*fac[j])))**2
                A[i] += v*(A[k]+r*H[j]*B[k])
                B[i] += v*B[k]
    delta = A[n]/(24*B[n])
    M = p**h
    V = n//p
    C = sum(comb(V,j)**2*comb(2*j,j) for j in range(V+1))
    L = sum(Q((-1)**(j-1)*35**j,j) for j in range(1,2*h+1))
    pred = Q((C-1)*(35 if p==7 else -35),24*C)*L
    assert residue(B[n],p)==3
    assert residue(B[n]-C,M)==0
    assert residue(delta-pred,M)==0
    print(p,h,residue(delta,p**3),residue(pred,p**3),C%M)


for p in (5,7):
    for h in (1,2,3):
        check(p,h)
