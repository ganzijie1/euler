from fractions import Fraction as F
from math import comb, gcd, lcm
from sympy import primerange

def check(b,N,J):
    B = 2*b*b
    H = [F(0)]
    for i in range(1,B*N+1):
        H.append(H[-1]+F(1,i))
    z = [2*H[b*i]-H[b*b*i]-F(2*b-1,b*b)*H[i] for i in range(2*N+1)]
    target = z[N]+2*z[N-1]-z[1]
    layers = [[] for _ in range(N+1)]
    for p in primerange(2,B*N+1):
        if B%p==0:
            continue
        q = p
        while q <= B*N:
            layers[(q+B-1)//B].append((p,q))
            q *= p
    count = 0
    for j in range(N,J,-1):
        h = j//2
        delta = sum((-1)**i*comb(h,i)*(z[j-h+i]-z[2*(j-h+i)]) for i in range(h+1))
        c = 0
        m = 1
        for p,q in layers[j]:
            u,v = q*target,q*delta
            assert u.denominator%p and v.denominator%p
            assert v.numerator*pow(v.denominator,-1,p)%p == (-1)**h%p
            c += m*((-u.numerator*pow(u.denominator*m,-1,p)*(-1)**h-c*pow(m,-1,p))%p)
            m *= p
            count += 1
        assert comb(B*j,B)%m==0 and 0<=c<m
        target += c*delta
        den = target.denominator
        while gcd(den,B)>1:
            den //= gcd(den,B)
        assert lcm(*range(1,B*(j-1)+1))%den==0
    return count

print(sum(check(b,N,3) for b in range(2,8) for N in [12,23,37]), 'layers')
