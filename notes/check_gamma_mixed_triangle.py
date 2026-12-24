"""Verify triangular valuations and the gap identity for moving nodes."""
from flint import fmpq
from sympy import primerange


def check(k):
    X=2**k
    h=fmpq(0)
    g=[0]
    for j in range(1,8*X+1):
        h+=fmpq(1,j)
        g.append(h-fmpq(1,2*j))
    nodes=[(p-1)//2 for p in primerange(2*X,4*X)]
    def u(n):
        return fmpq(1,4*n*(n+1)*(2*n+1))
    for j in range(X,2*X):
        assert 2*g[2*j+2]-g[j+1]-g[4*j+4]-(2*g[2*j]-g[j]-g[4*j])==u(2*j)+u(2*j+1)-u(j)
    columns=[]
    for j in nodes:
        D=g[j]-2*g[2*j]+g[4*j]
        R=g[X]-k*(g[2*j]-g[j])
        columns.append((1-R)/D)
    for i,n in enumerate(nodes):
        p=2*n+1
        for j,t in enumerate(columns):
            assert t.q%p
            if j<=i:
                assert t.p%p==0
            else:
                r=nodes[j]
                assert (t.p+(2 if 4*r<3*p else 6)*k*t.q)%p==0
                assert t.p%p!=0
    print(X,len(nodes),len(nodes)**2)


if __name__=='__main__':
    for k in range(5,10):
        check(k)
