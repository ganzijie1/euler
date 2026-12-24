"""Check the exact moment constraints and rounding in the positive cone proof."""
from fractions import Fraction as F
from math import comb, lcm
from random import Random

J = 20
rng = Random(456)


def block(m,k):
    return [0]*(m-k)+[(-1)**i*comb(k,i) for i in range(k+1)]


def data(a):
    h = F()
    val = F()
    for j,t in enumerate(a):
        if j:
            h += F(1,j)
        val += (1+j*h)*t
    return sum(a), sum(j*t for j,t in enumerate(a)), val


def add(a,m,k,c):
    for j,t in enumerate(block(m,k)):
        a[j] += c*t


for N in range(48,100):
    for k in [2, 3, J, N-J, N]:
        assert data(block(N,k)) == (0,0,F(1,(k-1)*comb(N-1,k-1)))
    a = [rng.randrange(-10,11) for _ in range(N+1)]
    base = data(a)
    # A fractional change in the null space of all three functionals.
    for k in range(J,N-J):
        delta = F(rng.randrange(-30,31),60)
        add(a,N,k,delta)
        add(a,N,k+1,-delta*F(N-k,k-1))
    assert data(a) == base
    for k in range(J,N-J+1):
        entry = sum(a[j]*comb(N-j,k) for j in range(N-k+1))
        sign = (-1)**k
        add(a,N,k,sign*((-sign*entry)%1 + int(k==J)))
    assert all(F(t).denominator == 1 for t in a)
    eta = base[2]-data(a)[2]
    start = N//2
    d = {m:(J-1)*comb(m-1,J-1) for m in range(start,N+1)}
    D = {start:d[start]}
    for m in range(start+1,N+1):
        D[m] = lcm(D[m-1],d[m])
    assert D[N] % lcm(*range(1,N)) == 0
    for m in range(N,start-1,-1):
        assert (eta*D[m]).denominator == 1
        c = int(eta*D[m])
        if m>start:
            q = D[m]//D[m-1]
            c = (c*pow(D[m]//d[m], -1, q))%q
            assert 0<=c<m
        eta -= F(c,d[m])
        add(a,m,J,c)
    assert data(a)==base
print("52 correction tests and 260 exact block evaluations passed")
