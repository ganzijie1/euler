from math import lcm
from sympy import primerange
from flint import fmpq
from mpmath import mp
mp.dps=45
for k in range(1,6):
    b = 3**k
    d = 2*b//3
    L = (b*b-1).bit_length()
    U = 2**L
    x = [U+(U*(2**i-1))%b for i in range(d)]
    c = [fmpq(d-1-2*i-2*L, 2*d) for i in range(d)]
    assert sum(c) == -L and len(set(x)) == d
    assert all(c[i-1]-c[i]+int(i==0)==fmpq(1,d) for i in range(d))
    def R(a):
        return sum(fmpq(b,t) for t in range(a,0,-b))
    t = R(U)+sum(v*(R(2*u)-R(u)) for v,u in zip(c,x))
    den = int(t.q)
    assert all(den%p == 0 for p in primerange(U+b+1, 2*U))
    e = mp.mpf(int(t.p))/den-mp.log(3)/2-mp.euler
    print(k,U,den.bit_length(),mp.nstr(e,10),mp.nstr(e*2*U/b-(1+L/2),7))
