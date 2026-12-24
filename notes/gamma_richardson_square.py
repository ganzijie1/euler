"""Check the diagonal square filter and its large-prime residues."""
from math import prod,log,lcm
from flint import fmpq
from sympy import primerange


def check(m):
    I = range(m,2*m+1)
    a = {i:prod(fmpq(i*i,i*i-j*j) for j in I if j!=i) for i in I}
    assert sum(a.values())==1
    for t in (1,m,m*m):
        re,im = fmpq(1),fmpq(0)
        for i in I:
            x,y = fmpq(t*t,i**4+t*t),fmpq(t*i*i,i**4+t*t)
            re,im = re*x-im*y,re*y+im*x
        assert re==sum(a[i]*t*t/(i**4+t*t) for i in I)
    h = fmpq(0)
    F = {}
    nodes = set(I)|{i*i for i in I}
    for n in range(1,4*m*m+1):
        h += fmpq(1,n)
        if n in nodes:
            F[n] = h-fmpq(1,2*n)
    R = sum(a[i]*(2*F[i]-F[i*i]) for i in I)
    Q = int(R.q)
    D = lcm(*(int(x.q) for x in a.values()))
    assert Q>0 and 2*D*lcm(*range(1,4*m*m+1))%Q==0
    lost = []
    for p in primerange(2*m*m+1,4*m*m+1):
        v = sum(a[i] for i in I if i*i>=p)
        assert (Q%p==0)==(int(v.p)%p!=0)
        if Q%p:
            lost.append(p)
    return log(Q)/m,log(Q)/(4*m*m),lost


if __name__ == '__main__':
    for m in (8,16,32,64):
        print(m,check(m))
