"""Lift a multiplicative log identity to shifts at two successive orders."""
from math import comb, lcm
from fractions import Fraction
from notes.gamma_sondow_cone import prime
from notes.gamma_laguerre_interval import dyadic
from notes.gamma_sondow_dilation import mul


def pair(n,d):
    H = [0]
    for i in range(1,n+1):
        H.append(H[-1]+d//i)
    B = [comb(n,i)**2 for i in range(n+1)]
    P = []
    w = 0
    for i in range(n):
        w += 2*B[i]*(H[n-i]-H[i])
        P.append(w)
    return B,P


def check(n):
    d = lcm(*range(1,n+2))
    B,P = pair(n,d)
    C,Q = pair(n+1,d)
    m = n+2
    J = list(range(m,m+2*n))
    t = [(-1)**i*comb(j-1,i)*comb(J[-1],j) for i,j in enumerate(J)]
    assert sum(t)==1
    F = [0]*((m+n-1)*J[-1]+1)
    for j,v in zip(J,t):
        F[j] -= sum(P)*v
        for i,w in enumerate(P):
            F[(m+i)*j] += w*v
    R = F[m:]
    for _ in range(2*n):
        for i in range(1,len(R)):
            R[i] += R[i-1]
        assert R.pop()==0
    u = [0,-2*d]+[0]*(len(R)+n)
    for i,v in enumerate(mul(C,R)):
        u[i+1] -= (n+1)*v
    v = [(n+1)*x for x in mul(B,R)]
    logs = mul(u,P)
    for i,x in enumerate(mul(v,Q)):
        logs[i+1] += x
    assert logs == [0]+[2*d*(x-(P[i] if i<n else 0)) for i,x in enumerate(F[m:])]
    assert sum(u)*sum(B)+sum(v)*sum(C)==-2*d*sum(B)
    harmonic = mul(u,B)
    for i,x in enumerate(mul(v,C)):
        harmonic[i+1] += x
    assert harmonic[:n+2] == [0]+[-2*d*x for x in B]
    assert not any(harmonic[n+2:])
    return max(len(u),len(v))-1


def signed(j):
    x = 2**j
    n = x//2
    d = lcm(*range(1,9*x//4+1))
    H = [0]
    for i in range(1,9*x//4+1):
        H.append(H[-1]+d//i)
    y = Fraction(sum(comb(n,i)**2*((j+1)*H[3*x//4+i]-j*H[7*x//4+i])
                     for i in range(n+1)), d*comb(2*n,n))
    for p in range(5*x//4+1,7*x//4+1):
        if prime(p):
            assert y.denominator % p == 0
    lo,hi = dyadic(4)
    assert y>hi
    return j,y.denominator.bit_length(),float((y-lo)*x/j)


def overlap_value(j):
    x = 2**j
    n = x//2
    d = lcm(*range(1,7*x//4+1))
    H = [0]
    for i in range(1,7*x//4+1):
        H.append(H[-1]+d//i)
    y = Fraction(sum(comb(n,i)**2*((j+1)*H[3*x//4+i]+j*H[7*x//8+i]
                                   -2*j*H[5*x//4+i])
                     for i in range(n+1)),d*comb(2*n,n))
    assert y.denominator & -y.denominator == 2*x
    return y


def overlap(j):
    x = 2**j
    y = overlap_value(j)
    lo,hi = dyadic(4)
    assert y>hi
    return j,2*x,float((y-lo)*x/j)


def extrapolate(j):
    a,b,c = (overlap_value(i) for i in range(j,j+3))
    z = a-4*b+4*c
    assert z.denominator % 2 == 1
    lo,hi = dyadic(5)
    assert z < lo
    return j,z.denominator & -z.denominator,z.denominator.bit_length(),float((z-hi)*4**j/j)


if __name__ == '__main__':
    print([check(n) for n in range(1,21)])
    for j in range(3,12):
        print(signed(j))
        print('overlap',overlap(j))
        if j <= 9:
            print('extrapolated',extrapolate(j))
