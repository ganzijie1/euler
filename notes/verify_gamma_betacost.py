from collections import defaultdict
from fractions import Fraction as F
from math import prod, lcm
from sympy import factorint


def v3(n):
    assert n
    count = 0
    while n % 3 == 0:
        count += 1
        n //= 3
    return count


def mul(a, b):
    c = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c


def weights(k, J, L):
    b = 3**k
    d = 2*b//3
    u0 = 2**L
    P = [F(1)]*d
    for j in J:
        P = mul(P, [-F(1, 2**j), 1])
    c = sum(i*x for i,x in enumerate(P))/sum(P)
    e = v3(sum(P).numerator)+v3(c.denominator)
    W = [x/sum(P) for x in mul(P,[1+c+L,-c-L])]
    w = defaultdict(F)
    w[u0] = F(1)
    D = max(J, default=0)
    for i in range(len(W)-1):
        z = sum(W[i+1:])
        u = u0*2**i
        y = u0+(u-u0)%b
        t = (u-y)//b
        for h in range(D+1):
            m = y+b*h
            coeff = z*F(m,u)**D*prod(F(t-l,h-l) for l in range(D+1) if l != h)
            w[2*m] += coeff
            w[m] -= coeff
    return {i:x for i,x in w.items() if x}, e


def verify(k, J, L):
    w,e = weights(k,J,L)
    b = 3**k
    d = 2*b//3
    assert all(2**L<=i<=2*(2**L+b*(1+max(J, default=0))) for i in w)
    assert max(v3(x.denominator) for x in w.values()) == e
    assert all(sum(x/i**j for i,x in w.items())==0 for j in J)
    residues = defaultdict(F)
    logs = defaultdict(F)
    for i,x in w.items():
        residues[i%b] += x
        for p,t in factorint(i).items():
            logs[p] += x*int(t)
    assert len(residues)==d and set(residues.values())=={F(1,d)}
    assert not any(logs.values())
    return e, lcm(*(x.denominator for x in w.values())).bit_length()


if __name__=='__main__':
    count = 0
    for k in range(1,5):
        for j in range(7):
            J = [1]+list(range(2,2*j+1,2))
            for L in (0,5,11):
                verify(k,J,L)
                count += 1
    print(count, 'short representations verified')
